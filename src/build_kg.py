import collections
import csv
import re
import unicodedata

import networkx as nx
import openpyxl

from rag_config import ROOT

XLSX = ROOT / "data" / "reference" / "Liste 40 medicaments final.xlsx"
SORTIE = ROOT / "data" / "kg"


def norm(s):
    s = unicodedata.normalize("NFD", str(s or "").strip().lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


ws = openpyxl.load_workbook(XLSX, read_only=True).active
lignes = []  # (n° de ligne Excel, classe, dci, atc, nom, forme, dosage)
dci_sans_produit = []  # DCI du projet absentes de la nomenclature (ex. hydrochlorothiazide)
for i, r in enumerate(ws.iter_rows(min_row=2, values_only=True), start=2):
    if r[2] and not r[6]:
        dci_sans_produit.append((i, r[1], str(r[2]).strip(), str(r[3] or "").strip()))
    if r[2] and r[6] and str(r[5]).strip().lower() == "oui":
        lignes.append((i, r[1], str(r[2]).strip(), str(r[3] or "").strip(),
                       str(r[6]).strip(), str(r[7] or "").strip(), str(r[8] or "").strip()))

g = nx.MultiDiGraph()
rel = []  # (sujet, predicat, objet, source)
premiere = {}
for i, classe, dci, atc, nom, forme, dosage in lignes:
    p, d = f"prod:{i}", f"dci:{norm(dci)}"
    g.add_node(p, type="Produit", label=nom, forme=forme, dosage=dosage, ligne=i)
    g.add_node(d, type="DCI", label=dci)
    rel.append((p, "aPourDCI", d, f"nomenclature MIPH août 2026, ligne Excel {i}"))
    premiere.setdefault(d, (i, classe, atc))

for i, classe, dci, atc in dci_sans_produit:
    d = f"dci:{norm(dci)}"
    g.add_node(d, type="DCI", label=dci)
    premiere.setdefault(d, (i, classe, atc))

for d, (i, classe, atc) in premiere.items():
    if atc:
        a = f"atc:{norm(atc)}"
        g.add_node(a, type="CodeATC", label=atc)
        rel.append((d, "aPourATC", a, f"nomenclature MIPH août 2026, ligne Excel {i}"))
    c = f"classe:{norm(classe)}"
    g.add_node(c, type="ClasseTherapeutique", label=classe)
    rel.append((d, "appartientAClasse", c, f"nomenclature MIPH août 2026, ligne Excel {i}"))

groupes = collections.defaultdict(list)
for i, classe, dci, atc, nom, forme, dosage in lignes:
    groupes[(norm(dci), norm(dosage))].append(i)
for (_, _), idx in groupes.items():
    for a in range(len(idx)):
        for b in range(a + 1, len(idx)):
            rel.append((f"prod:{idx[a]}", "memeDCIMemeDosage", f"prod:{idx[b]}",
                        f"lignes Excel {idx[a]} et {idx[b]} (même DCI, même dosage)"))

for s, p, o, src in rel:
    g.add_edge(s, o, predicat=p, source=src)
SORTIE.mkdir(parents=True, exist_ok=True)
nx.write_graphml(g, str(SORTIE / "kg_graph.graphml"))
with open(SORTIE / "relations_graph.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["sujet", "predicat", "objet", "source"])
    w.writerows(rel)

nb_noeuds = collections.Counter(d["type"] for _, d in g.nodes(data=True))
nb_rel = collections.Counter(p for _, p, _, _ in rel)
sans_source = sum(1 for r in rel if not r[3])


def prod(nom, dosage=None):
    return [n for n, d in g.nodes(data=True) if d["type"] == "Produit" and norm(d["label"]) == norm(nom)
            and (dosage is None or norm(d["dosage"]) == norm(dosage))]


def etiq(n):
    d = g.nodes[n]
    return f"{d['label']} {d['forme'].lower()} {d['dosage'].lower()}".strip()


# Requêtes d'exemple
bis = [u for u, v, d in g.in_edges("dci:bisoprolol", data=True) if d["predicat"] == "aPourDCI"]
amlor = prod("AMLOR", "5MG") or prod("AMLOR")
equiv = []
if amlor:
    for _, v, d in g.out_edges(amlor[0], data=True):
        if d["predicat"] == "memeDCIMemeDosage":
            equiv.append(v)
    for u, _, d in g.in_edges(amlor[0], data=True):
        if d["predicat"] == "memeDCIMemeDosage":
            equiv.append(u)
card = prod("CARDENSIEL")
dci_c = next((v for _, v, d in g.out_edges(card[0], data=True)), None) if card else None
atc_c = [(g.nodes[v]["label"], d["predicat"]) for _, v, d in g.out_edges(dci_c, data=True)] if dci_c else []

md = ["# Graphe de connaissances — semaine 3\n",
      f"Construit par `src/kg_graph.py` à partir de la nomenclature (Excel, août 2026), au niveau de la **présentation** "
      f"(une ligne = un nœud Produit avec forme et dosage).\n",
      f"**{g.number_of_nodes()} nœuds** : " + ", ".join(f"{n} {t}" for t, n in nb_noeuds.items())
      + f". **{len(rel)} relations**, dont {sans_source} sans source.\n",
      "## 1. Relations par type (chacune a sa source)\n", "| Relation | Nombre | Source de chaque relation |", "|---|---|---|",
      f"| aPourDCI | {nb_rel['aPourDCI']} | ligne de la nomenclature du produit |",
      f"| aPourATC | {nb_rel['aPourATC']} | 1re ligne de la DCI dans la nomenclature |",
      f"| appartientAClasse | {nb_rel['appartientAClasse']} | 1re ligne de la DCI |",
      f"| memeDCIMemeDosage (équivalences) | {nb_rel['memeDCIMemeDosage']} | les deux lignes qui s'équivalent |",
      f"| **Total** | **{len(rel)}** | |\n",
      "Les équivalences sont stockées une seule fois par paire (relation symétrique). "
      "Les chiffres de l'enseignant (757 nœuds, 4 210 relations) viennent d'une autre définition de l'équivalence "
      "et d'une autre version du fichier : ils ne sont pas reproductibles avec les fichiers fournis.\n",
      "## 2. Trois requêtes d'exemple\n",
      "**R1 — 1 saut.** Produits de la DCI bisoprolol : `(Produit)-[aPourDCI]->(dci:bisoprolol)`\n",
      f"{len(bis)} présentations : " + ", ".join(sorted({g.nodes[n]['label'] for n in bis})[:15]) + "\n",
      "**R2 — 2 sauts (équivalences).** Équivalents d'AMLOR 5 mg : `(AMLOR)-[memeDCIMemeDosage]-(Produit)`\n",
      f"{len(set(equiv))} équivalents : " + ", ".join(sorted({etiq(n) for n in equiv})[:12])
      + "\n\nÀ vérifier par le pharmacien : même DCI et même dosage ne prouve pas un générique officiel.\n",
      "**R3 — 2 sauts (classification).** Code ATC et classe de CARDENSIEL : `(CARDENSIEL)-[aPourDCI]->(DCI)-[aPourATC | appartientAClasse]->(…)`\n",
      f"DCI : {g.nodes[dci_c]['label'] if dci_c else '?'} ; " + ", ".join(f"{a} ({p})" for a, p in atc_c) + "\n"]
(ROOT / "docs" / "evaluation" /"semaine 3" / "kg_graph.md").write_text("\n".join(md), encoding="utf-8")
print("\n".join(md))
