from pathlib import Path
import pandas as pd
import re, unicodedata, csv
from datetime import datetime

ROOT = Path(".")
OUT = ROOT / "docs/evaluation/semaine5"
OUT.mkdir(parents=True, exist_ok=True)

def norm(x):
    x = str(x or "").lower()
    x = unicodedata.normalize("NFD", x)
    x = "".join(c for c in x if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]+", " ", x).strip()

def read_csv_safely(p):
    try:
        return pd.read_csv(p, sep=None, engine="python", encoding="utf-8-sig")
    except Exception:
        try:
            return pd.read_csv(p, sep=None, engine="python", encoding="latin-1")
        except Exception:
            return None

# 1. Recherche automatique des relations dans les CSV du projet
print("1/5 - Recherche des relations...")
candidate_frames = []

for p in ROOT.rglob("*.csv"):
    if ".venv" in str(p) or "site-packages" in str(p):
        continue
    df = read_csv_safely(p)
    if df is None:
        continue
    cols = {norm(c).replace(" ", "_"): c for c in df.columns}
    if all(k in cols for k in ["sujet", "objet", "niveau"]):
        tmp = df.rename(columns={
            cols["sujet"]: "sujet",
            cols["objet"]: "objet",
            cols["niveau"]: "niveau"
        }).copy()
        tmp["fichier_origine_csv"] = str(p)
        if "document" not in tmp.columns:
            tmp["document"] = ""
        candidate_frames.append(tmp)

if not candidate_frames:
    raise SystemExit("Aucun CSV contenant sujet, objet et niveau n'a été trouvé.")

all_relations = pd.concat(candidate_frames, ignore_index=True)
all_relations = all_relations.dropna(subset=["sujet", "objet", "niveau"])
all_relations["cle"] = (
    all_relations["sujet"].astype(str).map(norm) + "|" +
    all_relations["objet"].astype(str).map(norm) + "|" +
    all_relations["niveau"].astype(str).map(norm)
)
all_relations = all_relations.drop_duplicates("cle")

# Priorité aux relations de la requête KG, puis au fichier d'évaluation
def priority(x):
    s = str(x).replace("\\", "/").lower()
    if "data/kg/requetes/interactions.csv" in s:
        return 0
    if "kg_resultats_interactions.csv" in s:
        return 1
    return 2

all_relations["_priority"] = all_relations["fichier_origine_csv"].map(priority)
all_relations = all_relations.sort_values(["_priority"]).head(15)

# 2. Lecture des PDF et extraction page par page
print("2/5 - Lecture des PDF...")
try:
    from pypdf import PdfReader
except ImportError:
    try:
        from PyPDF2 import PdfReader
    except ImportError:
        raise SystemExit("Installe pypdf avec : python -m pip install pypdf")

pdf_pages = []
for pdf in (f for f in (ROOT / "data").rglob("*.pdf") if "perindopril" in str(f).lower()):
    try:
        reader = PdfReader(str(pdf))
        metadata = reader.metadata or {}
        title = str(metadata.get("/Title", "") or "")
        creation = str(metadata.get("/CreationDate", "") or "")
        moddate = str(metadata.get("/ModDate", "") or "")
        for page_no, page in enumerate(reader.pages, start=1):
            try:
                txt = page.extract_text() or ""
            except Exception:
                txt = ""
            if txt.strip():
                pdf_pages.append({
                    "pdf": str(pdf),
                    "page": page_no,
                    "text": txt,
                    "normalized": norm(txt),
                    "title": title,
                    "creation_date": creation,
                    "mod_date": moddate
                })
    except Exception as e:
        print("PDF ignoré:", pdf, "-", str(e)[:100])

# 3. Rapprochement des relations avec les pages PDF
print("3/5 - Vérification automatique des sources...")
aliases = {
    "acideacetylsalicylique": ["acide acetylsalicylique", "aspirine"],
    "anti inflammatoiresnonsteroidiens": ["anti inflammatoires non steroidiens", "ains"],
    "diuretiqueshypokaliemiants": ["diuretiques hypokaliemiants"],
    "diuretiquesepargneursdepotassium seulsouassocies": [
        "diuretiques epargneurs de potassium", "epargneurs potassiques"
    ],
    "eplerenone": ["eplerenone"],
    "spironolactone": ["spironolactone"],
    "sacubitril": ["sacubitril"],
    "estramustine": ["estramustine"],
    "lithium": ["lithium"],
    "potassium": ["potassium"],
    "insuline": ["insuline"],
    "sulfamideshypoglycemiants": ["sulfamides hypoglycemiants"]
}

def entity_terms(value):
    raw = str(value).lower().replace("dci:", "").replace("part:", "")
    key = norm(raw).replace(" ", "")
    terms = [norm(raw)]
    for k, vals in aliases.items():
        if k.replace(" ", "") == key:
            terms.extend(norm(v) for v in vals)
    terms = [t for t in terms if len(t) >= 4]
    return list(dict.fromkeys(terms))

validation = []
for _, r in all_relations.iterrows():
    sujet = str(r["sujet"])
    objet = str(r["objet"])
    niveau = str(r["niveau"])
    doc = str(r.get("document", "") or "")
    source_csv = str(r["fichier_origine_csv"])

    st = entity_terms(sujet)
    ot = entity_terms(objet)
    doc_norm = norm(doc)

    ranked = []
    for pg in pdf_pages:
        text_norm = pg["normalized"]
        score = 0
        for term in st:
            if term and term in text_norm:
                score += 3
        for term in ot:
            if term and term in text_norm:
                score += 4

        # Priorité aux PDF proches du dossier du médicament
        pdf_norm = norm(pg["pdf"])
        if "perindopril" in norm(sujet) and "perindopril" in pdf_norm:
            score += 2
        if doc_norm and norm(Path(doc).stem) in pdf_norm:
            score += 2

        if score:
            ranked.append((score, pg))

    ranked.sort(key=lambda x: x[0], reverse=True)
    best = ranked[0][1] if ranked else None

    if best:
        page_text = best["text"]
        page_norm = best["normalized"]
        level_norm = norm(niveau)
        level_found = bool(level_norm and level_norm in page_norm)
        snippet = re.sub(r"\s+", " ", page_text).strip()[:1200]
        pdf_path = best["pdf"]
        page_num = best["page"]
        pdf_title = best["title"]
        pdf_creation = best["creation_date"]
        pdf_mod = best["mod_date"]
        score = ranked[0][0]
        status = "SOURCE_TROUVEE_A_VERIFIER"
        if level_found:
            status = "NIVEAU_REPERE_A_CONFIRMER"
    else:
        pdf_path = ""
        page_num = ""
        pdf_title = ""
        pdf_creation = ""
        pdf_mod = ""
        score = 0
        snippet = ""
        level_found = False
        status = "SOURCE_NON_RETROUVEE"

    validation.append({
        "sujet": sujet,
        "objet": objet,
        "niveau_dans_donnees": niveau,
        "niveau_retrouve_dans_page": "Oui" if level_found else "Non / non détecté",
        "document_indique_dans_donnees": doc,
        "pdf_source_candidat": pdf_path,
        "page_pdf": page_num,
        "titre_pdf": pdf_title,
        "date_creation_pdf": pdf_creation,
        "date_modification_pdf": pdf_mod,
        "score_rapprochement": score,
        "statut": status,
        "extrait_page_a_verifier": snippet,
        "csv_origine": source_csv
    })

validation_path = OUT / "validation_relations_15.csv"
pd.DataFrame(validation).to_csv(validation_path, index=False, encoding="utf-8-sig")

# 4. Préparation du tableau RAG-only Q17-Q30
print("4/5 - Préparation de l'évaluation RAG...")
rag_path = OUT / "rag_only_q17_30_hybrid.csv"
if rag_path.exists():
    rag = read_csv_safely(rag_path)
    if rag is not None:
        rag["controle_humain"] = "A faire : comparer réponse, passage récupéré et source"
        rag["attention_niveau"] = rag.get("answer", pd.Series([""] * len(rag))).astype(str).apply(
            lambda x: "Vérifier le niveau exact de l'interaction"
            if any(t in norm(x) for t in [
                "contre indication", "association deconseillee",
                "precaution d emploi", "mise en garde"
            ]) else "Vérifier la réponse et l'abstention"
        )
        rag.to_csv(OUT / "evaluation_rag_only_q17_30_final.csv",
                   index=False, encoding="utf-8-sig")
        rag_count = len(rag)
    else:
        rag_count = 0
else:
    rag_count = 0

# 5. Rapport de synthèse
print("5/5 - Création du bilan...")
found = sum(1 for x in validation if x["pdf_source_candidat"])
level_found = sum(1 for x in validation if x["niveau_retrouve_dans_page"] == "Oui")
total = len(validation)

report = f"""# Bilan automatique - Travail Personne 2

Date de génération : {datetime.now().strftime("%Y-%m-%d %H:%M")}

## 1. Validation des interactions

- Relations trouvées dans les CSV du projet et retenues : **{total}**
- Relations avec au moins un PDF candidat : **{found}**
- Pages où le niveau exact a été repéré automatiquement : **{level_found}**
- Objectif demandé : 15 relations.

{"Attention : moins de 15 relations distinctes ont été trouvées dans les CSV analysés. Aucune relation n'a été inventée." if total < 15 else "15 relations ont été sélectionnées."}

Le fichier `validation_relations_15.csv` contient les relations, PDF candidats, pages, métadonnées et extraits.
Les statuts `SOURCE_TROUVEE_A_VERIFIER` et `NIVEAU_REPERE_A_CONFIRMER` ne signifient PAS que la validation humaine est terminée.
Il faut confirmer dans le RCP original le passage, le niveau, la version et la date. Les métadonnées PDF peuvent être absentes ou correspondre à la date de création du fichier, pas à la date du RCP.

## 2. Evaluation RAG-only Q17-Q30

- Nombre de réponses présentes dans le CSV RAG-only : **{rag_count}**
- Fichier préparé : `evaluation_rag_only_q17_30_final.csv`
- Chaque réponse reste à contrôler par rapport aux passages récupérés et à la source.
- Le statut technique OK ne garantit pas la justesse médicale.

## 3. Travail restant

1. Si moins de 15 relations sont listées, identifier les relations manquantes dans les données du projet.
2. Vérifier manuellement chaque PDF candidat et confirmer page, version, date et niveau exact.
3. Relire les réponses Q17-Q30, notamment les niveaux d'interaction et les réponses qui doivent s'abstenir.
4. Ajouter les preuves demandées par l'enseignant.

## 4. Sécurité Git

Ce script crée uniquement des fichiers dans `docs/evaluation/semaine5/`.
Il ne change pas de branche, ne modifie pas `main` et ne fait aucun push.
"""
(OUT / "bilan_personne2.md").write_text(report, encoding="utf-8")

print("\n========== TERMINE ==========")
print("Relations retenues :", total, "/ 15")
print("PDF candidats :", found)
print("Niveaux repérés :", level_found)
print("Réponses RAG trouvées :", rag_count)
print("\nFichiers créés dans :", OUT)
print("- validation_relations_15.csv")
print("- evaluation_rag_only_q17_30_final.csv (si le CSV RAG existe)")
print("- bilan_personne2.md")
