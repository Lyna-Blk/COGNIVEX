from pathlib import Path
import pandas as pd
import re, unicodedata

out = Path("docs/evaluation/semaine5")
csv = out / "validation_relations_15.csv"
df = pd.read_csv(csv, encoding="utf-8-sig")

def norm(x):
    x = unicodedata.normalize("NFD", str(x or "").lower())
    x = "".join(c for c in x if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]+", " ", x).strip()

aliases = {
    "acideacetylsalicylique": ["aspirine", "acide acetylsalicylique"],
    "anti inflammatoiresnonsteroidiens": ["ains", "anti inflammatoires non steroidiens"],
    "diuretiqueshypokaliemiants": ["diuretiques hypokaliemiants"],
    "diuretiquesepargneursdepotassium seulsouassocies": ["diuretiques epargneurs de potassium"],
    "sulfamideshypoglycemiants": ["sulfamides hypoglycemiants"]
}

def terms(value):
    raw = str(value).lower().replace("dci:", "").replace("part:", "")
    key = norm(raw).replace(" ", "")
    result = [norm(raw)]
    for k, vals in aliases.items():
        if k.replace(" ", "") == key:
            result.extend(norm(v) for v in vals)
    return [x for x in result if len(x) >= 4]

try:
    import pymupdf
    def read_pages(pdf):
        doc = pymupdf.open(str(pdf))
        for i in range(len(doc)):
            try:
                yield i + 1, doc[i].get_text()
            except Exception:
                continue
except ImportError:
    from pypdf import PdfReader
    def read_pages(pdf):
        reader = PdfReader(str(pdf), strict=False)
        for i, page in enumerate(reader.pages, 1):
            try:
                yield i, page.extract_text() or ""
            except Exception:
                continue

results = []
print("Recherche ciblée dans les PDF des sources...")

for _, r in df.iterrows():
    source = Path(str(r.get("document_source", "")))
    subject_terms = terms(r["sujet"])
    object_terms = terms(r["objet"])
    medicine = str(r["sujet"]).lower().replace("dci:", "").strip()
    folder = Path("data/corpus") / medicine
    candidates = list(folder.rglob("*.pdf")) if folder.exists() else []

    best = None
    for pdf in candidates:
        try:
            for page_no, text in read_pages(pdf):
                n = norm(text)
                s = sum(3 for t in subject_terms if t in n)
                s += sum(4 for t in object_terms if t in n)
                if s and (best is None or s > best[0]):
                    best = (s, pdf, page_no, re.sub(r"\s+", " ", text).strip()[:700])
        except Exception:
            continue

    results.append({
        "pdf_original_candidat": str(best[1]) if best else (str(candidates[0]) if candidates else ""),
        "page_pdf_candidate": best[2] if best else "",
        "score_page": best[0] if best else "",
        "extrait_pdf": best[3] if best else "",
        "statut_pdf": "PAGE_CANDIDATE_A_VERIFIER" if best else (
            "PDF_PRESENT_PAGE_NON_EXTRAITE" if candidates else "PDF_NON_TROUVE_DANS_DOSSIER_SOURCE"
        )
    })

for col in ["pdf_original_candidat", "page_pdf_candidate", "score_page", "extrait_pdf", "statut_pdf"]:
    df[col] = [x[col] for x in results]

df["validation_humaine"] = "À confirmer : passage exact, niveau, version et date du RCP"
df.to_csv(csv, index=False, encoding="utf-8-sig")

print("\nTERMINE")
print("Relations :", len(df))
print("Pages candidates :", sum(x["statut_pdf"] == "PAGE_CANDIDATE_A_VERIFIER" for x in results))
print("PDF présents mais pages illisibles :", sum(x["statut_pdf"] == "PDF_PRESENT_PAGE_NON_EXTRAITE" for x in results))
print("PDF absents :", sum(x["statut_pdf"] == "PDF_NON_TROUVE_DANS_DOSSIER_SOURCE" for x in results))
print("Table :", csv)
