
import csv
import io
import os
import re
import subprocess
import sys
from collections import defaultdict

TOP_K = 10

METHODES = (
    "BM25",
    "Sémantique",
    "Hybride",
)

RACINE_SRC = os.path.dirname(os.path.abspath(__file__))

DECOUPAGES = {
    "1": "120/20",
    "2": "240/40",
    "3": "500/75",
}

ENTETE = [
    "exp",
    "nb_passages_total",
    "question",
    "question_recherchee",
    "termes_anglais_ajoutes",
    "attendu",
    "methode",
    "rang_passage",
    "indice_passage",
    "score",
    "passage_pertinent",
    "rang_premier_pertinent",
    "hit_at_1",
    "hit_at_3",
    "dci",
    "fichier",
    "texte_passage",
]

NB_COLONNES = len(ENTETE)

if len(sys.argv) > 2 and sys.argv[1] == "--worker":

    exp = sys.argv[2]
    os.environ["COGNIVEX_EXP"] = exp

    sys.path.insert(0, RACINE_SRC)

    import compare_search as cs

    from noms_commerciaux import (
        charger_table,
        etendre_question,
    )

    from traduction_fr_en import expansion_anglaise

    from rag_config import (
        charger_chunks,
        texte_indexe,
    )

    from recherche_hybride import RechercheHybride

    chunks = charger_chunks()

    if not chunks:
        raise SystemExit(
            "Aucun passage chargé : vérifiez les fichiers chunks."
        )

    table = charger_table()

    references = cs.charger_references()

    questions = (
        cs.charger_questions()
        + cs.charger_questions(
            cs.QUESTIONS_FILE.with_name("questions_llm.md")
        )
    )

    ids_questions = {q["id"] for q in questions}

    refs_absentes = sorted(
        ids_questions - set(references)
    )

    if refs_absentes:
        raise SystemExit(
            "Références manquantes pour : "
            + ", ".join(refs_absentes)
            + ". Vérifiez les fichiers de références."
        )
    bm25 = cs.BM25(
        [texte_indexe(c) for c in chunks]
    )

    semantique = cs.RechercheSemantique(chunks)

    hybride = RechercheHybride(
        bm25,
        semantique,
    )

    moteurs = {
        "BM25": bm25,
        "Sémantique": semantique,
        "Hybride": hybride,
    }

    writer = csv.writer(
        sys.stdout,
        quoting=csv.QUOTE_ALL,
    )

    for q in questions:

        question_originale = q["texte"]

        resultat_normalisation = etendre_question(
            question_originale,
            table,
        )

        question_n = resultat_normalisation[
            "question_etendue"
        ]

        termes_anglais = expansion_anglaise(
            question_n
        )

        termes_anglais = list(
            dict.fromkeys(termes_anglais)
        )

        question_recherchee = " ".join(
            [question_n] + termes_anglais
        ).strip()

        termes_ajoutes = " ; ".join(
            termes_anglais
        )

        ref = references[q["id"]]

        est_refus = (
            ref.get("attendu") == "refus"
            or not ref.get("pertinent")
        )

        for nom, moteur in moteurs.items():

            if nom == "Hybride":

                resultats = moteur.search(
                    question_recherchee,
                    TOP_K,
                    question_sem=question_recherchee,
                )

            else:

                resultats = moteur.search(
                    question_recherchee,
                    TOP_K,
                )

            rang_premier_pertinent = ""

            if not est_refus:

                for position, (indice, score) in enumerate(
                    resultats,
                    start=1,
                ):

                    if cs.est_pertinent(
                        chunks[indice],
                        ref["pertinent"],
                    ):

                        rang_premier_pertinent = position
                        break

            if est_refus:

                hit1 = ""
                hit3 = ""

            else:

                hit1 = int(
                    rang_premier_pertinent == 1
                )

                hit3 = int(
                    bool(rang_premier_pertinent)
                    and rang_premier_pertinent <= 3
                )

            if resultats:

                for position, (indice, score) in enumerate(
                    resultats,
                    start=1,
                ):

                    chunk = chunks[indice]

                    if est_refus:

                        pertinent = "N/A"

                    else:

                        pertinent = int(
                            cs.est_pertinent(
                                chunk,
                                ref["pertinent"],
                            )
                        )

                    dci = chunk.get("dci", "")

                    fichier = (
                        chunk.get("fichier", "")
                        .replace("\\", "/")
                        .split("/")[-1]
                    )

                    texte = texte_indexe(chunk)

                    writer.writerow([
                        exp,
                        len(chunks),
                        q["id"],
                        question_recherchee,
                        termes_ajoutes,
                        ref.get("attendu", ""),
                        nom,
                        position,
                        indice,
                        score,
                        pertinent,
                        rang_premier_pertinent,
                        hit1,
                        hit3,
                        dci,
                        fichier,
                        texte,
                    ])

            else:

                writer.writerow([
                    exp,
                    len(chunks),
                    q["id"],
                    question_recherchee,
                    termes_ajoutes,
                    ref.get("attendu", ""),
                    nom,
                    "",
                    "",
                    "",
                    "N/A",
                    rang_premier_pertinent,
                    hit1,
                    hit3,
                    "",
                    "",
                    "",
                ])

    raise SystemExit(0)

sys.path.insert(0, RACINE_SRC)

from rag_config import ROOT


lignes = []

for exp, label in DECOUPAGES.items():

    print(f"\nÉvaluation du découpage {label}...")

    proc = subprocess.run(
        [
            sys.executable,
            __file__,
            "--worker",
            exp,
        ],
        capture_output=True,
        text=True,
        encoding="utf-8",
        cwd=str(ROOT),
    )

    if proc.returncode:

        raise SystemExit(
            f"Échec découpage {label} :\n"
            f"{proc.stderr or proc.stdout}"
        )

    lecteur = csv.reader(
        io.StringIO(proc.stdout)
    )

    nombre = 0

    for numero, ligne in enumerate(
        lecteur,
        start=1,
    ):

        if not ligne:
            continue

        # Ignorer les messages hors CSV
        if ligne[0].strip() != exp:
            continue

        if len(ligne) != NB_COLONNES:

            raise SystemExit(
                f"Erreur CSV — découpage {label}, "
                f"ligne {numero} : "
                f"{len(ligne)} colonnes au lieu de "
                f"{NB_COLONNES}.\n"
                f"Contenu : {ligne}"
            )

        if ligne[6] not in METHODES:

            raise SystemExit(
                f"Méthode inconnue : {ligne[6]}"
            )

        lignes.append(ligne)
        nombre += 1

    if nombre == 0:

        raise SystemExit(
            f"Aucun résultat valide pour le découpage {label}."
        )

    print(
        f"{nombre} passages/résultats enregistrés "
        f"pour {label}."
    )

out = (
    ROOT
    / "docs"
    / "evaluation"
    / "hit3"
)

dossier_passages = (
    out / "hit3_par_passage"
)

dossier_passages.mkdir(
    parents=True,
    exist_ok=True,
)

csv_global = (
    out / "les_resultats_passages.csv"
)

md_path = (
    out / "synthese_hit3_par_passage.md"
)

groupes = defaultdict(list)

for ligne in lignes:

    exp = ligne[0]
    methode = ligne[6]

    groupes[(exp, methode)].append(ligne)


# ============================================================
# CSV GLOBAL
# ============================================================

with csv_global.open(
    "w",
    newline="",
    encoding="utf-8-sig",
) as f:

    writer = csv.writer(f)

    writer.writerow(ENTETE)
    writer.writerows(lignes)

noms_fichiers = {
    "BM25": "BM25.csv",
    "Sémantique": "Semantique.csv",
    "Hybride": "Hybride.csv",
}

for exp, label in DECOUPAGES.items():

    dossier_exp = (
        dossier_passages
        / label.replace("/", "_")
    )

    dossier_exp.mkdir(
        parents=True,
        exist_ok=True,
    )

    for methode in METHODES:

        chemin = (
            dossier_exp
            / noms_fichiers[methode]
        )

        resultats = groupes.get(
            (exp, methode),
            [],
        )

        with chemin.open(
            "w",
            newline="",
            encoding="utf-8-sig",
        ) as f:

            writer = csv.writer(f)

            writer.writerow(ENTETE)
            writer.writerows(resultats)

        print(f"Fichier créé : {chemin}")

resultats_questions = {}

for ligne in lignes:

    cle = (
        ligne[0],
        ligne[2],
        ligne[6],
    )

    if cle not in resultats_questions:

        resultats_questions[cle] = ligne

qids = sorted(
    {
        ligne[2]
        for ligne in lignes
    },
    key=lambda x: int(
        re.search(r"\d+", x).group()
    ),
)

attendus = {}

for q in qids:

    ligne = next(
        l for l in lignes
        if l[2] == q
    )

    attendus[q] = ligne[5]


nb_passages = {}

for exp in DECOUPAGES:

    ligne = next(
        l for l in lignes
        if l[0] == exp
    )

    nb_passages[exp] = ligne[1]


def ligne_resultat(exp, question, methode):

    return resultats_questions[
        (exp, question, methode)
    ]


def hit_cell(exp, question, methode):

    l = ligne_resultat(
        exp,
        question,
        methode,
    )

    if l[5] == "refus":

        return "N/A (sans réponse)"

    rang = (
        int(l[11])
        if l[11]
        else None
    )

    h1 = l[12] == "1"
    h3 = l[13] == "1"

    rang_txt = (
        f"rang {rang}"
        if rang
        else ">10"
    )

    return (
        f"{'✓' if h3 else '✗'} "
        f"{rang_txt} "
        f"(H@1={'1' if h1 else '0'})"
    )

md = [

    "# Évaluation Hit@1 / Hit@3 \n",

    "**Protocole :** les trois méthodes utilisent la normalisation "
    "N (nom commercial → DCI) et l'expansion bilingue EN. "
    "Les termes anglais sont ajoutés à la requête normalisée.\n",

    "**Évaluation individuelle :** chaque passage retrouvé dans le "
    "Top 10 est enregistré sur une ligne distincte avec son rang, "
    "son score, sa DCI, son fichier source et son statut de pertinence.\n",

    "**Hit@1 :** le premier passage pertinent est au rang 1.\n",

    "**Hit@3 :** le premier passage pertinent apparaît dans les "
    "trois premiers résultats.\n",

    "**Questions attendues en refus :** elles sont conservées avec "
    "Hit@1/Hit@3 = N/A.\n",
]


for methode in METHODES:

    md += [

        f"\n## {methode} — activées\n",

        "| Question | Attendu | "
        + " | ".join(
            f"{label} ({nb_passages[exp]} passages)"
            for exp, label in DECOUPAGES.items()
        )
        + " |",

        "|---|---|" + "---|" * len(DECOUPAGES),
    ]

    for q in qids:

        cells = [
            hit_cell(
                exp,
                q,
                methode,
            )
            for exp in DECOUPAGES
        ]

        md.append(
            f"| {q} | {attendus[q]} | "
            + " | ".join(cells)
            + " |"
        )

md += [

    "\n## Synthèse des résultats\n",

    "| Méthode | Découpage | Hit@1 | Hit@3 | Questions avec réponse |",

    "|---|---:|---:|---:|---:|",
]

for methode in METHODES:

    for exp, label in DECOUPAGES.items():

        valides = [

            ligne_resultat(
                exp,
                q,
                methode,
            )

            for q in qids

            if ligne_resultat(
                exp,
                q,
                methode,
            )[5] == "reponse"
        ]

        total = len(valides)

        h1 = sum(
            l[12] == "1"
            for l in valides
        )

        h3 = sum(
            l[13] == "1"
            for l in valides
        )

        md.append(
            f"| {methode} | {label} | "
            f"{h1}/{total} | {h3}/{total} | {total} |"
        )

nouvelles = [

    q for q in qids

    if int(
        re.search(r"\d+", q).group()
    ) >= 9
]

md += [

    "\n## Résultats des questions neuves (Q9–Q16)\n",

    "Les questions attendues en refus sont affichées comme N/A "
    "et ne sont pas incluses dans les taux Hit.\n",
]

for methode in METHODES:

    md += [

        f"\n### {methode}\n",

        "| Question | Attendu | 120/20 | 240/40 | 500/75 |",

        "|---|---|---|---|---|",
    ]

    for q in nouvelles:

        md.append(

            f"| {q} | {attendus[q]} | "

            + " | ".join(
                hit_cell(
                    exp,
                    q,
                    methode,
                )
                for exp in DECOUPAGES
            )

            + " |"
        )

md += [

    "\n## Paramètres et limites\n",

    "- Normalisation N activée avant l'expansion bilingue.",

    "- Expansion EN activée avec expansion_anglaise() depuis traduction_en_fr.py.",

    "- La question originale est conservée et les termes anglais sont ajoutés.",

    "- Les trois moteurs reçoivent la requête N+EN.",

    "- Le moteur hybride utilise Reciprocal Rank Fusion (RRF).",

    "- Chaque passage retrouvé est conservé individuellement dans les fichiers CSV.",

    "- La colonne question_recherchee permet de vérifier la requête réellement envoyée.",

    "- La colonne termes_anglais_ajoutes permet de contrôler les termes issus du lexique.",

    "- Les rangs affichés sont limités au Top 10.",

    "- `>10` signifie que le passage de référence n'a pas été retrouvé dans les dix premiers résultats.",

    "- Les questions attendues en refus ne contribuent pas aux dénominateurs Hit@1/Hit@3.",

    "- Les résultats ne sont valides que si les bases vectorielles correspondent aux fichiers chunks de leurs découpages respectifs.",

]

md_path.write_text(
    "\n".join(md) + "\n",
    encoding="utf-8",
)

print("\n" + "=" * 55)
print("ÉVALUATION TERMINÉE")
print("=" * 55)

print(
    f"Nombre total de lignes de passages : {len(lignes)}"
)

print(
    f"CSV global : {csv_global}"
)

print(
    f"Dossier des passages séparés : {dossier_passages}"
)

print(
    f"Synthèse : {md_path}"
)

