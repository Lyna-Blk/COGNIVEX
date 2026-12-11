import csv
from pathlib import Path

fichier = Path("docs/evaluation/evaluation_llm_seul_q1_q30.csv")
fichier.parent.mkdir(parents=True, exist_ok=True)

if fichier.exists():
    raise FileExistsError(
        f"{fichier} existe déjà. Je ne l'écrase pas pour protéger vos évaluations."
    )

colonnes = [
    "question_id",
    "statut",
    "raison",
    "reference_corrige",
    "reponse_brute",
]

with fichier.open("w", encoding="utf-8-sig", newline="") as sortie:
    writer = csv.DictWriter(sortie, fieldnames=colonnes, delimiter=";")
    writer.writeheader()

    for numero in range(1, 31):
        writer.writerow({
            "question_id": f"Q{numero}",
            "statut": "",
            "raison": "",
            "reference_corrige": f"corrige_questions1-30.md — Q{numero}",
            "reponse_brute": f"reponses_sans_RAG.md — Question {numero}",
        })

print(f"Fichier créé : {fichier}")