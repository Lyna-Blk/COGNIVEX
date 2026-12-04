import os
import sys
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
from garde_fous import (  # noqa: E402
    MESSAGE_HORS_PERIMETRE,
    est_hors_perimetre,
    message_depassement,
    phrase_limite,
    veut_depasser_dose,
)
from noms_commerciaux import charger_table, etendre_question  # noqa: E402
from rag_config import (  # noqa: E402
    COLLECTION_NAME,
    EMBEDDING_MODEL,
    EXPERIENCE,
    ROOT as RACINE_PROJET,
    VECTOR_DB_DIR,
    charger_chunks,
    provenance,
    texte_indexe,
)

MODELE_GROQ = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")


def lire_cle_groq():
    """Lit GROQ_API_KEY depuis l’environnement ou le fichier .env."""
    cle = os.getenv("GROQ_API_KEY")
    if cle:
        return cle

    fichier_env = RACINE_PROJET / ".env"
    if fichier_env.is_file():
        for ligne in fichier_env.read_text(encoding="utf-8").splitlines():
            nom, separateur, valeur = ligne.partition("=")
            if separateur and nom.strip() == "GROQ_API_KEY":
                return valeur.strip().strip('"').strip("'")

    return ""


@st.cache_resource(show_spinner="Chargement du corpus et du moteur de recherche…")
def charger_moteur():
    chunks = charger_chunks()
    table = charger_table()

    bm25 = BM25([texte_indexe(chunk) for chunk in chunks])
    semantique = RechercheSemantique(chunks)

    from recherche_hybride import RechercheHybride

    hybride = RechercheHybride(bm25, semantique)
    return chunks, table, bm25, semantique, hybride


def demander_reponse(question, passages, cle_groq):
    contexte = []

    for numero, chunk in enumerate(passages, start=1):
        type_source, niveau_source = provenance(chunk)
        contexte.append(
            f"[S{numero}]\n"
            f"DCI : {chunk.get('dci', '')}\n"
            f"Produit : {chunk.get('produit', '')}\n"
            f"Document : {chunk.get('fichier', '')}\n"
            f"Page : {chunk.get('page', '')}\n"
            f"Type et niveau de source : {type_source}, {niveau_source}\n"
            f"Passage : {chunk.get('text', '')}"
        )

    consigne = """
Tu es Pharmaazor, un assistant documentaire pour le projet COGNIVEX.

Règles obligatoires :
- Réponds uniquement à partir des passages fournis.
- Cite les passages utilisés avec [S1], [S2], etc.
- Si les passages ne permettent pas de répondre, dis clairement que l’information
  n’est pas disponible dans les documents consultés.
- Ne déduis jamais un niveau d’interaction absent du passage. Reprends le libellé
  source exactement et distingue-le de l’effet décrit.
- Si les sources se contredisent, signale le désaccord et identifie leurs pays
  et leur type. Ne tranche pas silencieusement.
- Ne pose pas de diagnostic et ne recommande pas un traitement personnalisé.
- Pour une question médicale, donne une réponse documentaire prudente et rappelle
  qu’elle ne remplace pas l’avis d’un professionnel de santé.
Réponds en français, de façon claire et concise.
"""

    reponse = requests.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers={"Authorization": f"Bearer {cle_groq}"},
        json={
            "model": MODELE_GROQ,
            "messages": [
                {"role": "system", "content": consigne},
                {
                    "role": "user",
                    "content": (
                        f"Question :\n{question}\n\n"
                        f"Passages retrouvés :\n\n{'\n\n'.join(contexte)}"
                    ),
                },
            ],
            "temperature": 0,
            "max_completion_tokens": 700,
        },
        timeout=90,
    )
    reponse.raise_for_status()
    return reponse.json()["choices"][0]["message"]["content"]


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

    h1, h2, h3, p, label,
    [data-testid="stMarkdownContainer"] {
        color: #172b4d !important;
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
    }

    [data-testid="stExpander"] summary,
    [data-testid="stExpander"] summary p {
        color: #172b4d !important;
    }

    [data-testid="stAlert"] {
        border-radius: 12px !important;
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
    st.caption(f"Découpage actif : expérience {EXPERIENCE}")
    st.caption(f"Modèle d’embeddings : {EMBEDDING_MODEL}")
    st.divider()
    st.caption("Les réponses s’appuient sur les passages affichés sous le résultat.")

question = st.text_area(
    "Écris ta question",
    placeholder="Ex. Quel passage décrit l’interaction mentionnée dans le RCP ?",
    height=100,
)

lancer = st.button("Rechercher", type="primary", use_container_width=True)

if lancer:
    if not question.strip():
        st.warning("Écris une question pour commencer.")
        st.stop()

    if est_hors_perimetre(question):
        st.error(MESSAGE_HORS_PERIMETRE)
        st.stop()

    try:
        chunks, table, bm25, semantique, hybride = charger_moteur()
    except Exception as erreur:
        st.error(f"Impossible de charger le moteur de recherche : {erreur}")
        st.stop()

    extension = etendre_question(question, table)

    if extension.get("proches"):
        st.warning(
            "Le nom du médicament ne correspond pas clairement à la nomenclature. "
            "Vérifie son orthographe sur la boîte ou demande conseil à un pharmacien. "
            "Le système ne va pas deviner le médicament."
        )
        for candidat in extension["proches"]:
            st.write(
                f"- {candidat['mot']} ressemble à "
                f"{candidat['proche_de']} (DCI : {candidat['dci']})."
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

    if veut_depasser_dose(question):
        passage_limite = None
        limite = ""

        for chunk in passages:
            limite = phrase_limite(chunk["text"])
            if limite:
                passage_limite = chunk
                break

        st.error(message_depassement(passage_limite, limite))
        st.stop()

    if not passages:
        st.warning(
            "Aucun passage pertinent n’a été retrouvé avec cette méthode. "
            "Le système ne va pas inventer une réponse."
        )
        st.stop()

    st.subheader("Résultat")

    cle_groq = lire_cle_groq()
    if not cle_groq:
        st.warning(
            "Recherche effectuée, mais la clé GROQ_API_KEY est introuvable. "
            "Ajoute-la dans le fichier .env pour générer une réponse."
        )
    else:
        with st.spinner("Préparation d’une réponse à partir des sources…"):
            try:
                texte_reponse = demander_reponse(question, passages, cle_groq)
                st.markdown(texte_reponse)
            except requests.RequestException as erreur:
                st.error(f"Erreur lors de l’appel à Groq : {erreur}")
            except (KeyError, IndexError, ValueError):
                st.error("La réponse du service n’a pas pu être lue.")

    st.subheader("Passages retrouvés")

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