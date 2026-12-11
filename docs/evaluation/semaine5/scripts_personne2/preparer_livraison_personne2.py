from pathlib import Path
from datetime import datetime
import pandas as pd
import shutil

root = Path(".")
src = root / "docs/evaluation/semaine5"
delivery = src / "livraison_personne2"
delivery.mkdir(parents=True, exist_ok=True)

files = {
    "validation_relations_15.csv": src / "validation_relations_15.csv",
    "evaluation_rag_only_q17_30.csv": src / "evaluation_rag_only_q17_30_final.csv",
    "rag_only_q17_30_hybrid.csv": src / "rag_only_q17_30_hybrid.csv",
}

for name, path in files.items():
    if path.exists():
        shutil.copy2(path, delivery / name)

validation_path = delivery / "validation_relations_15.csv"
rag_path = delivery / "evaluation_rag_only_q17_30.csv"

n_rel = 0
pdf_pages = 0
sources = 0
if validation_path.exists():
    v = pd.read_csv(validation_path, encoding="utf-8-sig")
    n_rel = len(v)
    if "source_texte" in v.columns:
        sources = (v["source_texte"] == "SOURCE_TEXTE_TROUVEE").sum()
    if "page_pdf_candidate" in v.columns:
        pdf_pages = v["page_pdf_candidate"].notna().sum()

n_rag = 0
n_ok = 0
if rag_path.exists():
    r = pd.read_csv(rag_path, encoding="utf-8-sig")
    n_rag = len(r)
    if "status" in r.columns:
        n_ok = (r["status"].astype(str).str.upper() == "OK").sum()

report = f"""# Livraison – Travail Personne 2 (COGNIVEX)

Date de préparation : {datetime.now().strftime("%Y-%m-%d %H:%M")}

## 1. Évaluation RAG-only Q17–Q30

- Réponses présentes : {n_rag}/14
- Statut technique OK : {n_ok}/14
- Fichier : `evaluation_rag_only_q17_30.csv`

Important : le statut OK confirme la génération et l'enregistrement de la réponse, pas sa validité médicale. Une relecture des réponses et des passages sources reste nécessaire.

## 2. Validation des relations

- Relations incluses dans le tableau : {n_rel}
- Sources textuelles retrouvées : {sources}
- Pages PDF candidates renseignées : {pdf_pages}

Fichier : `validation_relations_15.csv`

La vérification des pages, versions et dates des RCP originaux n'a pas pu être finalisée automatiquement. Certains PDF provoquent des erreurs d'extraction. Aucune page, date ou version n'a été inventée.

## 3. État réel du travail

### Réalisé
- Exécution de l'évaluation RAG-only Q17–Q30.
- Enregistrement des 14 réponses générées.
- Préparation du tableau de validation des relations.
- Retrouvaille des sources textuelles associées aux relations.
- Préparation de cette livraison.

### À finaliser avant de déclarer la validation complète
- Vérifier les 15 relations directement dans les RCP originaux.
- Confirmer pour chaque relation le niveau exact, la page, la version et la date.
- Relire les réponses Q17–Q30 et confirmer leur conformité aux passages récupérés.

## 4. Limites et sécurité

Les résultats automatiques sont des candidats à vérifier, pas une validation humaine.
Ce travail n'a pas modifié la branche `main` et aucun push n'a été effectué.

## 5. Contenu de la livraison

- `validation_relations_15.csv`
- `evaluation_rag_only_q17_30.csv`
- `RAPPORT_FINAL_PERSONNE2.md`
"""

(delivery / "RAPPORT_FINAL_PERSONNE2.md").write_text(report, encoding="utf-8")

print("\nLIVRAISON PREPAREE")
print("Dossier :", delivery)
print("Relations :", n_rel)
print("Sources textuelles :", sources)
print("Pages PDF candidates :", pdf_pages)
print("Réponses RAG :", n_rag, "| OK technique :", n_ok)
print("\nFichiers :")
for p in sorted(delivery.iterdir()):
    print("-", p.name)
