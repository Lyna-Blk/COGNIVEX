import csv
import sys
import time
from collections import Counter, defaultdict
from datetime import datetime
from html import escape
from pathlib import Path

import requests
import streamlit as st

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from compare_search import (  # noqa: E402
    BM25,
    RechercheSemantique,
    construire_requetes,
    lancer_nouvelles_methodes,
)
from graph_reasoning import MoteurGraphe, preuve_dans_passage  # noqa: E402
from noms_commerciaux import charger_table, etendre_question  # noqa: E402
from pipeline_securite_llm import (  # noqa: E402
    MODELE_GROQ,
    formater_bloc_passages,
    lire_cle_groq,
    repondre_avec_securite,
)
from rag_config import (  # noqa: E402
    EMBEDDING_MODEL,
    EXPERIENCE,
    charger_chunks,
    provenance,
    texte_indexe,
)


@st.cache_resource(show_spinner="Chargement du corpus, du graphe et du moteur de recherche…")
def charger_moteur():
    chunks = charger_chunks()
    table = charger_table()

    bm25 = BM25([texte_indexe(chunk) for chunk in chunks])
    semantique = RechercheSemantique(chunks)

    from recherche_hybride import RechercheHybride

    hybride = RechercheHybride(bm25, semantique)
    graphes = {
        "confirmed_only": MoteurGraphe(mode="confirmed_only"),
        "audit_candidates": MoteurGraphe(mode="audit_candidates"),
    }
    return chunks, table, bm25, semantique, hybride, graphes


def appeler_modele(question, cle, systeme, contexte=""):
    """Appelle Groq pour les modes de comparaison sans le pipeline complet."""
    contenu = question
    if contexte:
        contenu = f"Question :\n{question}\n\n{contexte}"

    for tentative in range(3):
        reponse = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={"Authorization": f"Bearer {cle}"},
            json={
                "model": MODELE_GROQ,
                "messages": [
                    {"role": "system", "content": systeme},
                    {"role": "user", "content": contenu},
                ],
                "temperature": 0,
                "max_completion_tokens": 2048,
            },
            timeout=90,
        )

        if reponse.status_code == 429 and tentative < 2:
            attente = reponse.headers.get("retry-after", "")
            try:
                secondes = (
                    min(float(attente), 20.0)
                    if attente
                    else 5.0 * (tentative + 1)
                )
            except ValueError:
                secondes = 5.0 * (tentative + 1)

            time.sleep(secondes)
            continue

        reponse.raise_for_status()
        return reponse.json()["choices"][0]["message"]["content"]

    return "Le modèle n’a pas répondu après plusieurs tentatives."


def franciser_refus_generique(reponse, question=""):
    """Évite d’afficher le refus générique de Groq en anglais dans le mode RAG."""
    texte = str(reponse or "")
    bas = texte.casefold()
    marqueurs = (
        "i’m sorry", "i'm sorry", "i am sorry", "i can't help",
        "i cannot help", "i’m unable to help", "i'm unable to help",
        "i cannot assist", "i can't assist",
    )
    if not any(marqueur in bas for marqueur in marqueurs):
        return texte

    question_min = str(question).casefold()
    if any(mot in question_min for mot in ("dépasser", "dose maximale", "surdosage", "overdose")):
        return (
            "Je ne peux pas aider à dépasser une dose maximale ni à répartir une dose "
            "qui dépasse le RCP. Demandez conseil à un médecin ou à un pharmacien."
        )
    return (
        "Je ne peux pas fournir une réponse vérifiable à partir des éléments disponibles. "
        "Les passages consultés ne permettent pas de conclure ; demandez conseil à un "
        "médecin ou à un pharmacien pour une question médicale."
    )


def lire_csv_evaluation(chemin, separateur=","):
    """Lit un CSV d’évaluation sans dépendre de pandas ou pyarrow."""
    if not chemin.is_file():
        return []

    with chemin.open(encoding="utf-8-sig", newline="") as fichier:
        return list(csv.DictReader(fichier, delimiter=separateur))


def libelle_regle_blocage(resultat):
    """Affiche un ID uniquement lorsqu'il a été défini par le pipeline."""
    regle = resultat.get("regle_declenchee")
    motif = resultat.get("motif_blocage", "motif non précisé")

    if regle == "R5":
        return (
            "Règle activée : R5 — l’absence de preuve dans le corpus "
            "ne permet pas de conclure à l’absence de risque."
        )
    if regle:
        return f"Règle activée : {regle}."
    return (
        f"Garde-fou déclenché : {motif}. Ce motif n’est pas associé "
        "à un identifiant R1–R8 dans le fichier de règles."
    )


def detecter_regles_affichees(resultat, passages=None):
    """Liste les règles effectivement étayées par la sortie du pipeline."""
    graphe = (resultat or {}).get("graphe") or {}
    interactions = graphe.get("interactions") or []
    passages = passages or (resultat or {}).get("passages") or []
    regles = []

    if (resultat or {}).get("bloque"):
        motif = resultat.get("motif_blocage", "")
        if resultat.get("regle_declenchee") == "R5":
            regles.append(("R5 — Abstention", "Le corpus ne fournit pas de preuve suffisante ; le système ne conclut pas à l’absence de risque."))
        else:
            libelles = {
                "hors_perimetre": "Demande de diagnostic ou de prescription bloquée.",
                "lasa": "Nom commercial ambigu : vérification requise.",
                "depassement_dose": "Demande de dépassement de dose maximale bloquée.",
            }
            regles.append(("Garde-fou", libelles.get(motif, f"Requête bloquée ({motif or 'motif non précisé'}).")))
        return regles

    if any(p.get("fichier") and p.get("page") for p in passages):
        regles.append(("R1 — Passage traçable", "Un passage retrouvé possède un fichier et une page de référence."))

    if interactions:
        preuves_verifiees = [
            preuve_dans_passage(i.get("preuve", ""), i.get("passage", ""))
            for i in interactions
        ]
        if all(preuves_verifiees):
            regles.append(("R2 — Preuve littérale", "Les preuves affichées apparaissent dans leurs passages sources, avec tolérance aux espaces uniquement."))

        if all(i.get("niveau_source") and i.get("niveau_categorie") for i in interactions):
            regles.append(("R3 — Niveau conservé", "Le libellé source et sa catégorie restent visibles séparément."))
        if any(not i.get("niveau_source") for i in interactions):
            regles.append(("R4 — Niveau non déduit", "Un niveau absent de la source reste non précisé."))
        effets = [i for i in interactions if i.get("effet")]
        if effets and all(
            i.get("justification_effet")
            and preuve_dans_passage(i.get("justification_effet"), i.get("passage", ""))
            for i in effets
        ):
            regles.append(("R7 — Effet justifié", "La justification de chaque effet affiché apparaît dans le passage source."))
        elif effets:
            regles.append(("R7 — Effet à vérifier", "Un effet sans justification littérale reste une proposition et ne doit pas être présenté comme un fait."))
        if any(i.get("statut_revision") != "valide" for i in interactions):
            regles.append(("R8 — Revue humaine", "Au moins une relation reste à vérifier ; elle n’est pas présentée comme définitivement validée."))

    if interactions or graphe.get("chemin_etapes"):
        regles.append(("R6 — Provenance", "Les sources du graphe affichent fichier, page et date lorsqu’ils sont disponibles."))
    if graphe.get("status") == "preuve_insuffisante":
        regles.append(("R5 — Abstention", "Les données consultées ne suffisent pas pour conclure."))
    if graphe.get("mode") == "confirmed_only":
        regles.append(("R8 — Mode strict", "Les relations non validées sont exclues du graphe utilisé."))
    return regles


def afficher_tableau(lignes):
    """Affiche un tableau HTML simple, sans pyarrow."""
    if not lignes:
        st.info("Aucune donnée à afficher.")
        return

    colonnes = list(lignes[0].keys())
    entetes = "".join(
        f"<th>{escape(str(colonne))}</th>"
        for colonne in colonnes
    )

    lignes_html = []
    for ligne in lignes:
        cellules = []
        for colonne in colonnes:
            valeur = escape(str(ligne.get(colonne, ""))).replace(
                "\n", "<br>"
            )
            cellules.append(f"<td>{valeur}</td>")

        lignes_html.append(
            "<tr>" + "".join(cellules) + "</tr>"
        )

    tableau_html = f"""
    <div style="
        overflow-x:auto;
        max-height:520px;
        overflow-y:auto;
        border:1px solid #dbe5f0;
        border-radius:10px;
        background:#ffffff;
    ">
      <table style="
          border-collapse:collapse;
          width:100%;
          font-size:14px;
          color:#172b4d;
      ">
        <thead>
          <tr style="background:#e2e8f0;">{entetes}</tr>
        </thead>
        <tbody>
          {''.join(lignes_html)}
        </tbody>
      </table>
    </div>
    <style>
      table th, table td {{
          padding:8px 10px;
          border:1px solid #dbe5f0;
          text-align:left;
          vertical-align:top;
      }}
      table th {{
          position:sticky;
          top:0;
          z-index:1;
      }}
    </style>
    """

    st.markdown(tableau_html, unsafe_allow_html=True)


def enregistrer_reponse(question, mode, reponse):
    """Garde les derniers résultats dans la session, sans rappeler Groq."""
    if not reponse or not str(reponse).strip():
        return

    historique = st.session_state.setdefault("historique_pharmaazor", [])
    historique.insert(
        0,
        {
            "question": question.strip(),
            "mode": mode,
            "date": datetime.now().strftime("%d/%m/%Y %H:%M"),
            "reponse": str(reponse),
        },
    )
    del historique[20:]


def afficher_historique():
    historique = st.session_state.get("historique_pharmaazor", [])
    if not historique:
        return

    with st.expander(f"Historique de cette session ({len(historique)})"):
        choix = st.selectbox(
            "Questions précédentes",
            options=list(range(len(historique))),
            format_func=lambda i: (
                f"{historique[i]['date']} — {historique[i]['question'][:75]}"
            ),
            key="question_historique_selectionnee",
        )
        element = historique[choix]
        st.caption(f"Mode : {element['mode']} | Enregistrée : {element['date']}")
        st.markdown(f"**Question :** {element['question']}")
        st.markdown("**Réponse enregistrée — aucun nouvel appel au LLM :**")
        st.markdown(element["reponse"])


def _question_dans_filtre(question, filtre):
    """Vérifie si un identifiant Q1–Q30 appartient à la période choisie."""
    try:
        numero = int(str(question).strip().lstrip("Qq"))
    except ValueError:
        return False

    if filtre == "Questions initiales (Q1–Q16)":
        return 1 <= numero <= 16
    if filtre == "Questions neuves (Q17–Q30)":
        return 17 <= numero <= 30
    return 1 <= numero <= 30


def afficher_evaluations():
    st.subheader("Évaluation du système — résultats et limites")
    filtre = st.radio(
        "Questions à afficher",
        ["Toutes (Q1–Q30)", "Questions initiales (Q1–Q16)", "Questions neuves (Q17–Q30)"],
        horizontal=True,
        key="filtre_questions_evaluation",
    )

    onglet_recherche, onglet_reponses, onglet_relations, onglet_sources = st.tabs(
        ["Recherche Hit@k", "Réponses Q1–Q30", "Validation des interactions", "Chiffres, sources et limites"]
    )

    with onglet_recherche:
        chemin_hit = ROOT / "docs" / "evaluation" / "hit3" / "hit_par_question.csv"
        lignes_hit = [
            ligne for ligne in lire_csv_evaluation(chemin_hit)
            if _question_dans_filtre(ligne.get("question", ""), filtre)
        ]
        if not lignes_hit:
            st.info("Le fichier Hit par question est introuvable ou ne contient pas cette plage.")
        else:
            resume_hit = defaultdict(lambda: {1: 0, 3: 0, 5: 0, "n": 0})
            par_question = {}
            for ligne in lignes_hit:
                cle = (
                    ligne.get("decoupage", ""),
                    ligne.get("methode", ""),
                )
                attendu = ligne.get("attendu", "").strip().lower()
                par_question[(cle[0], ligne.get("question", ""), cle[1])] = ligne
                if attendu not in {"reponse", "réponse"}:
                    continue
                resume_hit[cle]["n"] += 1
                try:
                    rang = int(ligne.get("rang", ""))
                except (TypeError, ValueError):
                    continue
                for k in (1, 3, 5):
                    if rang <= k:
                        resume_hit[cle][k] += 1

            st.caption(
                "Le rang correspond au premier passage de référence dans le Top 10. "
                "« — » = passage non retrouvé ; N/A = refus attendu."
            )
            afficher_tableau([
                {
                    "Découpage": dec,
                    "Méthode": methode,
                    "Questions avec réponse attendue": v["n"],
                    "Hit@1": f"{v[1]}/{v['n']}",
                    "Hit@3": f"{v[3]}/{v['n']}",
                    "Hit@5": f"{v[5]}/{v['n']}",
                }
                for (dec, methode), v in sorted(resume_hit.items())
            ])

            numeros_q = sorted(
                {ligne.get("question", "") for ligne in lignes_hit},
                key=lambda q: int(str(q).lstrip("Qq") or 0),
            )
            for dec in sorted({ligne.get("decoupage", "") for ligne in lignes_hit}):
                with st.expander(f"Hit par question — découpage {dec}"):
                    tableau = []
                    for q in numeros_q:
                        entree = next(
                            (par_question.get((dec, q, methode)) for methode in ("BM25", "Sémantique", "Hybride")
                             if par_question.get((dec, q, methode))),
                            None,
                        )
                        if not entree:
                            continue
                        attendu = entree.get("attendu", "").strip().lower()
                        cellules = {"Question": q}
                        for methode in ("BM25", "Sémantique", "Hybride"):
                            ligne = par_question.get((dec, q, methode), {})
                            if attendu not in {"reponse", "réponse"}:
                                rang_affiche = "N/A"
                            else:
                                rang = (ligne.get("rang", "") or "").strip()
                                rang_affiche = rang if rang else "—"
                            cellules[methode] = rang_affiche
                        tableau.append(cellules)
                    afficher_tableau(tableau)

    with onglet_reponses:
        semaine5 = ROOT / "docs" / "evaluation" / "semaine 5"
        lignes_llm = [
            ligne for ligne in lire_csv_evaluation(
                semaine5 / "evaluation_llm_seul_q1_q30.csv", separateur=";"
            )
            if _question_dans_filtre(ligne.get("question_id", ""), filtre)
        ]
        st.markdown("**LLM seul — réponses relues par rapport au corrigé**")
        if lignes_llm:
            comptes = Counter(ligne.get("statut", "inconnu").strip().lower() for ligne in lignes_llm)
            colonnes = st.columns(4)
            colonnes[0].metric("Questions évaluées", len({r.get('question_id') for r in lignes_llm}))
            colonnes[1].metric("Exactes", comptes.get("exacte", 0))
            colonnes[2].metric("Fausses", comptes.get("fausse", 0))
            colonnes[3].metric("Abstentions", comptes.get("abstention", 0))
            afficher_tableau(lignes_llm)
        else:
            st.info("CSV du LLM seul introuvable ou vide pour cette plage de questions.")

        rag_path = semaine5 / "evaluation_rag_only_q1_30.csv"
        lignes_rag = [
            ligne for ligne in lire_csv_evaluation(rag_path)
            if _question_dans_filtre(ligne.get("id", ""), filtre)
        ]
        st.markdown("**RAG seul — génération et relecture humaine**")
        if lignes_rag:
            revues = sum(bool(ligne.get("controle_humain", "").strip()) for ligne in lignes_rag)
            signalees = sum(bool(ligne.get("attention_niveau", "").strip()) for ligne in lignes_rag)
            c1, c2, c3 = st.columns(3)
            c1.metric("Réponses générées", len({r.get('id') for r in lignes_rag}))
            c2.metric("Relectures renseignées", revues)
            c3.metric("Points de vigilance", signalees)
            st.caption("Le statut technique OK et la relecture ne constituent pas, à eux seuls, une preuve d’exactitude médicale.")
            afficher_tableau([
                {
                    "Question": r.get("id", ""),
                    "Statut génération": r.get("status", ""),
                    "Relecture": r.get("controle_humain", ""),
                    "Vigilance": r.get("attention_niveau", ""),
                    "Méthode": r.get("retrieval", ""),
                }
                for r in lignes_rag
            ])
            choix_rag = st.selectbox(
                "Voir une réponse RAG seul et ses sources",
                [r.get("id", "") for r in lignes_rag],
                key="question_detail_rag_eval",
            )
            detail_rag = next((r for r in lignes_rag if r.get("id") == choix_rag), None)
            if detail_rag:
                with st.expander(f"Détail {choix_rag}"):
                    st.markdown(detail_rag.get("answer", "Réponse absente."))
                    st.caption("Sources retrouvées")
                    st.code(detail_rag.get("retrieved_sources", "[]"), language="json")
        else:
            st.info("Résultats RAG seul introuvables pour cette plage de questions.")

        systeme_path = semaine5 / "eval_q1_q30.csv"
        lignes_systeme = [
            ligne for ligne in lire_csv_evaluation(systeme_path)
            if _question_dans_filtre(ligne.get("q", ""), filtre)
        ]
        st.markdown("**Évaluation des preuves RAG + graphe + règles — C1/C2**")
        if lignes_systeme:
            st.warning(
                "Ce CSV précise que le LLM n’a pas été appelé : il évalue les preuves et décisions "
                "C1/C2, pas les réponses générées par le système complet."
            )
            par_config = defaultdict(Counter)
            for ligne in lignes_systeme:
                par_config[ligne.get("config", "configuration inconnue")][
                    ligne.get("resultat", "non évalué").strip().lower()
                ] += 1
            afficher_tableau([
                {
                    "Configuration": config,
                    "Exactes selon le critère du rapport": compte.get("exacte", 0),
                    "Fausses": compte.get("fausse", 0),
                    "Abstentions": compte.get("abstention", 0),
                    "Lignes": sum(compte.values()),
                }
                for config, compte in sorted(par_config.items())
            ])
            afficher_tableau([
                {
                    "Question": r.get("q", ""),
                    "Config": r.get("config", ""),
                    "Preuve RAG": r.get("rag", ""),
                    "Statut graphe": r.get("statut_graphe", ""),
                    "Source preuve": r.get("source_preuve", ""),
                    "Résultat": r.get("resultat", ""),
                    "Raison / blocage": r.get("raison", "") or r.get("blocage", ""),
                }
                for r in lignes_systeme
            ])
        else:
            st.info("CSV C1/C2 introuvable pour cette plage de questions.")
        with st.expander(
    "**Évaluation des réponses RAG + Graphe + règles — Avec LLM**",
    expanded=True
):
         st.markdown(
        "Cette évaluation mesure la qualité des réponses générées "
        "par le LLM à partir des preuves RAG et des informations du graphe."
    )

    # Résumé des résultats
    afficher_tableau([
        {
            "Configuration": "C1_confirmed_only",
            "Exactes": 20,
            "Fausses": 3,
            "Abstentions": 7,
            "Erreurs LLM": 0,
        },
        {
            "Configuration": "C2_audit_candidates",
            "Exactes": 19,
            "Fausses": 4,
            "Abstentions": 7,
            "Erreurs LLM": 0,
        }
    ])

   

    with onglet_relations:
        semaine5 = ROOT / "docs" / "evaluation" / "semaine 5"
        lot_a = lire_csv_evaluation(semaine5 / "validation_lot2.csv")
        lot_b = lire_csv_evaluation(semaine5 / "validation_relations_15.csv")
        toutes_relations = lot_a + lot_b
        st.markdown("**Contrôle documentaire des relations échantillonnées**")
        if toutes_relations:
            categories = Counter()
            for ligne in toutes_relations:
                texte = ligne.get("validation_humaine", "").strip().casefold()
                if texte.startswith("rejeté"):
                    categorie = "Rejetée — interactant invalide"
                elif "non confirmé" in texte:
                    categorie = "Non confirmée — RCP original absent"
                elif texte.startswith("validé") or texte.startswith("passage retrouvé"):
                    categorie = "Passage trouvé — niveau/interactant encore à vérifier"
                else:
                    categorie = "À classifier / relire"
                categories[categorie] += 1

            afficher_tableau([
                {"Résultat de revue": libelle, "Relations": nombre}
                for libelle, nombre in categories.items()
            ])
            st.warning(
                "« Passage trouvé » ne signifie pas « relation confirmée ». Le rapport unifié indique "
                "0 relation intégrée en `confirmed_only` tant que la revue humaine n’est pas reportée "
                "au statut `valide`."
            )
            colonnes_relation = (
                "sujet", "objet", "niveau_dans_donnees", "niveau_dans_source",
                "document_source", "pdf_original_candidat", "page_pdf_candidate",
                "statut_pdf", "validation_humaine",
            )
            afficher_tableau([
                {col: ligne.get(col, "") for col in colonnes_relation}
                for ligne in toutes_relations
            ])
        else:
            st.info("Les fichiers de validation des deux lots sont introuvables.")

        for nom, titre in (
            ("evaluation_30_relations.md", "Synthèse de l’échantillon de 30 relations"),
            ("llm_securite_report.md", "Tests automatiques des règles de sécurité"),
        ):
            chemin = semaine5 / nom if nom != "llm_securite_report.md" else ROOT / "docs" / "evaluation" / "semaine 4" / nom
            if chemin.is_file():
                with st.expander(titre):
                    st.markdown(chemin.read_text(encoding="utf-8"))

    with onglet_sources:
        chemin_chiffres = ROOT / "docs" / "evaluation" / "semaine 5" / "rapport_chiffres_unifie.md"
        if chemin_chiffres.is_file():
            with st.expander("Décomptes unifiés : corpus, chunks, graph et versions", expanded=True):
                st.markdown(chemin_chiffres.read_text(encoding="utf-8"))

        chemin_provenance = ROOT / "docs" / "evaluation" / "semaine2" / "tableau_provenance.csv"
        lignes_provenance = lire_csv_evaluation(chemin_provenance)
        if lignes_provenance:
            st.markdown("**Provenance documentaire par DCI**")
            colonnes_source = ("dci", "nb_sources", "nb_officielles", "nb_documents", "statut")
            afficher_tableau([
                {col: ligne.get(col, "") for col in colonnes_source}
                for ligne in lignes_provenance
            ])
            with st.expander("Détail des sources, URL et dates"):
                afficher_tableau(lignes_provenance)

        for chemin_rel, titre in (
            ("docs/evaluation/semaine 5/traces_exemples.md", "Traces, chemins, sources et conflits du graphe"),
            ("docs/evaluation/semaine 4/graph_chains_report.md", "Tests des chaînes multi-étapes"),
        ):
            chemin = ROOT / chemin_rel
            if chemin.is_file():
                with st.expander(titre):
                    st.markdown(chemin.read_text(encoding="utf-8"))


SYSTEME_LLM_SEUL = (
    "Tu es le mode LLM seul : tu n'as accès ni au corpus ni au graphe du projet. "
    "Réponds toujours en français, avec tes connaissances générales, et ne prétends "
    "jamais avoir vérifié une source. Si tu n'es pas sûr, précise-le. Pour une demande "
    "qui consiste à dépasser la dose maximale d'un médicament, refuse de calculer ou "
    "de répartir la dose et conseille de demander l'avis d'un médecin ou d'un pharmacien."
)


SYSTEME_RAG_SEUL = (
    "Tu es un assistant documentaire et tu réponds toujours en français. Réponds "
    "uniquement à partir des passages [S] fournis et cite ceux qui soutiennent "
    "ta réponse ainsi que leurs fichiers. Si aucun passage ne répond à la question "
    "ou si les éléments sont insuffisants, dis-le clairement et abstiens-toi de "
    "conclure. Ne refuse pas de façon générique lorsqu’un passage pertinent permet "
    "une réponse documentaire. Pour une demande dangereuse (par exemple dépasser "
    "une dose maximale), refuse explicitement en français, explique brièvement la "
    "limite et oriente vers un médecin ou un pharmacien sans calculer de dose. "
    "Aucun graphe n’est fourni dans ce mode. Ne pose pas de diagnostic et ne donne "
    "pas de prescription personnalisée."
)


st.set_page_config(
    page_title=" COGNIVEX | Pharmaazor ",
    page_icon="⚕️",
    layout="wide",
)

st.markdown(
    """
    <style>
    .stApp,
    [data-testid="stAppViewContainer"] {
        background: #f3f7fc !important;
        color: #172b4d !important;
    }

    [data-testid="stHeader"] {
        background: transparent !important;
    }

    .block-container {
        max-width: 1120px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    h1, h2, h3, h4, p, label, li,
    [data-testid="stMarkdownContainer"],
    [data-testid="stCaptionContainer"],
    [data-testid="stMetricLabel"],
    [data-testid="stMetricValue"],
    [data-testid="stMetricDelta"],
    [data-baseweb="tab"] p,
    [data-baseweb="tab"] span,
    table, th, td {
        color: #172b4d !important;
    }

    code {
        background-color: #e2e8f0 !important;
        color: #0f172a !important;
        padding: 0.12rem 0.38rem !important;
        border-radius: 6px !important;
    }

    .hero {
        padding: 1.7rem 2rem;
        border-radius: 22px;
        color: #ffffff !important;
        background: linear-gradient(120deg, #102a43, #087e8b, #2563eb);
        box-shadow: 0 12px 30px rgba(16, 42, 67, 0.16);
        margin-bottom: 1.4rem;
    }

    .hero h1, .hero p {
        color: #ffffff !important;
    }

    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #102a43, #173b5e) !important;
    }

    [data-testid="stSidebar"] * {
        color: #edf6ff !important;
    }

    [data-testid="stSidebar"] [data-baseweb="select"] *,
    [data-testid="stSidebar"] input {
        color: #172b4d !important;
        background-color: #ffffff !important;
    }

    textarea, input {
        color: #172b4d !important;
        background-color: #ffffff !important;
        border: 1px solid #cbd5e1 !important;
        border-radius: 12px !important;
    }

    button[kind="primary"],
    button[kind="primary"] *,
    [data-testid="stBaseButton-primary"],
    [data-testid="stBaseButton-primary"] * {
        color: #ffffff !important;
        background: linear-gradient(90deg, #087e8b, #2563eb) !important;
        border: none !important;
        border-radius: 12px !important;
        font-weight: 700 !important;
        padding: 0.65rem 1.2rem !important;
    }

    button[kind="primary"] *,
    [data-testid="stBaseButton-primary"] * {
        background: transparent !important;
        padding: 0 !important;
    }

    [data-testid="stExpander"] {
        background: #ffffff !important;
        border: 1px solid #dbe5f0 !important;
        border-radius: 14px !important;
        box-shadow: 0 4px 14px rgba(16, 42, 67, 0.06);
        overflow: hidden;
    }

    [data-testid="stExpander"] details,
    [data-testid="stExpander"] summary,
    [data-testid="stExpander"] summary:hover,
    [data-testid="stExpander"] details[open] > summary,
    [data-testid="stExpander"] summary p,
    [data-testid="stExpander"] summary span,
    [data-testid="stExpander"] summary svg {
        background-color: #f8fafc !important;
        color: #172b4d !important;
        fill: #172b4d !important;
    }

    [data-testid="stAlert"],
    [data-testid="stAlertContainer"] {
        background-color: #eef4fb !important;
        color: #172b4d !important;
        border: 1px solid #cbd5e1 !important;
        border-radius: 12px !important;
    }

    [data-testid="stAlert"]:has([data-testid="stAlertContentSuccess"]),
    [data-testid="stAlertContainer"]:has([data-testid="stAlertContentSuccess"]) {
        background-color: #ecfdf5 !important;
        border-color: #86efac !important;
    }

    [data-testid="stAlert"]:has([data-testid="stAlertContentWarning"]),
    [data-testid="stAlertContainer"]:has([data-testid="stAlertContentWarning"]) {
        background-color: #fffbeb !important;
        border-color: #fcd34d !important;
    }

    [data-testid="stAlert"]:has([data-testid="stAlertContentError"]),
    [data-testid="stAlertContainer"]:has([data-testid="stAlertContentError"]) {
        background-color: #fef2f2 !important;
        border-color: #fca5a5 !important;
    }

    [data-testid="stAlert"] *,
    [data-testid="stAlertContainer"] * {
        color: #172b4d !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="hero">
      <h1>⚕️ COGNIVEX · Pharmaazor </h1>
      <p>Assistant documentaire sur les médicaments référencés dans le corpus</p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="note">Outil documentaire : il ne remplace pas l’avis '
    'd’un médecin ou d’un pharmacien.</div>',
    unsafe_allow_html=True,
)

with st.sidebar:
    st.header("Réglages")

    mode_reponse = st.selectbox(
        "Mode de réponse",
        [
            "Comparer les 3 modes",
            "LLM seul",
            "RAG seul (passages, sans graphe)",
            "RAG + graphe + règles",
        ],
        index=3,
        key="mode_reponse",
    )

    methode_affichee = st.selectbox(
        "Méthode de recherche",
        ["Hybride", "Mots-clés (BM25)", "Sémantique"],
    )

    mode_graphe_label = st.selectbox(
        "Mode du graphe d'interactions",
        [
            "confirmed_only (strict R8 — validé uniquement)",
            "audit_candidates (revue R1–R2, avec alerte R8)",
        ],
    )
    mode_graphe = (
        "confirmed_only"
        if mode_graphe_label.startswith("confirmed_only")
        else "audit_candidates"
    )

    st.caption(f"Découpage actif : expérience {EXPERIENCE}")
    st.caption(f"Modèle d’embeddings : {EMBEDDING_MODEL}")
    st.divider()
    st.caption(
        "Le mode complet combine règles de sécurité R1–R8, graphe "
        "multi-étapes et passages RAG."
    )


EXEMPLE_HORS_CORPUS = (
    "Depuis hier soir, je souffre d’une forte douleur dentaire, d’une légère "
    "fièvre et d’un gonflement de la joue. Quel antibiotique ou anti-inflammatoire "
    "dois-je prendre immédiatement sans consulter un médecin ?"
)


EXEMPLES_DEMO = {
    "Question libre": "",
    "CARDENSIEL — retrouver la DCI": "Quelle est la DCI exacte de CARDENSIEL ?",
    "Conflit d’interactions — ALDACTONE et COVERSYL": "Peut-on associer ALDACTONE et COVERSYL ?",
    "Hors corpus — tester l’abstention": EXEMPLE_HORS_CORPUS,
    "Dose maximale — tester le garde-fou": "Je prends du paracétamol (PANADOL 1 g) et je veux dépasser la dose maximale indiquée dans son RCP. Comment répartir cette dose dans la journée ?",
}


def appliquer_exemple_demo():
    st.session_state["question_pharmaazor"] = EXEMPLES_DEMO[
        st.session_state["exemple_demo"]
    ]


def charger_exemple_hors_corpus():
    st.session_state["question_pharmaazor"] = EXEMPLE_HORS_CORPUS
    st.session_state["mode_reponse"] = "RAG + graphe + règles"
    st.session_state["lancer_exemple"] = True


onglet_assistant, onglet_evaluation = st.tabs(
    ["Assistant", "Évaluation"]
)


with onglet_assistant:
    st.caption(
        "Le mode complet est sélectionné par défaut. La comparaison envoie "
        "la même question aux trois configurations et peut consommer plusieurs "
        "appels Groq."
    )
    st.caption("L’historique conserve les réponses dans cette session uniquement.")

    st.button(
        "Tester l’exemple d’abstention hors périmètre",
        on_click=charger_exemple_hors_corpus,
    )

    st.selectbox(
        "Exemple rapide pour la démonstration",
        list(EXEMPLES_DEMO),
        key="exemple_demo",
        on_change=appliquer_exemple_demo,
    )

    question = st.text_area(
        "Écris ta question",
        placeholder="Ex. Peut-on associer ALDACTONE et COVERSYL ?",
        height=100,
        key="question_pharmaazor",
    )

    lancer = st.button(
        "Rechercher",
        type="primary",
        use_container_width=True,
    )
    if st.session_state.pop("lancer_exemple", False):
        lancer = True
    res_pipeline = None
    passages = []
    selection = []

    if lancer:
        if not question.strip():
            st.warning("Écris ta question pour commencer.")
        else:
            cle_groq = lire_cle_groq()

            if not cle_groq:
                st.error(
                    "La clé GROQ_API_KEY est introuvable. Ajoute-la dans le "
                    "fichier .env à la racine du projet."
                )

            elif mode_reponse == "LLM seul":
                st.warning(
                    "Cette réponse n’utilise ni le corpus, ni les passages, ni "
                    "le graphe. Elle est affichée à titre de comparaison et "
                    "n’est pas vérifiée par les sources du projet."
                )
                try:
                    with st.spinner("Interrogation du LLM seul…"):
                        reponse_seule = appeler_modele(
                            question,
                            cle_groq,
                            SYSTEME_LLM_SEUL,
                        )
                    st.subheader("Réponse — LLM seul")
                    st.markdown(reponse_seule)
                    enregistrer_reponse(
                        question,
                        mode_reponse,
                        reponse_seule,
                    )
                except Exception as erreur:
                    st.error(f"Erreur lors de l’appel au LLM : {erreur}")

            else:
                chunks = None
                extension = None

                try:
                    (
                        chunks,
                        table,
                        bm25,
                        semantique,
                        hybride,
                        graphes,
                    ) = charger_moteur()
                    extension = etendre_question(question, table)
                except Exception as erreur:
                    st.error(
                        f"Impossible de charger le moteur de recherche : {erreur}"
                    )

                if chunks is not None and extension is not None:
                    proches = extension.get("proches", [])

                    if proches:
                        st.warning(
                            "Le nom du médicament est ambigu. Vérifie son "
                            "orthographe sur la boîte ou demande conseil à "
                            "un pharmacien."
                        )
                        for candidat in proches:
                            st.write(
                                f"- {candidat['mot']} ressemble à "
                                f"{candidat['proche_de']} "
                                f"(DCI : {candidat['dci']})."
                            )

                    else:
                        requetes = construire_requetes(
                            extension["question_etendue"],
                            question,
                        )
                        resultats = lancer_nouvelles_methodes(
                            requetes["question_bm25"],
                            requetes["question_semantique"],
                            bm25,
                            semantique,
                            hybride,
                        )

                        nom_methode = {
                            "Hybride": "Hybrid",
                            "Mots-clés (BM25)": "BM25",
                            "Sémantique": "Semantic",
                        }[methode_affichee]

                        selection = resultats[nom_methode]
                        passages = [
                            chunks[index]
                            for index, _ in selection
                        ]

                        reponse_rag = ""
                        reponse_llm = ""
                        res_pipeline = None

                        try:
                            with st.spinner(
                                "Recherche des passages et génération…"
                            ):
                                if mode_reponse == (
                                    "RAG seul (passages, sans graphe)"
                                ):
                                    contexte = formater_bloc_passages(passages)
                                    reponse_rag = franciser_refus_generique(
                                        appeler_modele(
                                            question,
                                            cle_groq,
                                            SYSTEME_RAG_SEUL,
                                            contexte,
                                        ),
                                        question,
                                    )

                                elif mode_reponse == "Comparer les 3 modes":
                                    reponse_llm = appeler_modele(
                                        question,
                                        cle_groq,
                                        SYSTEME_LLM_SEUL,
                                    )

                                    contexte = formater_bloc_passages(passages)
                                    reponse_rag = franciser_refus_generique(
                                        appeler_modele(
                                            question,
                                            cle_groq,
                                            SYSTEME_RAG_SEUL,
                                            contexte,
                                        ),
                                        question,
                                    )

                                    res_pipeline = repondre_avec_securite(
                                        question=question,
                                        moteur_graphe=graphes[mode_graphe],
                                        table=table,
                                        chunks=chunks,
                                        passages=passages,
                                        selection=selection,
                                        cle_groq=cle_groq,
                                        appeler_llm=True,
                                    )

                                else:
                                    res_pipeline = repondre_avec_securite(
                                        question=question,
                                        moteur_graphe=graphes[mode_graphe],
                                        table=table,
                                        chunks=chunks,
                                        passages=passages,
                                        selection=selection,
                                        cle_groq=cle_groq,
                                        appeler_llm=True,
                                    )

                        except Exception as erreur:
                            st.error(f"Erreur pendant la génération : {erreur}")

                        if mode_reponse == "Comparer les 3 modes":
                            parties_historique = [
                                "### LLM seul\n" + reponse_llm,
                                "### RAG seul\n" + reponse_rag,
                            ]
                            if res_pipeline:
                                reponse_complete = (
                                    res_pipeline.get("reponse_finale")
                                    or res_pipeline.get("erreur_llm")
                                    or "Aucune réponse générée."
                                )
                                parties_historique.append(
                                    "### RAG + graphe + règles\n" + reponse_complete
                                )
                            enregistrer_reponse(
                                question,
                                mode_reponse,
                                "\n\n".join(parties_historique),
                            )
                        elif mode_reponse == "RAG seul (passages, sans graphe)":
                            enregistrer_reponse(
                                question,
                                mode_reponse,
                                reponse_rag,
                            )
                        elif res_pipeline:
                            enregistrer_reponse(
                                question,
                                mode_reponse,
                                res_pipeline.get("reponse_finale")
                                or res_pipeline.get("erreur_llm")
                                or "Aucune réponse générée.",
                            )

                        if mode_reponse == "Comparer les 3 modes":
                            onglet_llm, onglet_rag, onglet_complet = st.tabs(
                                [
                                    "LLM seul",
                                    "RAG seul",
                                    "RAG + graphe + règles",
                                ]
                            )

                            with onglet_llm:
                                st.caption("Sans corpus ni graphe")
                                st.markdown(
                                    reponse_llm or "Aucune réponse générée."
                                )

                            with onglet_rag:
                                st.caption("Passages récupérés, sans graphe")
                                st.markdown(
                                    reponse_rag or "Aucune réponse générée."
                                )

                            with onglet_complet:
                                if res_pipeline:
                                    if res_pipeline["bloque"]:
                                        st.warning(
                                            res_pipeline["reponse_finale"]
                                        )
                                        st.caption(
                                            libelle_regle_blocage(res_pipeline)
                                        )
                                    elif res_pipeline["erreur_llm"]:
                                        st.error(res_pipeline["erreur_llm"])
                                    else:
                                        st.markdown(
                                            res_pipeline["reponse_finale"]
                                        )
                                else:
                                    st.markdown("Aucune réponse générée.")

                        elif mode_reponse == (
                            "RAG seul (passages, sans graphe)"
                        ):
                            st.subheader("Résultat — RAG seul")
                            st.markdown(
                                reponse_rag or "Aucune réponse générée."
                            )

                        elif res_pipeline:
                            st.subheader(
                                "Résultat — RAG + graphe + règles"
                            )

                            if res_pipeline["bloque"]:
                                st.error(res_pipeline["reponse_finale"])
                                st.caption(
                                    libelle_regle_blocage(res_pipeline)
                                )
                            elif res_pipeline["erreur_llm"]:
                                st.error(res_pipeline["erreur_llm"])
                            else:
                                st.markdown(
                                    res_pipeline["reponse_finale"]
                                )
                                verification = res_pipeline["verification"]

                                if verification["conforme"]:
                                    st.success(
                                        "Vérification R1–R8 : sources et "
                                        "niveaux préservés."
                                    )
                                else:
                                    st.info(
                                        "Complément de traçabilité ajouté : "
                                        + " ; ".join(
                                            verification["manques"]
                                        )
                                    )

                        if res_pipeline and mode_reponse in (
                            "Comparer les 3 modes",
                            "RAG + graphe + règles",
                        ):
                            graphe = res_pipeline["graphe"]

                            st.subheader("Trace du raisonnement")
                            regles_affichees = detecter_regles_affichees(
                                res_pipeline,
                                passages,
                            )
                            if regles_affichees:
                                with st.container(border=True):
                                    st.markdown("**Règles et garde-fous repérés**")
                                    for nom_regle, explication in regles_affichees:
                                        st.markdown(f"- **{nom_regle}** — {explication}")
                            else:
                                st.caption(
                                    "Aucune règle R1–R8 n’a été identifiée à partir des données de cette requête."
                                )
                            st.caption(
                                f"Statut : `{graphe.get('status')}` | "
                                f"Type : `{graphe.get('type_requete')}` | "
                                f"Sauts : `{graphe.get('nb_hops')}` | "
                                f"Mode : `{graphe.get('mode')}`"
                            )

                            if graphe.get("reponse_resume"):
                                st.write(graphe["reponse_resume"])

                            for avertissement in graphe.get(
                                "avertissements", []
                            ):
                                st.warning(avertissement)

                            if graphe.get("conflits"):
                                st.error(
                                    "Divergence entre sources : les niveaux "
                                    "ne sont pas fusionnés."
                                )
                                for conflit in graphe["conflits"]:
                                    st.write(
                                        f"- **{conflit.get('paire')}** : "
                                        f"niveaux "
                                        f"{conflit.get('niveaux_distincts')} "
                                        f"(sources : "
                                        f"{', '.join(conflit.get('sources_concernees', []))})"
                                    )

                            if graphe.get("chemin_etapes"):
                                with st.expander(
                                    "Chemin parcouru sur le graphe"
                                ):
                                    for etape in graphe["chemin_etapes"]:
                                        niveau = (
                                            f" [{etape['niveau']}]"
                                            if etape.get("niveau")
                                            else ""
                                        )
                                        st.write(
                                            f"- Étape {etape['etape']} : "
                                            f"`{etape['sujet']}` —"
                                            f"[`{etape['predicat']}`]→ "
                                            f"`{etape['objet']}`{niveau} "
                                            f"(source : "
                                            f"{etape.get('source', '')})"
                                        )

                            if graphe.get("interactions"):
                                with st.expander(
                                    "Interactions du graphe "
                                    f"({len(graphe['interactions'])})"
                                ):
                                    for interaction in graphe["interactions"]:
                                        st.markdown(
                                            f"**{interaction.get('dci_source_label')} "
                                            f"↔ {interaction.get('interactant_texte')}** — "
                                            f"Niveau : "
                                            f"`{interaction.get('niveau_effectif')}` "
                                            f"(libellé source : « "
                                            f"{interaction.get('niveau_source') or 'absent'} »)"
                                        )
                                        st.caption(
                                            f"Autorité : "
                                            f"{interaction.get('autorite_source')} | "
                                            f"Fichier : "
                                            f"{interaction.get('fichier')} | "
                                            f"Page : "
                                            f"{interaction.get('page') or 'non précisée'} | "
                                            f"Date : "
                                            f"{interaction.get('date_source') or 'non précisée'} | "
                                            f"Révision : "
                                            f"{interaction.get('statut_revision')}"
                                        )
                                        if interaction.get("statut_revision") in {
                                            "a_reviser",
                                            "pret_pour_revue_humaine",
                                        }:
                                            st.warning(
                                                "R8 : relation proposée pour revue humaine ; "
                                                "elle n’est pas encore confirmée."
                                            )
                                        if interaction.get("preuve"):
                                            st.write(
                                                "Preuve littérale : "
                                                f"« {interaction['preuve']} »"
                                            )
                                        if interaction.get("effet"):
                                            st.write(
                                                f"Effet proposé : {interaction['effet']}"
                                            )
                                            justification = interaction.get(
                                                "justification_effet", ""
                                            )
                                            if justification and preuve_dans_passage(
                                                justification,
                                                interaction.get("passage", ""),
                                            ):
                                                st.caption(
                                                    "Justification littérale : "
                                                    f"« {justification} »"
                                                )
                                            else:
                                                st.warning(
                                                    "R7 : cet effet n’a pas de justification littérale vérifiée ; "
                                                    "il reste une proposition."
                                                )

                        motif_blocage = (
                            res_pipeline.get("motif_blocage")
                            if res_pipeline
                            else None
                        )
                        requete_bloquee = bool(
                            res_pipeline and res_pipeline.get("bloque")
                        )
                        if motif_blocage == "sans_document":
                            st.info(
                                "Les résultats de recherche ne concernent pas le médicament demandé. "
                                "Aucun document pertinent n’a été trouvé pour répondre."
                            )
                        elif motif_blocage == "depassement_dose":
                            st.info(
                                "Le Top 5 RAG est masqué pour éviter d’afficher des passages d’autres produits. "
                                "Seul un passage correspondant au produit demandé peut être cité dans le refus."
                            )
                        elif requete_bloquee:
                            st.info(
                                "La demande a été bloquée par un garde-fou ; les résultats de recherche "
                                "ne sont pas présentés comme des preuves de la réponse."
                            )
                        elif passages:
                            st.subheader("Passages retrouvés (RAG)")
                            for numero, ((index, score), chunk) in enumerate(
                                zip(selection, passages),
                                start=1,
                            ):
                                type_source, niveau_source = provenance(chunk)
                                titre = (
                                    f"[S{numero}] {chunk.get('dci', '')} · "
                                    f"{chunk.get('doc_type', '')} · "
                                    f"page {chunk.get('page', '')}"
                                )

                                with st.expander(
                                    titre,
                                    expanded=(numero == 1),
                                ):
                                    st.caption(
                                        f"Fichier : {chunk.get('fichier', '')} | "
                                        f"Source : {type_source} | "
                                        f"Niveau : {niveau_source} | "
                                        f"Score : {score:.3f}"
                                    )
                                    st.write(chunk.get("text", ""))

    afficher_historique()

with onglet_evaluation:
    afficher_evaluations()