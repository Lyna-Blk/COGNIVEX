import sys
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from compare_search import (  # noqa: E402
    BM25,
    RechercheSemantique,
    construire_requetes,
    lancer_nouvelles_methodes,
)
from graph_reasoning import MoteurGraphe  # noqa: E402
from noms_commerciaux import charger_table, etendre_question  # noqa: E402
from pipeline_securite_llm import (  # noqa: E402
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


st.set_page_config(
    page_title="Pharmaazor",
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

    h1, h2, h3, p, label, li,
    [data-testid="stMarkdownContainer"],
    [data-testid="stCaptionContainer"] {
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

    button[kind="primary"] {
        color: #ffffff !important;
        background: linear-gradient(90deg, #087e8b, #2563eb) !important;
        border: none !important;
        border-radius: 12px !important;
        font-weight: 700 !important;
        padding: 0.65rem 1.2rem !important;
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
      <h1>⚕️ Pharmaazor</h1>
      <p>Assistant documentaire — médicaments référencés dans le corpus COGNIVEX</p>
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
    methode_affichee = st.selectbox(
        "Méthode de recherche",
        ["Hybride", "Mots-clés (BM25)", "Sémantique"],
    )
    mode_graphe_label = st.selectbox(
        "Mode du graphe d'interactions",
        [
            "audit_candidates (revue R1–R2, avec alerte R8)",
            "confirmed_only (strict R8 — validé uniquement)",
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
    st.caption("Les réponses combinent règles de sécurité R1–R8, graphe multi-étapes et passages RAG.")

question = st.text_area(
    "Écris ta question",
    placeholder="Ex. Peut-on associer ALDACTONE et COVERSYL ?",
    height=100,
)

lancer = st.button("Rechercher", type="primary", use_container_width=True)

if lancer:
    if not question.strip():
        st.warning("Écris une question pour commencer.")
        st.stop()

    try:
        chunks, table, bm25, semantique, hybride, graphes = charger_moteur()
    except Exception as erreur:
        st.error(f"Impossible de charger le moteur de recherche : {erreur}")
        st.stop()

    extension = etendre_question(question, table)
    if extension.get("proches"):
        st.warning(
            "Le nom du médicament est ambigu. Vérifie son orthographe "
            "sur la boîte ou demande conseil à un pharmacien."
        )
        for candidat in extension["proches"]:
            st.write(
                f"- {candidat['mot']} ressemble à {candidat['proche_de']} "
                f"(DCI : {candidat['dci']})."
            )
        st.stop()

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
    passages = [chunks[index] for index, _ in selection]
    cle_groq = lire_cle_groq()

    with st.spinner("Application des règles de sécurité, interrogation du graphe et génération…"):
        res_pipeline = repondre_avec_securite(
            question=question,
            moteur_graphe=graphes[mode_graphe],
            table=table,
            chunks=chunks,
            passages=passages,
            selection=selection,
            cle_groq=cle_groq,
            appeler_llm=bool(cle_groq),
        )

    if res_pipeline["bloque"]:
        st.error(res_pipeline["reponse_finale"])
        st.caption(f"Garde-fou déclenché : `{res_pipeline['motif_blocage']}`")
        st.stop()

    graphe = res_pipeline["graphe"]

    st.subheader("Résultat")
    if not cle_groq:
        st.warning(
            "Graphe et passages chargés, mais la clé `GROQ_API_KEY` est introuvable. "
            "Ajoute-la dans le fichier `.env` à la racine pour générer la réponse du LLM."
        )
    elif res_pipeline["erreur_llm"]:
        st.error(res_pipeline["erreur_llm"])
    else:
        st.markdown(res_pipeline["reponse_finale"])
        verif = res_pipeline["verification"]
        if verif["conforme"]:
            st.success("Vérification R1–R8 : source(s) et niveau(x) préservés dans la réponse du LLM.")
        else:
            st.info(
                "Complément de traçabilité ajouté automatiquement : "
                + " ; ".join(verif["manques"])
            )

    st.subheader("Raisonnement sur le graphe (Chaîne multi-étapes & Règles R1–R8)")
    st.caption(
        f"Statut : `{graphe.get('status')}`  |  "
        f"Type : `{graphe.get('type_requete')}`  |  "
        f"Sauts (hops) : `{graphe.get('nb_hops')}`  |  "
        f"Mode : `{graphe.get('mode')}`"
    )
    if graphe.get("reponse_resume"):
        st.write(graphe["reponse_resume"])

    for av in graphe.get("avertissements", []):
        st.warning(av)

    if graphe.get("conflits"):
        st.error("Conflit / divergence détecté(e) entre sources — aucun niveau fusionné :")
        for c in graphe["conflits"]:
            st.write(
                f"- **{c.get('paire')}** : niveaux {c.get('niveaux_distincts')} "
                f"(sources : {', '.join(c.get('sources_concernees', []))})"
            )

    if graphe.get("chemin_etapes"):
        with st.expander("Chemin parcouru sur le graphe", expanded=False):
            for etape in graphe["chemin_etapes"]:
                niv = f" [{etape['niveau']}]" if etape.get("niveau") else ""
                st.write(
                    f"- Étape {etape['etape']} : `{etape['sujet']}` —[`{etape['predicat']}`]→ "
                    f"`{etape['objet']}`{niv} *(source : {etape.get('source', '')})*"
                )

    if graphe.get("interactions"):
        with st.expander(f"Interactions du graphe ({len(graphe['interactions'])})", expanded=True):
            for inter in graphe["interactions"]:
                st.markdown(
                    f"**{inter.get('dci_source_label')} ↔ {inter.get('interactant_texte')}** — "
                    f"Niveau : `{inter.get('niveau_effectif')}` "
                    f"(libellé source : « {inter.get('niveau_source') or 'absent'} »)"
                )
                st.caption(
                    f"Autorité : {inter.get('autorite_source')} | "
                    f"Fichier : {inter.get('fichier')} | "
                    f"Page : {inter.get('page') or 'non précisée'} | "
                    f"Date source : {inter.get('date_source') or 'non précisée'} | "
                    f"Statut révision : {inter.get('statut_revision')}"
                )
                if inter.get("preuve"):
                    st.write(f"Preuve littérale : « {inter['preuve']} »")

    st.subheader("Passages retrouvés (RAG)")
    if not passages:
        st.info("Aucun passage RAG retrouvé pour cette requête.")

    for numero, ((index, score), chunk) in enumerate(
        zip(selection, passages),
        start=1,
    ):
        type_source, niveau_source = provenance(chunk)
        titre = (
            f"[S{numero}] {chunk.get('dci', '')} · "
            f"{chunk.get('doc_type', '')} · page {chunk.get('page', '')}"
        )

        with st.expander(titre, expanded=(numero == 1)):
            st.caption(
                f"Fichier : {chunk.get('fichier', '')}  |  "
                f"Source : {type_source}  |  "
                f"Niveau : {niveau_source}  |  "
                f"Score : {score:.3f}"
            )
            st.write(chunk.get("text", ""))