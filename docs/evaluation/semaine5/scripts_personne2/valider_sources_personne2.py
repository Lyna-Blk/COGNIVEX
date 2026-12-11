from pathlib import Path
import pandas as pd
import re, unicodedata

ROOT = Path(".")
DATA = ROOT / "data"
OUT = ROOT / "docs/evaluation/semaine5"
CSV = OUT / "validation_relations_15.csv"

def norm(x):
    x = unicodedata.normalize("NFD", str(x or "").lower())
    x = "".join(c for c in x if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]+", " ", x).strip()

def find_source(doc):
    parts = [x for x in str(doc).replace("\\", "/").split("/") if x]
    if not parts:
        return None
    candidates = list(DATA.rglob(parts[-1]))
    if not candidates:
        return None
    for p in candidates:
        rel = p.relative_to(DATA).as_posix().lower()
        tail = "/".join(parts[-2:]).lower() if len(parts) >= 2 else parts[-1].lower()
        if rel.endswith(tail):
            return p
    return candidates[0]

df = pd.read_csv(CSV, encoding="utf-8-sig")
results = []

try:
    from pypdf import PdfReader
except ImportError:
    PdfReader = None

print("Traitement des 15 relations...")

for _, r in df.iterrows():
    doc = str(r.get("document_indique_dans_donnees", ""))
    sujet = str(r.get("sujet", ""))
    objet = str(r.get("objet", ""))
    niveau = str(r.get("niveau_dans_donnees", ""))

    source = find_source(doc)
    source_text = ""
    pdf_path = ""
    page_num = ""
    pdf_excerpt = ""
    pdf_status = "PDF_NON_TROUVE"
    source_status = "SOURCE_NON_TROUVEE"

    if source and source.is_file():
        try:
            source_text = source.read_text(encoding="utf-8", errors="ignore")
            source_status = "SOURCE_TEXTE_TROUVEE"
        except Exception as e:
            source_status = "ERREUR_LECTURE_SOURCE"

        folder = source.parent
        pdfs = list(folder.glob("*.pdf"))
        if PdfReader:
            for pdf in pdfs:
                try:
                    reader = PdfReader(str(pdf))
                    for i, page in enumerate(reader.pages, 1):
                        try:
                            txt = page.extract_text() or ""
                        except Exception:
                            continue
                        n = norm(txt)
                        if norm(sujet).replace("dci ", "") in n and norm(objet).replace("part ", "") in n:
                            pdf_path = str(pdf)
                            page_num = i
                            pdf_excerpt = re.sub(r"\s+", " ", txt).strip()[:1000]
                            pdf_status = "PAGE_CANDIDATE_TROUVEE_A_VERIFIER"
                            break
                    if pdf_path:
                        break
                    if pdfs:
                        pdf_status = "PDF_PRESENT_PAGE_NON_IDENTIFIEE"
                except Exception:
                    pdf_status = "PDF_PRESENT_EXTRACTION_IMPOSSIBLE"

    text_norm = norm(source_text)
    level_found = bool(norm(niveau) and norm(niveau) in text_norm)
    subject_found = norm(sujet).replace("dci ", "") in text_norm
    object_found = norm(objet).replace("part ", "") in text_norm

    results.append({
        "sujet": sujet,
        "objet": objet,
        "niveau_dans_donnees": niveau,
        "document_source": str(source) if source else doc,
        "source_texte": source_status,
        "sujet_dans_source": "Oui" if subject_found else "Non/non détecté",
        "objet_dans_source": "Oui" if object_found else "Non/non détecté",
        "niveau_dans_source": "Oui" if level_found else "Non/non détecté",
        "pdf_original_candidat": pdf_path,
        "page_pdf_candidate": page_num,
        "statut_pdf": pdf_status,
        "extrait_pdf": pdf_excerpt,
        "validation_humaine": "À confirmer dans le RCP original"
    })

pd.DataFrame(results).to_csv(CSV, index=False, encoding="utf-8-sig")

print("\n========== RESULTAT ==========")
print("Relations traitées :", len(results))
print("Sources texte trouvées :", sum(x["source_texte"] == "SOURCE_TEXTE_TROUVEE" for x in results))
print("PDF avec page candidate :", sum(bool(x["page_pdf_candidate"]) for x in results))
print("Fichier actualisé :", CSV)
print("Le bilan détaillé reste dans docs/evaluation/semaine5.")
