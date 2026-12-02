import csv
import json
import math
import re
import sys
from collections import Counter

from noms_commerciaux import charger_table, etendre_question
from traduction_fr_en import expansion_anglaise, traduire_en

from rag_config import (
    COLLECTION_NAME,
    EMBEDDING_MODEL,
    EVAL_DIR,
    EXPERIENCE,
    MAX_WORDS,
    OVERLAP_WORDS,
    QUESTIONS_FILE,
    REFERENCES_FILE,
    ROOT,
    VECTOR_DB_DIR,
    canon_dci,
    charger_chunks,
    normalize,
    provenance,
    query_prefix,
    texte_indexe,
)

from recherche_hybride import RechercheHybride


if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


# CONFIGURATION

K_HIT = 3
K_SEARCH = 3

# All outputs are saved in docs/evaluation/semaine2/
OUTPUT_DIR = EVAL_DIR / "semaine2"

RAPPORT_FILE = OUTPUT_DIR / f"comparaison_recherche_exp{EXPERIENCE}.md"
CSV_FILE = OUTPUT_DIR / f"hit_at_3_exp{EXPERIENCE}.csv"


# QUESTIONS

def charger_questions(fichier=None) -> list[dict]:
    fichier = fichier or QUESTIONS_FILE

    if not fichier.is_file():
        raise FileNotFoundError(
            f"Question file not found: {fichier}"
        )

    blocs = []
    courant = None

    for ligne in fichier.read_text(encoding="utf-8-sig").splitlines():
        ligne = ligne.strip()

        titre = re.match(r"^##\s*(\d+)\s*\.\s*(.+?)\s*$", ligne)

        if titre:
            courant = {
                "numero": int(titre.group(1)),
                "titre": titre.group(2),
                "lignes": [],
            }
            blocs.append(courant)

        elif courant is not None and not re.match(r"^<!--.*-->$", ligne):
            courant["lignes"].append(ligne)

    questions = []

    for bloc in blocs:
        paragraphe = []

        for ligne in bloc["lignes"]:
            if ligne:
                paragraphe.append(ligne)
            elif paragraphe:
                break

        if paragraphe:
            questions.append({
                "id": f"Q{bloc['numero']}",
                "type": bloc["titre"],
                "texte": " ".join(paragraphe),
            })

    return questions


# BM25 KEYWORD SEARCH

STOPWORDS = set("""
a au aux avec ce ces dans de des du elle en et il ils je la le les leur
lui ma mais me mes moi mon ne nos notre nous on ou par pas pour qu que
qui sa se ses si son sur ta te tes toi ton tu un une vos votre vous est
sont etre avoir faut peut peuvent puis dois doit quel quelle quels quelles
comment quand ou cette cet ete fait faire sans plus tout tous
the a an and are as at be been being but by for from had has have he her
here hers him his how i if in into is it its me my of on or our ours she
so than that the their theirs them then there these they this those to too
up us was we were what when where which who why will with you your yours
""".split())


def tokens(texte: str) -> list[str]:
    mots = normalize(texte).split()

    return [
        mot[:-1] if len(mot) > 4 and mot.endswith("s") else mot
        for mot in mots
        if mot not in STOPWORDS
    ]


class BM25:
    def __init__(self, documents: list[str], k1=1.5, b=0.75):
        self.k1 = k1
        self.b = b

        self.docs = [Counter(tokens(doc)) for doc in documents]
        self.len = [sum(compte.values()) for compte in self.docs]

        self.avg = (
            sum(self.len) / len(self.len)
            if self.len else 0
        )

        df = Counter(
            token
            for compte in self.docs
            for token in compte
        )

        n = len(self.docs)

        self.idf = {
            token: math.log(1 + (n - freq + 0.5) / (freq + 0.5))
            for token, freq in df.items()
        }

    def search(self, question: str, k: int):
        if not self.docs or self.avg == 0:
            return []

        query_tokens = tokens(question)
        scores = []

        for i, compte in enumerate(self.docs):
            score = 0.0

            for token in query_tokens:
                freq = compte.get(token, 0)

                if freq:
                    score += (
                        self.idf[token] * freq * (self.k1 + 1)
                        /
                        (
                            freq + self.k1 * (
                                1 - self.b
                                + self.b * self.len[i] / self.avg
                            )
                        )
                    )

            scores.append(score)

        ordre = sorted(
            range(len(scores)),
            key=lambda i: (-scores[i], i)
        )[:k]

        return [
            (i, scores[i])
            for i in ordre
            if scores[i] > 0
        ]


# SEMANTIC SEARCH

class RechercheSemantique:
    def __init__(self, chunks):
        import chromadb
        from sentence_transformers import SentenceTransformer

        self.index = {
            chunk["chunk_id"]: i
            for i, chunk in enumerate(chunks)
        }

        self.modele = SentenceTransformer(EMBEDDING_MODEL)

        self.collection = (
            chromadb.PersistentClient(path=str(VECTOR_DB_DIR))
            .get_collection(COLLECTION_NAME)
        )

        if self.collection.count() != len(chunks):
            sys.exit(
                f"The vector database contains {self.collection.count()} "
                f"passages, but the current chunks contain {len(chunks)}.\n"
                "Rebuild it with: python src/build_vectordb.py --recalculer"
            )

    def search(self, question: str, k: int):
        if k <= 0:
            return []

        embedding = self.modele.encode(
            [query_prefix() + question],
            normalize_embeddings=True
        )

        total = self.collection.count()

        if total == 0:
            return []

        result = self.collection.query(
            query_embeddings=embedding.tolist(),
            n_results=min(total, max(k * 10, 30))
        )

        passages = []
        unknown_ids = 0

        for chunk_id, distance in zip(
            result["ids"][0],
            result["distances"][0]
        ):
            index = self.index.get(chunk_id)

            if index is None:
                unknown_ids += 1
                continue

            passages.append((index, 1 - distance))

            if len(passages) >= k:
                break

        if unknown_ids:
            print(
                f"\n[WARNING] {unknown_ids} ChromaDB ID(s) do not match "
                "the current chunks. Rebuild the vector database."
            )

        return passages


# ENGLISH QUERY CONSTRUCTION

def construire_requetes(question_etendue: str, question_originale: str):
    """
    Build the three bilingual queries:
    - BM25: French normalized question + English dictionary terms.
    - Semantic: English translation + English dictionary terms.
    - Hybrid: French/English BM25 query + English semantic query.
    """

    termes_anglais = expansion_anglaise(question_originale)

    # Translate the extended question so recognized drug names/DCI
    # are preserved in the semantic query.
    traduction = traduire_en(question_etendue)

    # If Groq translation is unavailable, keep the French question
    # and still use the English dictionary terms.
    base_semantique = traduction.strip() if traduction else question_etendue

    question_bm25 = " ".join(
        [question_etendue] + termes_anglais
    ).strip()

    question_semantique = " ".join(
        [base_semantique] + termes_anglais
    ).strip()

    return {
        "question_bm25": question_bm25,
        "question_semantique": question_semantique,
        "termes_anglais": termes_anglais,
        "traduction": traduction,
        "traduction_disponible": bool(traduction),
    }


# HIT@3 EVALUATION

def charger_references() -> dict:
    """Load Hit@3 references from references_hit_at_3.json."""
    if not REFERENCES_FILE.is_file():
        raise FileNotFoundError(
            f"Reference file not found: {REFERENCES_FILE}"
        )

    donnees = json.loads(
        REFERENCES_FILE.read_text(encoding="utf-8-sig")
    )

    return donnees.get("questions", {})


def est_pertinent(chunk: dict, entrees: list[dict]) -> bool:
    texte = normalize(chunk["text"])

    for entree in entrees:
        if (
            "dci" in entree
            and canon_dci(chunk["dci"]) != canon_dci(entree["dci"])
        ):
            continue

        if (
            "doc_type" in entree
            and normalize(chunk["doc_type"]) != normalize(entree["doc_type"])
        ):
            continue

        if (
            "fichier" in entree
            and normalize(entree["fichier"]) not in normalize(chunk["fichier"])
        ):
            continue

        if (
            "contient" in entree
            and not any(normalize(mot) in texte for mot in entree["contient"])
        ):
            continue

        return True

    return False


def hit_at_k(resultats, chunks, ref, k=K_HIT):
    """
    Return:
    - 1 if at least one relevant passage is in the top-k;
    - 0 otherwise;
    - None for questions expecting refusal or without references.
    """

    if (
        not ref
        or ref.get("attendu") == "refus"
        or not ref.get("pertinent")
    ):
        return None

    return int(
        any(
            est_pertinent(chunks[index], ref["pertinent"])
            for index, _ in resultats[:k]
        )
    )


# RESULT FORMATTING

def extrait(chunk, n=130):
    return (
        " ".join(chunk["text"].split())[:n]
        .replace("|", "/")
    )


def resume_dci(resultats, chunks):
    if not resultats:
        return "No results"

    compte = Counter(
        chunks[index]["dci"]
        for index, _ in resultats
    )

    return ", ".join(
        f"{dci} x{nombre}"
        for dci, nombre in compte.most_common()
    )


def statut(hit):
    if hit is None:
        return "Not applicable"
    return "True" if hit else "False"


def score_top1(resultats):
    if not resultats:
        return "No result"
    return f"{resultats[0][1]:.3f}"


def chunks_communs(resultats, configs):
    """Count passages shared by the top-k of all three new methods."""
    ensembles = [
        {index for index, _ in resultats[config][:K_SEARCH]}
        for config in configs
    ]

    if not ensembles or any(not ensemble for ensemble in ensembles):
        return 0

    return len(set.intersection(*ensembles))


# THREE NEW SEARCH METHODS ONLY

def lancer_nouvelles_methodes(
    question_bm25: str,
    question_semantique: str,
    bm25: BM25,
    sem: RechercheSemantique,
    hybride: RechercheHybride,
):
    """
    Run only the three bilingual methods:
    BM25+N+EN, Semantic+N+EN, Hybrid+N+EN.
    """

    return {
        "BM25+N+EN": bm25.search(question_bm25, K_SEARCH),

        "Semantic+N+EN": sem.search(
            question_semantique,
            K_SEARCH
        ),

        "Hybrid+N+EN": hybride.search(
            question_bm25,
            K_SEARCH,
            question_sem=question_semantique
        ),
    }


# MAIN PROGRAM

def main():
    try:
        questions = charger_questions()
        chunks = charger_chunks()
    except (FileNotFoundError, ValueError) as error:
        sys.exit(str(error))

    table = charger_table()
    references = charger_references()

    # Optional free question
    if "--question" in sys.argv:
        position = sys.argv.index("--question")

        if position + 1 >= len(sys.argv):
            sys.exit("Please provide a question after --question.")

        questions = [{
            "id": "Q?",
            "type": "Free question",
            "texte": sys.argv[position + 1],
        }]

        references = {}

    # Initialize BM25
    bm25 = BM25([
        texte_indexe(chunk)
        for chunk in chunks
    ])

    # Initialize semantic and hybrid retrieval
    if not VECTOR_DB_DIR.exists():
        sys.exit(
            "Vector database not found. "
            "Run python src/build_vectordb.py first."
        )

    sem = RechercheSemantique(chunks)
    hybride = RechercheHybride(bm25, sem)

    configs = [
        "BM25+N+EN",
        "Semantic+N+EN",
        "Hybrid+N+EN",
    ]

    lignes_hit = []
    lignes_synthese = []
    lignes_norm = []
    bloc_prov = []
    details = []
    csv_rows = []

    totaux = {
        config: [0, 0]
        for config in configs
    }

    meilleure = "Hybrid+N+EN"

    # Process each question
    for question in questions:
        # Commercial-name normalization
        ext = etendre_question(question["texte"], table)
        question_fr = ext["question_etendue"]

        # Build French/English queries
        requetes = construire_requetes(
            question_fr,
            question["texte"]
        )

        # Run the three new methods only
        resultats = lancer_nouvelles_methodes(
            requetes["question_bm25"],
            requetes["question_semantique"],
            bm25,
            sem,
            hybride,
        )

        # Hit@3
        ref = references.get(question["id"])

        hits = {
            config: hit_at_k(
                resultats[config],
                chunks,
                ref
            )
            for config in configs
        }

        for config in configs:
            if hits[config] is not None:
                totaux[config][0] += hits[config]
                totaux[config][1] += 1

        # Hit@3 table
        lignes_hit.append(
            f"| {question['id']} | "
            f"{question['type'].split('—')[-1].strip()[:42]} | "
            + " | ".join(statut(hits[config]) for config in configs)
            + " |"
        )

        csv_rows.append({
            "question": question["id"],
            **{
                config: statut(hits[config])
                for config in configs
            }
        })

        # Top-3 synthesis
        lignes_synthese.append(
            f"| {question['id']} | "
            f"{question['type'].split('—')[-1].strip()[:42]} | "
            f"{resume_dci(resultats['BM25+N+EN'], chunks)} | "
            f"{resume_dci(resultats['Semantic+N+EN'], chunks)} | "
            f"{resume_dci(resultats['Hybrid+N+EN'], chunks)} | "
            f"{chunks_communs(resultats, configs)}/{K_SEARCH} | "
            f"{score_top1(resultats['BM25+N+EN'])} | "
            f"{score_top1(resultats['Semantic+N+EN'])} | "
            f"{score_top1(resultats['Hybrid+N+EN'])} |"
        )

        # Commercial-name normalization and LASA information
        correspondances = ", ".join(
            f"{item['nom']} -> {item['dci']}"
            for item in ext["correspondances"]
            if item["ajoute"]
        ) or "None"

        proches = ", ".join(
            f"{item['mot'].upper()} similar to "
            f"{item['proche_de']} ({item['dci']}, {item['similarite']})"
            for item in ext["proches"]
        ) or "None"

        question_etendue_affichee = (
            ext["question_etendue"]
            if ext["question_etendue"] != question["texte"]
            else "(unchanged)"
        )

        termes_affiches = ", ".join(requetes["termes_anglais"]) or "None"

        traduction_affichee = (
            requetes["traduction"]
            if requetes["traduction"]
            else "Unavailable - dictionary fallback used"
        )

        lignes_norm.append(
            f"| {question['id']} | {correspondances} | {proches} | "
            f"{question_etendue_affichee} | {termes_affiches} |"
        )

        # Provenance of the best method
        bloc_prov.append(
            f"**{question['id']}** - {question['texte'][:110]}"
            f"{'...' if len(question['texte']) > 110 else ''}"
        )

        bloc_prov += [
            "",
            "| # | relevant | DCI | product | document type | "
            "file | page | section | source type | level |",
            "|---|---|---|---|---|---|---|---|---|---|",
        ]

        top = resultats[meilleure][:K_SEARCH]

        if not top:
            bloc_prov.append(
                "| - | - | No relevant passage found | | | | | | | |"
            )

        for rank, (index, _) in enumerate(top, 1):
            chunk = chunks[index]
            source_type, level = provenance(chunk)

            relevant = (
                "Not applicable"
                if not ref or not ref.get("pertinent")
                else (
                    "True"
                    if est_pertinent(chunk, ref["pertinent"])
                    else "False"
                )
            )

            bloc_prov.append(
                f"| {rank} | {relevant} | {chunk['dci']} | "
                f"{chunk['produit']} | {chunk['doc_type']} | "
                f"{chunk['fichier'].split('/')[-1]} | "
                f"{chunk['page']} | {chunk['section'][:45]} | "
                f"{source_type} | {level} |"
            )

        bloc_prov.append("")

        # Detailed results for each question
        bloc = [
            f"### {question['id']} - {question['type']}",
            f"**Original question:** {question['texte']}",
            f"**French question after normalization:** {question_fr}",
            f"**English translation:** {traduction_affichee}",
            f"**English dictionary terms:** {termes_affiches}",
            f"**BM25 query:** {requetes['question_bm25']}",
            f"**Semantic query:** {requetes['question_semantique']}",
            "",
        ]

        for config in configs:
            bloc += [
                f"**{config}** - Hit@3: {statut(hits[config])}",
                "",
                "| # | score | DCI | product | document | page | excerpt |",
                "|---|---|---|---|---|---|---|",
            ]

            if not resultats[config]:
                bloc.append("| - | - | No results | | | | |")

            for rank, (index, score) in enumerate(resultats[config], 1):
                chunk = chunks[index]

                bloc.append(
                    f"| {rank} | {score:.3f} | "
                    f"{chunk['dci']} | {chunk['produit']} | "
                    f"{chunk['doc_type']} | {chunk['page']} | "
                    f"{extrait(chunk)} |"
                )

            bloc.append("")

        details.append("\n".join(bloc))

        # Terminal output
        print(f"\n{question['id']} - {question['type']}")
        print(f"   English dictionary terms: {termes_affiches}")
        print(
            "   Translation: "
            + (
                "available"
                if requetes["traduction_disponible"]
                else "unavailable (dictionary fallback)"
            )
        )

        if ext["correspondances"]:
            print(f"   Normalization: {correspondances}")

        if ext["proches"]:
            print(f"   Similar names (LASA): {proches}")

        for config in configs:
            print(
                f"   {config:<18} "
                f"Hit@3 {statut(hits[config]):<16} "
                f"{resume_dci(resultats[config], chunks)}"
            )

    # TOTAL HIT@3
    ligne_total = (
        "| **Total** | Hit@3 (evaluable questions) | "
        + " | ".join(
            f"**{hits}/{count}**"
            for hits, count in (totaux[config] for config in configs)
        )
        + " |"
    )

    # MARKDOWN REPORT
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    rapport = [
        "# Bilingual search comparison: BM25, Semantic and Hybrid retrieval",
        "",
        f"- Questions: {len(questions)} ({QUESTIONS_FILE.name})",
        f"- References: {REFERENCES_FILE.name}",
        f"- Experiment: {EXPERIENCE} "
        f"({MAX_WORDS} words maximum, overlap {OVERLAP_WORDS})",
        f"- Corpus: {len(chunks)} passages, including "
        f"{sum(chunk['doc_type'] == 'Nomenclature' for chunk in chunks)} "
        "nomenclature passages",
        f"- Embedding model: `{EMBEDDING_MODEL}` + ChromaDB",
        "- BM25 uses French normalized questions extended with English "
        "dictionary terms.",
        "- Semantic search uses the English translation of the normalized "
        "question, extended with English dictionary terms.",
        "- Hybrid search combines French/English BM25 retrieval with "
        "English semantic retrieval using RRF.",
        f"- Retrieval depth: Top-{K_SEARCH} passages per method.",
        f"- Hit@3 = True if at least one relevant passage is present in "
        f"the top {K_HIT}; otherwise False.",
        "",
        "## 1. Search strategy",
        "",
        "| Method | Query construction |",
        "|---|---|",
        "| BM25+N+EN | French question + English dictionary terms |",
        "| Semantic+N+EN | English translation + English dictionary terms |",
        "| Hybrid+N+EN | French/English BM25 + English Semantic |",
        "",
        "If the Groq translation is unavailable, the semantic query falls "
        "back to the French normalized question plus English dictionary terms. "
        "The report identifies this fallback for each question.",
        "",
        "## 2. Search results synthesis (Top-3)",
        "",
        "| Question | Type | DCI BM25+N+EN | DCI Semantic+N+EN | "
        "DCI Hybrid+N+EN | Common passages | BM25 top-1 | "
        "Semantic top-1 | Hybrid top-1 |",
        "|---|---|---|---|---|---|---|---|---|",
        *lignes_synthese,
        "",
        "> Common passages counts passages shared by the top-3 of all three methods.",
        "> Scores are not directly comparable: BM25, cosine similarity and "
        "RRF fusion use different scales.",
        "",
        "## 3. Hit@3 by question",
        "",
        "| Question | Type | " + " | ".join(configs) + " |",
        "|---|---|" + "---|" * len(configs),
        *lignes_hit,
        ligne_total,
        "",
        "> Not applicable is used for questions requiring refusal or without "
        "a defined relevant reference passage. Refusal evaluation is separate.",
        "",
        "## 4. Commercial-name normalization and English expansion",
        "",
        "| Question | Recognized commercial name -> DCI | "
        "Possible LASA names | French text after normalization | "
        "English dictionary terms |",
        "|---|---|---|---|---|",
        *lignes_norm,
        "",
        f"## 5. Provenance table ({meilleure}, top-{K_SEARCH})",
        "",
        "Source authority level: 1 = official Algerian source; "
        "2 = product SmPC/leaflet or nomenclature export; "
        "3 = foreign institution; 4 = professional website; "
        "5 = outside reference; 6 = article or image.",
        "",
        *bloc_prov,
        "## 6. Detailed results",
        "",
        *details,
    ]

    RAPPORT_FILE.write_text(
        "\n".join(rapport),
        encoding="utf-8"
    )

    # HIT@3 CSV
    with CSV_FILE.open(
        "w",
        encoding="utf-8-sig",
        newline=""
    ) as fichier:
        writer = csv.DictWriter(
            fichier,
            fieldnames=["question"] + configs
        )
        writer.writeheader()
        writer.writerows(csv_rows)

    # FINAL SUMMARY
    print("\nTOTAL HIT@3")
    print(
        " ; ".join(
            f"{config} {totaux[config][0]}/{totaux[config][1]}"
            for config in configs
        )
    )

    print(f"\nReport written: {RAPPORT_FILE.relative_to(ROOT)}")
    print(f"Hit@3 table: {CSV_FILE.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
