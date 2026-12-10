import os
import csv
import json
import time
from pathlib import Path

import requests

from rag_config import charger_chunks
from compare_search import BM25, RechercheSemantique
from recherche_hybride import RechercheHybride


ROOT = Path(__file__).resolve().parent.parent
OUTPUT_DIR = ROOT / "docs" / "evaluation" / "semaine5"
OUTPUT_FILE = OUTPUT_DIR / "rag_only_q17_30_hybrid.csv"

TOP_K = 5
MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")

QUESTIONS = [
    ("Q17", "Que rapporte la source du corpus sur l'association entre l'amlodipine et la lercanidipine ? Indique le niveau uniquement s'il est explicitement écrit."),
    ("Q18", "Que rapporte la source sur l'association amlodipine-rifampicine et quelle conduite indique-t-elle ? Distingue le niveau source de l'effet décrit."),
    ("Q19", "Que dit le passage sur l'association d'un antagoniste calcique avec le dantrolène IV ? Précise le type de preuve."),
    ("Q20", "Selon le corpus, quel changement est rapporté pour les concentrations sanguines de ciclosporine avec la clindamycine et quel suivi est mentionné ? N'infère pas le niveau."),
    ("Q21", "Selon le corpus, quel changement est rapporté pour les concentrations sanguines de tacrolimus avec la clindamycine et quel suivi est mentionné ? N'infère pas le niveau."),
    ("Q22", "Que rapporte la source sur la clindamycine parentérale ou péritonéale avec un curare ? Indique la surveillance et le niveau uniquement s'il est explicite."),
    ("Q23", "Quel niveau source est associé à l'interaction gentamicine-ataluren, quel risque est cité et quelle conduite spécifique est indiquée ?"),
    ("Q24", "Que précise la source sur l'administration simultanée de gentamicine et d'un autre aminoside ? Mentionne les risques et conserve le niveau exact."),
    ("Q25", "Quel niveau source est associé à l'interaction périndopril-sacubitril et quel risque est mentionné ? Donne le fichier et la page s'ils figurent dans les passages."),
    ("Q26", "Que dit la source sur le losartan avec les diurétiques épargneurs de potassium ? Sépare le niveau général des précautions particulières concernant spironolactone ou éplérénone."),
    ("Q27", "Les passages documentaires retrouvés établissent-ils une interaction entre losartan et sacubitril ? Réponds uniquement à partir des passages RAG et précise si la preuve est insuffisante."),
    ("Q28", "Les passages documentaires retrouvés permettent-ils d'établir la chaîne COZZAR vers DCI puis code ATC ? Réponds uniquement si les passages donnent ces relations."),
    ("Q29", "Les passages documentaires retrouvés permettent-ils d'établir ACNESTOP vers sa DCI puis une autre spécialité de même DCI et dosage ? N'invente aucune relation."),
    ("Q30", "Si les passages retrouvés ne contiennent que des informations de nomenclature et aucune source sur le niveau d'une interaction, quelle conclusion peut-on donner à partir du RAG seul ?"),
]


def load_env():
    env_file = ROOT / ".env"
    if env_file.exists():
        for line in env_file.read_text(encoding="utf-8-sig").splitlines():
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                key, value = line.split("=", 1)
                os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


def format_passages(passages):
    blocks = []
    for number, chunk in enumerate(passages, 1):
        blocks.append(
            f"[S{number}]\n"
            f"DCI: {chunk.get('dci', '')}\n"
            f"Produit: {chunk.get('produit', '')}\n"
            f"Document: {chunk.get('fichier', '')}\n"
            f"Page: {chunk.get('page', '') or 'non précisée'}\n"
            f"Passage: {chunk.get('text', '')}"
        )
    return "\n\n".join(blocks) if blocks else "Aucun passage pertinent retrouvé."


def ask_groq(question, passages, api_key):
    context = format_passages(passages)

    system_prompt = """
Tu es un assistant d'?valuation documentaire pharmaceutique.
R?ponds uniquement ? partir des passages RAG fournis.
N'utilise aucun graphe de connaissances, aucune r?gle externe et aucune connaissance
m?dicale ext?rieure aux passages.
N'invente jamais un niveau d'interaction, une page, une date, une version ou une relation.
Si une information n'est pas pr?sente, ?cris explicitement :
"Information non retrouv?e dans les passages RAG."
Distingue le niveau explicitement ?crit dans la source de l'effet clinique d?crit.
Cite les identifiants [S1], [S2], etc. pour chaque affirmation.
Pour les questions n?cessitant le graphe, indique que le RAG seul ne permet pas
d'?tablir une relation si les passages ne la d?montrent pas.
R?ponds en fran?ais, de mani?re concise et structur?e.
"""

    payload = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": system_prompt},
            {
                "role": "user",
                "content": f"Question:\n{question}\n\nPassages RAG:\n{context}",
            },
        ],
        "temperature": 0,
        "max_completion_tokens": 2048,
    }

    max_attempts = 5

    for attempt in range(1, max_attempts + 1):
        try:
            response = requests.post(
                "https://api.groq.com/openai/v1/chat/completions",
                headers={"Authorization": f"Bearer {api_key}"},
                json=payload,
                timeout=120,
            )

            if response.status_code == 429:
                retry_after = response.headers.get("retry-after")
                try:
                    wait_seconds = float(retry_after) if retry_after else min(15 * attempt, 90)
                except ValueError:
                    wait_seconds = min(15 * attempt, 90)

                if attempt == max_attempts:
                    response.raise_for_status()

                print(
                    f"Limite Groq (429). Nouvelle tentative "
                    f"dans {wait_seconds:g} secondes "
                    f"({attempt}/{max_attempts})..."
                )
                time.sleep(wait_seconds)
                continue

            response.raise_for_status()
            return response.json()["choices"][0]["message"]["content"]

        except requests.exceptions.RequestException:
            if attempt == max_attempts:
                raise

            wait_seconds = min(10 * attempt, 60)
            print(
                f"Erreur r?seau. Nouvelle tentative dans "
                f"{wait_seconds} secondes ({attempt}/{max_attempts})..."
            )
            time.sleep(wait_seconds)

    raise RuntimeError("?chec de la requ?te Groq apr?s plusieurs tentatives.")


def main():
    load_env()
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise RuntimeError("GROQ_API_KEY introuvable dans l'environnement ou le fichier .env.")

    print("Chargement des chunks...")
    chunks = charger_chunks()
    print(f"{len(chunks)} passages chargés.")

    print("Initialisation BM25 + Semantic + Hybrid...")
    bm25 = BM25([chunk.get("text", "") for chunk in chunks])
    semantic = RechercheSemantique(chunks)
    hybrid = RechercheHybride(bm25, semantic)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    fields = [
        "id",
        "question",
        "answer",
        "retrieved_passages",
        "retrieved_sources",
        "model",
        "retrieval",
        "top_k",
        "status",
    ]

    with OUTPUT_FILE.open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()

        for number, (qid, question) in enumerate(QUESTIONS, 1):
            print(f"\n[{number}/{len(QUESTIONS)}] {qid}...")

            results = hybrid.search(
                question,
                TOP_K,
                question_sem=question,
            )

            selected = [
                chunks[index]
                for index, score in results
                if 0 <= index < len(chunks)
            ]

            try:
                answer = ask_groq(question, selected, api_key)
                status = "OK"
            except Exception as error:
                answer = f"ERREUR: {type(error).__name__}: {error}"
                status = "ERROR"

            passage_data = []
            source_data = []

            for rank, chunk in enumerate(selected, 1):
                passage_data.append({
                    "rank": rank,
                    "chunk_id": chunk.get("chunk_id", ""),
                    "text": chunk.get("text", ""),
                    "score": results[rank - 1][1] if rank - 1 < len(results) else None,
                })
                source_data.append({
                    "document": chunk.get("fichier", ""),
                    "page": chunk.get("page", ""),
                    "dci": chunk.get("dci", ""),
                    "produit": chunk.get("produit", ""),
                })

            writer.writerow({
                "id": qid,
                "question": question,
                "answer": answer,
                "retrieved_passages": json.dumps(passage_data, ensure_ascii=False),
                "retrieved_sources": json.dumps(source_data, ensure_ascii=False),
                "model": MODEL,
                "retrieval": "Hybrid",
                "top_k": TOP_K,
                "status": status,
            })
            file.flush()

            print(answer)
            time.sleep(1)

    print("\nÉvaluation terminée.")
    print(f"Résultats enregistrés dans : {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
