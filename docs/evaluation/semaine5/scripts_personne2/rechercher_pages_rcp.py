from pathlib import Path
import pandas as pd
import re, unicodedata

OUT = Path("docs/evaluation/semaine5")
DATA = Path("data")
df = pd.read_csv(OUT / "validation_relations_15.csv", encoding="utf-8-sig")

def norm(x):
    x = unicodedata.normalize("NFD", str(x or "").lower())
    x = "".join(c for c in x if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]+", " ", x).strip()

aliases = {
    "perindopril": ["perindopril"],
    "acideacetylsalicylique": ["acide acetylsalicylique", "aspirine"],
    "anti inflammatoiresnonsteroidiens": ["anti inflammatoires non steroidiens", "ains"],
    "diuretiqueshypokaliemiants": ["diuretiques hypokaliemiants"],
    "eplerenone": ["eplerenone"],
    "spironolactone": ["spironolactone"],
    "sacubitril": ["sacubitril"],
    "estramustine": ["estramustine"],
    "lithium": ["lithium"],
    "potassium": ["potassium"],
    "insuline": ["insuline"],
    "sulfamideshypoglycemiants": ["sulfamides hypoglycemiants"],
    "diuretiquesepargneursdepotassium seulsouassocies": [
        "diuretiques epargneurs de potassium", "epargneurs potassiques"
    ]
}

def terms(value):
    raw = str(value).lower().replace("dci:", "").replace("part:", "")
    key = norm(raw).replace(" ", "")
    found = [norm(raw)]
    for k, vals in aliases.items():
        if k.replace(" ", "") == key:
            found.extend(norm(v) for v in vals)
    return [x for x in found if len(x) >= 4]

try:
    import fitz
    def pages(pdf):
        doc = fitz.open(pdf)
        for i, page in enumerate(doc, 1):
            yield i, page.get_text()
except Exception:
    from pypdf import PdfReader
    def pages(pdf):
        reader = PdfReader(str(pdf))
        for i, page in enumerate(reader.pages, 1):
            try:
                yield i, page.extract_text() or ""
            except Exception:
                continue

pdfs = list(DATA.rglob("*.pdf"))
print("PDF indexés :", len(pdfs))
updated = []

for _, r in df.iterrows():
    subject = str(r["sujet"])
    obj = str(r["objet"])
    source_doc = str(r.get("document_source", ""))
    st, ot = terms(subject), terms(obj)

    medicine = norm(subject.replace("dci:", "")).replace(" ", "")
    source_folder = Path(source_doc).parent if source_doc else None

    candidates = []
    for pdf in pdfs:
        path_norm = norm(str(pdf))
        score_path = 0
        if medicine and medicine in path_norm.replace(" ", ""):
            score_path += 5
        if source_folder and str(pdf.parent).lower() == str(source_folder).lower():
            score_path += 8
        if score_path:
            candidates.append((score_path, pdf))

    ranked_pages = []
    for path_score, pdf in candidates:
        try:
            for page_no, text in pages(pdf):
                n = norm(text)
                score = path_score
                if any(t in n for t in st):
                    score += 3
                if any(t in n for t in ot):
                    score += 5
                if score > path_score:
                    ranked_pages.append((score, pdf, page_no, re.sub(r"\s+", " ", text).strip()[:900]))
        except Exception:
            continue

    ranked_pages.sort(key=lambda x: x[0], reverse=True)
    if ranked_pages:
        best = ranked_pages[0]
        updated.append({
            "pdf_original_candidat": str(best[1]),
            "page_pdf_candidate": best[2],
            "score_page": best[0],
            "extrait_pdf": best[3],
            "statut_pdf": "PAGE_CANDIDATE_A_VERIFIER"
        })
    elif candidates:
        updated.append({
            "pdf_original_candidat": str(candidates[0][1]),
            "page_pdf_candidate": "",
            "score_page": "",
            "extrait_pdf": "",
            "statut_pdf": "PDF_TROUVE_TEXTE_PAGE_NON_EXPLOITABLE"
        })
    else:
        updated.append({
            "pdf_original_candidat": "",
            "page_pdf_candidate": "",
            "score_page": "",
            "extrait_pdf": "",
            "statut_pdf": "PDF_NON_IDENTIFIE"
        })

for col in ["pdf_original_candidat", "page_pdf_candidate", "score_page", "extrait_pdf", "statut_pdf"]:
    df[col] = [x[col] for x in updated]

df["validation_humaine"] = "À confirmer dans le RCP : niveau, version et date"
df.to_csv(OUT / "validation_relations_15.csv", index=False, encoding="utf-8-sig")

print("\n========== RESULTAT ==========")
print("Relations :", len(df))
print("Pages candidates :", sum(x["statut_pdf"] == "PAGE_CANDIDATE_A_VERIFIER" for x in updated))
print("PDF trouvés sans page exploitable :", sum(x["statut_pdf"] == "PDF_TROUVE_TEXTE_PAGE_NON_EXPLOITABLE" for x in updated))
print("PDF non identifiés :", sum(x["statut_pdf"] == "PDF_NON_IDENTIFIE" for x in updated))
print("Table actualisée :", OUT / "validation_relations_15.csv")
