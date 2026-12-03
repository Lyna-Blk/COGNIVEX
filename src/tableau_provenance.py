import csv
import re
import sys
import unicodedata

from rag_config import ROOT

FICHES = ROOT / "data" / "fiches_dci"
CORPUS = ROOT / "data" / "corpus"
OUT = ROOT / "docs" / "evaluation" / "semaine2"
OUT.mkdir(parents=True, exist_ok=True)

def cle(x):
    x = unicodedata.normalize('NFD', x.lower())
    return re.sub(r'[^a-z]', '', ''.join(c for c in x if unicodedata.category(c) != 'Mn'))


OFFICIELLES = re.compile(r"MIPH|ANPP|ANSM|FDA|DailyMed|OMS|WHO|HAS\b|EMA\b|MHRA", re.I)

lignes, md = [], []
for f in sorted(FICHES.glob("*.md")):
    t = f.read_text(encoding="utf-8", errors="replace").replace("\r", "")
    dci = re.search(r"^#\s*DCI\s*:\s*(.+)$", t, re.M).group(1).strip()
    sec = t.split("## Sources consultées", 1)[-1].split("\n## ", 1)[0]
    sources = []
    deja_vu = set()  
    for l in sec.splitlines():
        if not l.startswith("- ") or "http" not in l:
            continue
        parts = [p.strip() for p in l[2:].split(" — ")]
        url = next((p for p in parts if p.startswith("http")), "")
        m = re.search(r"\d\d/\d\d/\d{4}|[a-zéû]+ \d{4}$", parts[-1]) if "compléter" not in parts[-1] else None
        date = m.group(0) if m else ""
        pays = parts[-3] if len(parts) >= 4 else ""

        # clé de dédoublonnage : URL normalisée, sinon (org, date)
        url_norm = url.strip().rstrip("/").lower().split("#")[0]
        cle_src = url_norm if url_norm else (parts[0].lower(), date)
        if cle_src in deja_vu:
            continue  # source en double : on garde seulement la première
        deja_vu.add(cle_src)

        sources.append({"org": parts[0], "url": url, "date": date, "pays": pays,
                        "officielle": bool(OFFICIELLES.search(parts[0]))})
    dossier = next((d for d in CORPUS.iterdir() if d.is_dir()
                    and cle(d.name) == cle(dci)), None) \
        if CORPUS.is_dir() else None
    nb_docs = len([p for p in dossier.rglob("*") if p.is_file()]) if dossier else 0
    res = re.search(r"Résultat\s*:\s*(.+)", t)
    off = sum(s["officielle"] for s in sources)
    ok = len(sources) >= 3 and off >= 1 and all(s["url"] and s["date"] for s in sources)
    manque = []
    if len(sources) < 3:
        manque.append("moins de 3 sources")
    if off < 1:
        manque.append("aucune source officielle")
    if any(not s["url"] for s in sources):
        manque.append("URL manquante")
    if any(not s["date"] for s in sources):
        manque.append("date manquante")
    statut = "conforme" if ok else "À COMPLÉTER (" + ", ".join(manque) + ")"
    if nb_docs == 0:
        statut = "INTROUVABLE (aucun document)"
    lignes.append([dci, len(sources), off, nb_docs, statut,
                   " | ".join(f"{s['org'].split(' (')[0]} {s['date']}" for s in sources)])
    md.append(f"\n### {dci} — {statut}\n\nDocuments dans le corpus : {nb_docs} · sources : {len(sources)} dont {off} officielle(s)\n")
    md.append("| Source | Pays | Officielle | URL | Date |\n|---|---|---|---|---|")
    for s in sources:
        md.append(f"| {s['org']} | {s['pays']} | {'oui' if s['officielle'] else 'non'} | {s['url']} | {s['date']} |")

with open(OUT / "tableau_provenance.csv", "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.writer(fh); w.writerow(["dci", "nb_sources", "nb_officielles", "nb_documents", "statut", "sources"]); w.writerows(lignes)

tete = ["# Tableau de provenance par DCI\n",
        "Règle demandée : au moins 3 sources par DCI, dont une officielle, avec URL et date. "
        "Généré par `src/tableau_provenance.py` à partir des fiches `data/fiches_dci/`.\n",
        "| DCI | Sources | Officielles | Documents | Statut |", "|---|---|---|---|---|"]
tete += [f"| {l[0]} | {l[1]} | {l[2]} | {l[3]} | {l[4]} |" for l in lignes]
(OUT / "tableau_provenance.md").write_text("\n".join(tete + md) + "\n", encoding="utf-8")
print("\n".join(tete))
