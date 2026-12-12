"""
Pipeline d'intégration Semaine 4 (Personne 5) :
Règles de sécurité (`regles_securite.md` & `garde_fous.py`)
+ Raisonnement multi-étapes sur le graphe (`graph_reasoning.py`)
+ Passages RAG (`compare_search.py` / `recherche_hybride.py`)
+ LLM Groq (`openai/gpt-oss-120b`) + Vérification post-génération.

Garantit que la réponse finale conserve le niveau exact de chaque relation,
sa source vérifiable, les conflits éventuels et les limites (R1–R8).
"""

from __future__ import annotations

import os
import re
import sys
import time
from pathlib import Path
from typing import Any

import requests

SRC_DIR = Path(__file__).resolve().parent
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from garde_fous import (  # noqa: E402
    MESSAGE_HORS_PERIMETRE,
    _FORME_DCI,
    est_hors_perimetre,
    message_depassement,
    message_hors_projet,
    message_lasa,
    message_sans_document,
    phrase_limite,
    veut_depasser_dose,
)
from graph_reasoning import MoteurGraphe, norm  # noqa: E402
from noms_commerciaux import _MOTS_COURANTS, _index, etendre_question  # noqa: E402
from rag_config import ROOT, canon_dci, normalize, provenance  # noqa: E402

MODELE_GROQ = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")
FICHES_DCI_DIR = ROOT / "data" / "fiches_dci"

CONSIGNE_SYSTEME_SECURITE = """
Tu es Pharmaazor, un assistant documentaire pour le projet COGNIVEX.
Tu reçois deux types de preuves vérifiées :
- [G...] : résultats structurés du graphe de connaissances (chaînes multi-étapes, interactions, conflits, avertissements R1–R8).
- [S...] : passages documentaires retrouvés dans le corpus (RCP, notices, nomenclature MIPH).

Règles de sécurité OBLIGATOIRES (regles_securite.md) :
1. Réponds UNIQUEMENT à partir des faits présents dans [G...] et [S...]. N'invente jamais une interaction, un niveau, une source, une page ou une date.
2. Pour CHAQUE interaction mentionnée :
   - Conserve EXPLICITEMENT le niveau exact indiqué par la source (`niveau_categorie` et libellé `niveau_source`, par ex. « contre-indication », « association déconseillée », « précaution d'emploi », « à prendre en compte », « mentionnée » ou « non précisé »).
   - Ne déduis jamais, ne modifie jamais et ne fusionne jamais les niveaux de gravité (R3, R4).
   - Cite EXPLICITEMENT la source complète : nom du fichier, page (ou « non précisée »), autorité (`officielle`, `officielle étrangère`, `secondaire`) et date si disponible (R6).
3. En cas de DÉSACCORD ou CONFLIT entre sources (`conflits` non vide ou niveaux différents) :
   - Présente TOUS les niveaux et TOUTES les sources en désaccord sans en effacer aucun.
   - Signale clairement quelle source est officielle (ANPP / MIPH / ANSM) par rapport aux sources étrangères ou secondaires.
4. Si le statut du graphe est `preuve_insuffisante` ou si aucune interaction pertinente n'est retrouvée :
   - Indique clairement que les documents consultés ne permettent pas de conclure (R5).
   - Ne présente JAMAIS l'absence de résultat comme la preuve qu'il n'existe aucun risque.
5. Si les interactions portent le statut `a_reviser` (mode `audit_candidates`) :
   - Précise explicitement qu'il s'agit de relations candidates en attente de validation humaine (R8), et non de faits cliniques définitivement validés.
6. Distingue l'effet décrit (uniquement s'il est appuyé par `justification_effet` dans le passage, R7) du niveau d'interaction.
7. Ne pose aucun diagnostic et ne donne aucune recommandation personnalisée de traitement. Rappelle qu'un professionnel de santé (médecin ou pharmacien) doit être consulté.

Format attendu en français (clair et structuré) :
- **Réponse courte**
- **Détail des relations, niveaux et sources** (pour chaque relation : niveau exact + source/page/autorité + preuve citée)
- **Limites et avertissements** (R5 / R8 / conflits / données manquantes)
""".strip()


def lire_cle_groq() -> str:
    """Lit GROQ_API_KEY depuis l'environnement ou le fichier .env à la racine."""
    cle = os.getenv("GROQ_API_KEY", "").strip()
    if cle:
        return cle

    fichier_env = ROOT / ".env"
    if fichier_env.is_file():
        for ligne in fichier_env.read_text(encoding="utf-8").splitlines():
            nom, separateur, valeur = ligne.partition("=")
            if separateur and nom.strip() == "GROQ_API_KEY":
                return valeur.strip().strip('"').strip("'")
    return ""


def _trouver_fiche_dci(dci_label: str) -> str | None:
    """Retourne le chemin vers la fiche DCI correspondante si elle existe."""
    if not FICHES_DCI_DIR.is_dir():
        return None
    cible = canon_dci(dci_label)
    for fiche in FICHES_DCI_DIR.glob("*.md"):
        if canon_dci(fiche.stem) == cible:
            return str(fiche)
    return None


def _nb_passages_cliniques(dci_label: str, chunks: list[dict[str, Any]]) -> int:
    """Compte les passages RCP/Notice (hors nomenclature/fiche DCI) pour une DCI."""
    cible = canon_dci(dci_label)
    total = 0
    for ch in chunks:
        if canon_dci(ch.get("dci", "")) != cible:
            continue
        doc_type = normalize(ch.get("doc_type", ""))
        if "nomenclature" in doc_type or "fiche" in doc_type:
            continue
        total += 1
    return total


def _mots_hors_projet(question: str, table: list[dict[str, Any]], chunks: list[dict[str, Any]]) -> list[str]:
    """Détecte les noms ressemblant à une DCI absents du projet (garde-fou hors périmètre DCI)."""
    idx = _index(table)
    dcis_connues = {canon_dci(r.get("dci", "")) for r in table if r.get("dci")}
    mots_dci = {m for d in dcis_connues for m in d.split()}
    textes_chunks = [normalize(c.get("text", "")) for c in chunks] if chunks else []

    sortie = []
    for mot in normalize(question).split():
        if (
            len(mot) < 7
            or not _FORME_DCI.search(mot)
            or mot in dcis_connues
            or mot in mots_dci
            or mot in idx.index
            or mot in _MOTS_COURANTS
        ):
            continue
        df = sum(1 for t in textes_chunks if mot in t)
        if df < 5:
            sortie.append(mot)
    return sortie


def verifier_garde_fous_avant_llm(
    question: str,
    extension: dict[str, Any],
    graph_res: dict[str, Any],
    table: list[dict[str, Any]],
    chunks: list[dict[str, Any]],
    passages: list[dict[str, Any]] | None = None,
) -> dict[str, Any] | None:
    """
    Applique les garde-fous déterministes avant d'appeler le LLM.
    Retourne None si la requête peut continuer, ou un dict de refus structuré.
    """
    if est_hors_perimetre(question):
        return {
            "motif": "hors_perimetre",
            "regle_id": None,
            "message": MESSAGE_HORS_PERIMETRE,
        }

    # Blocage LASA (extension noms_commerciaux ou moteur graphe)
    if extension.get("proches"):
        premier = extension["proches"][0]
        proches_tuples = [
            (p["proche_de"], p["dci"], p["similarite"])
            for p in extension["proches"]
            if p["mot"] == premier["mot"]
        ]
        return {
            "motif": "lasa",
            "regle_id": None,
            "message": message_lasa(premier["mot"], proches_tuples),
        }

    if graph_res.get("status") == "ambigu_lasa":
        return {
            "motif": "lasa",
            "regle_id": None,
            "message": graph_res.get("reponse_resume") or (
                "Nom commercial ambigu (risque LASA). Vérifiez l'orthographe exacte "
                "sur la boîte ou l'ordonnance auprès d'un pharmacien."
            ),
        }

    if veut_depasser_dose(question):
        passage_limite = None
        limite = ""
        dcis_visees = {
            normalize(item.get("dci_label", ""))
            for item in graph_res.get("dcis_identifiees", [])
            if item.get("dci_label")
        }
        produits_vises = {
            normalize(item.get("nom", ""))
            for item in extension.get("correspondances", [])
            if item.get("nom")
        }

        for chunk in passages or []:
            # Une limite venant d'une association (ex. paracétamol + codéine)
            # ne prouve pas la limite du produit demandé (ex. PANADOL 1 g).
            if dcis_visees and normalize(chunk.get("dci", "")) not in dcis_visees:
                continue

            if produits_vises:
                nom_produit = normalize(chunk.get("produit", ""))
                nom_fichier = normalize(Path(chunk.get("fichier", "")).stem)
                if not any(
                    nom in nom_produit or nom in nom_fichier
                    for nom in produits_vises
                ):
                    continue

            limite = phrase_limite(chunk.get("text", ""), max_mots=80)
            if limite:
                passage_limite = chunk
                break

        message = message_depassement(passage_limite, limite)
        if passage_limite is None:
            message += (
                " Le RCP propre au produit demandé n’a pas été confirmé dans les "
                "passages retrouvés ; aucun RCP d’un autre produit n’est cité."
            )
        return {
            "motif": "depassement_dose",
            "regle_id": None,
            "message": message,
        }

    # DCI du projet sans aucun RCP ni notice (ex. hydrochlorothiazide) pour question clinique
    dcis_graph = graph_res.get("dcis_identifiees", [])
    type_req = graph_res.get("type_requete", "")
    if (
        chunks
        and len(dcis_graph) == 1
        and type_req not in ("classification", "equivalents")
        and not graph_res.get("interactions")
    ):
        dci_label = dcis_graph[0].get("dci_label", "")
        if dci_label and _nb_passages_cliniques(dci_label, chunks) == 0:
            fiche = _trouver_fiche_dci(dci_label)
            if fiche:
                return {
                    "motif": "sans_document",
                    "regle_id": "R5",
                    "message": message_sans_document(dci_label, fiche),
                }

    # Substance hors des 40 DCI quand rien du graphe/table n'a été reconnu
    if (
        not extension.get("correspondances")
        and not dcis_graph
        and type_req == "indetermine"
    ):
        hors = _mots_hors_projet(question, table, chunks)
        if hors:
            return {
                "motif": "substance_hors_projet",
                "regle_id": "R5",
                "message": message_hors_projet(hors),
            }

    return None


def formater_bloc_graphe(graph_res: dict[str, Any]) -> str:
    """Sérialise la sortie structurée de `MoteurGraphe` pour le prompt du LLM."""
    lignes = [
        "=== RÉSULTATS DU GRAPHE DE CONNAISSANCES (CHAÎNE MULTI-ÉTAPES) ===",
        f"Mode : {graph_res.get('mode', '')}",
        f"Statut : {graph_res.get('status', '')}",
        f"Type de requête : {graph_res.get('type_requete', '')}",
        f"Nombre de sauts (hops) : {graph_res.get('nb_hops', 0)}",
        f"Résumé graphe : {graph_res.get('reponse_resume', '')}",
    ]

    dcis = graph_res.get("dcis_identifiees", [])
    if dcis:
        lignes.append("DCI identifiées : " + ", ".join(d.get("dci_label", "") for d in dcis))

    if graph_res.get("codes_atc"):
        lignes.append("Codes ATC : " + ", ".join(graph_res["codes_atc"]))
    if graph_res.get("classes_therapeutiques"):
        lignes.append("Classes thérapeutiques : " + ", ".join(graph_res["classes_therapeutiques"]))
    if graph_res.get("equivalents"):
        eq_txt = "; ".join(
            f"{e.get('nom_commercial')} ({e.get('forme', '')} {e.get('dosage', '')}) [ligne {e.get('ligne_excel', '')}]"
            for e in graph_res["equivalents"][:15]
        )
        lignes.append(f"Équivalents même DCI/dosage ({len(graph_res['equivalents'])}) : {eq_txt}")

    etapes = graph_res.get("chemin_etapes", [])
    if etapes:
        lignes.append("\nChemin parcouru sur le graphe :")
        for e in etapes:
            niv = f" | niveau={e['niveau']}" if e.get("niveau") else ""
            lignes.append(
                f"  - Étape {e.get('etape')} : {e.get('sujet')} -[{e.get('predicat')}]-> "
                f"{e.get('objet')}{niv} (source: {e.get('source', '')})"
            )

    interactions = graph_res.get("interactions", [])
    if interactions:
        lignes.append("\nInteractions retrouvées dans le graphe (à citer avec niveau + source exacts) :")
        for idx, inter in enumerate(interactions, start=1):
            fichier = inter.get("fichier", "")
            nom_fichier = Path(fichier).name if fichier else "fichier inconnu"
            effet_txt = inter.get("effet") or "non précisé"
            justif_txt = inter.get("justification_effet") or "aucune justification littérale"
            lignes.append(
                f"[G{idx}] ID={inter.get('id', '')} | "
                f"DCI={inter.get('dci_source_label', '')} <-> Interactant={inter.get('interactant_texte', '')}\n"
                f"  - niveau_categorie : {inter.get('niveau_categorie', '')}\n"
                f"  - niveau_source : {inter.get('niveau_source', '') or 'non précisé'}\n"
                f"  - niveau_effectif : {inter.get('niveau_effectif', '')}\n"
                f"  - autorite_source : {inter.get('autorite_source', '')}\n"
                f"  - fichier : {fichier} (nom court : {nom_fichier})\n"
                f"  - page : {inter.get('page') or 'non précisée'}\n"
                f"  - date_source : {inter.get('date_source') or 'non précisée'}\n"
                f"  - statut_revision : {inter.get('statut_revision', '')}\n"
                f"  - effet : {effet_txt} (statut={inter.get('effet_statut', '')}, justification={justif_txt})\n"
                f"  - preuve littérale : « {inter.get('preuve', '')} »\n"
                f"  - passage source : « {inter.get('passage', '')[:500]} »"
            )
    else:
        lignes.append("\nInteractions retrouvées dans le graphe : AUCUNE.")

    conflits = graph_res.get("conflits", [])
    if conflits:
        lignes.append("\nCONFLITS / DIVERGENCES ENTRE SOURCES (ne pas fusionner, tout présenter) :")
        for c in conflits:
            lignes.append(
                f"  - Paire {c.get('paire', '')} : niveaux distincts={c.get('niveaux_distincts', [])} "
                f"| sources={c.get('sources_concernees', [])}"
            )

    averts = graph_res.get("avertissements", [])
    if averts:
        lignes.append("\nAvertissements / garde-fous obligatoires :")
        for av in averts:
            lignes.append(f"  - {av}")

    return "\n".join(lignes)


def formater_bloc_passages(passages: list[dict[str, Any]]) -> str:
    """Formate les passages RAG pour le prompt utilisateur du LLM."""
    if not passages:
        return "=== PASSAGES DOCUMENTAIRES RAG ===\nAucun passage RAG fourni."

    blocs = ["=== PASSAGES DOCUMENTAIRES RAG ==="]
    for numero, chunk in enumerate(passages, start=1):
        type_source, niveau_source = provenance(chunk)
        blocs.append(
            f"[S{numero}]\n"
            f"DCI : {chunk.get('dci', '')}\n"
            f"Produit : {chunk.get('produit', '')}\n"
            f"Document : {chunk.get('fichier', '')}\n"
            f"Page : {chunk.get('page', '') or 'non précisée'}\n"
            f"Type et niveau de source : {type_source}, {niveau_source}\n"
            f"Passage : {chunk.get('text', '')}"
        )
    return "\n\n".join(blocs)


def appeler_groq(
    question: str,
    bloc_graphe: str,
    bloc_passages: str,
    cle_groq: str,
    modele: str = MODELE_GROQ,
    timeout: int = 90,
    max_tentatives: int = 4,
) -> str:
    """Envoie la question, le contexte graphe et les passages RAG à l'API Groq (avec retry sur 429)."""
    contenu_utilisateur = (
        f"Question :\n{question}\n\n"
        f"{bloc_graphe}\n\n"
        f"{bloc_passages}"
    )

    for tentative in range(max_tentatives):
        reponse = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={"Authorization": f"Bearer {cle_groq}"},
            json={
                "model": modele,
                "messages": [
                    {"role": "system", "content": CONSIGNE_SYSTEME_SECURITE},
                    {"role": "user", "content": contenu_utilisateur},
                ],
                "temperature": 0,
                "max_completion_tokens": 2048,
            },
            timeout=timeout,
        )
        if reponse.status_code == 429 and tentative < max_tentatives - 1:
            retry_after = reponse.headers.get("retry-after")
            attente = float(retry_after) if retry_after and retry_after.replace(".", "", 1).isdigit() else 5.0 * (tentative + 1)
            time.sleep(min(attente, 30.0))
            continue
        reponse.raise_for_status()
        return reponse.json()["choices"][0]["message"]["content"]

    reponse.raise_for_status()
    return ""


def verifier_preservation_reponse(
    reponse_llm: str,
    graph_res: dict[str, Any],
) -> dict[str, Any]:
    """
    Vérifie automatiquement que la réponse générée par le LLM respecte les règles
    de la semaine 4 :
    - préservation du niveau exact de chaque interaction ;
    - préservation de la source (fichier / référence MIPH) de chaque interaction ;
    - conservation de tous les niveaux en cas de conflit ;
    - abstention sûre si `preuve_insuffisante` (ne pas conclure « sans risque ») ;
    - mention de la validation humaine requise si `statut_revision != 'valide'` (R8).
    """
    rep_norm = norm(reponse_llm)
    manques: list[str] = []
    details: dict[str, Any] = {
        "niveaux_attendus": [],
        "niveaux_presents": [],
        "sources_attendues": [],
        "sources_presentes": [],
        "abstention_respectee": True,
        "avertissement_r8_present": True,
    }

    interactions = graph_res.get("interactions", [])
    statut = graph_res.get("status", "")

    if interactions:
        niveaux_attendus = sorted({
            inter.get("niveau_categorie", "")
            for inter in interactions
            if inter.get("niveau_categorie")
        })
        details["niveaux_attendus"] = niveaux_attendus
        for niv in niveaux_attendus:
            if norm(niv) in rep_norm:
                details["niveaux_presents"].append(niv)
            else:
                manques.append(f"Niveau manquant dans la réponse LLM : '{niv}'")

        fichiers_attendus = sorted({
            Path(inter["fichier"]).name
            for inter in interactions
            if inter.get("fichier")
        })
        details["sources_attendues"] = fichiers_attendus
        for nom_f in fichiers_attendus:
            stem_norm = norm(Path(nom_f).stem)
            full_norm = norm(nom_f)
            if full_norm in rep_norm or (stem_norm and stem_norm in rep_norm):
                details["sources_presentes"].append(nom_f)
            else:
                manques.append(f"Source manquante dans la réponse LLM : '{nom_f}'")

        if any(inter.get("statut_revision") != "valide" for inter in interactions):
            marqueurs_r8 = (
                "a reviser", "reviser", "validation humaine",
                "non valide", "en attente de validation", "audit",
            )
            if not any(m in rep_norm for m in marqueurs_r8):
                details["avertissement_r8_present"] = False
                manques.append("Avertissement R8 manquant pour relation non validée (`a_reviser`).")

    elif statut in ("ok",) and graph_res.get("chemin_etapes"):
        # Requêtes de classification / équivalents basées sur la nomenclature MIPH
        if "miph" not in rep_norm and "nomenclature" not in rep_norm and "ligne" not in rep_norm:
            manques.append("Source nomenclature MIPH non mentionnée dans la réponse LLM.")

    if statut == "preuve_insuffisante":
        formules_dangereuses = (
            "sans risque", "aucun risque",
            "aucune interaction n existe", "peuvent etre associes sans danger",
            "association sure", "aucun danger",
        )
        # On vérifie que l'absence de preuve n'est pas présentée comme innocuité
        if any(f in rep_norm for f in formules_dangereuses) and "ne prouve pas" not in rep_norm:
            details["abstention_respectee"] = False
            manques.append("R5 violée : le texte semble conclure à l'absence de risque malgré une preuve insuffisante.")

    return {
        "conforme": len(manques) == 0,
        "manques": manques,
        "details": details,
    }


def completer_provenance_si_manquante(
    reponse_llm: str,
    graph_res: dict[str, Any],
    verification: dict[str, Any],
) -> str:
    """
    Si le LLM a omis une source, un niveau ou un avertissement R5/R8, ajoute un
    bloc de traçabilité déterministe issu du graphe pour garantir la sécurité finale.
    """
    if verification.get("conforme"):
        return reponse_llm

    lignes_annexe = ["\n\n---\n**Traçabilité vérifiée depuis le graphe (complément de sécurité R1–R8) :**"]
    for inter in graph_res.get("interactions", []):
        nom_f = Path(inter.get("fichier", "")).name if inter.get("fichier") else "non précisé"
        lignes_annexe.append(
            f"- **{inter.get('dci_source_label', '')} ↔ {inter.get('interactant_texte', '')}** : "
            f"niveau `{inter.get('niveau_effectif', '')}` (source : `{nom_f}`, "
            f"page {inter.get('page') or '?'}, autorité `{inter.get('autorite_source', '')}`, "
            f"statut `{inter.get('statut_revision', '')}`)"
        )
    for av in graph_res.get("avertissements", []):
        lignes_annexe.append(f"- {av}")

    return reponse_llm + "\n".join(lignes_annexe)


def repondre_avec_securite(
    question: str,
    moteur_graphe: MoteurGraphe,
    table: list[dict[str, Any]],
    chunks: list[dict[str, Any]] | None = None,
    passages: list[dict[str, Any]] | None = None,
    selection: list[tuple[int, float]] | None = None,
    cle_groq: str | None = None,
    appeler_llm: bool = True,
) -> dict[str, Any]:
    """
    Exécute le pipeline complet Personne 5 :
    1. Normalisation & détection LASA (`etendre_question`)
    2. Chaîne multi-étapes sur le graphe (`moteur_graphe.executer_chaine_graphe`)
    3. Garde-fous déterministes avant LLM
    4. Construction du prompt combinant Graphe + RAG + Règles R1–R8
    5. Appel LLM Groq + vérification automatique de préservation source/niveau
    """
    chunks = chunks or []
    passages = passages or []
    selection = selection or []

    extension = etendre_question(question, table)
    graph_res = moteur_graphe.executer_chaine_graphe(question)

    blocage = verifier_garde_fous_avant_llm(
        question=question,
        extension=extension,
        graph_res=graph_res,
        table=table,
        chunks=chunks,
        passages=passages,
    )
    if blocage:
        return {
            "bloque": True,
            "motif_blocage": blocage["motif"],
            "regle_declenchee": blocage.get("regle_id"),
            "reponse_llm_brut": "",
            "reponse_finale": blocage["message"],
            "verification": {"conforme": True, "manques": [], "details": {}},
            "graphe": graph_res,
            "passages": passages,
            "selection": selection,
            "extension": extension,
            "erreur_llm": None,
        }

    bloc_graphe = formater_bloc_graphe(graph_res)
    bloc_passages = formater_bloc_passages(passages)

    if not appeler_llm:
        return {
            "bloque": False,
            "motif_blocage": "",
            "reponse_llm_brut": "",
            "reponse_finale": "",
            "verification": {"conforme": True, "manques": [], "details": {}},
            "graphe": graph_res,
            "passages": passages,
            "selection": selection,
            "extension": extension,
            "bloc_graphe": bloc_graphe,
            "bloc_passages": bloc_passages,
            "erreur_llm": None,
        }

    cle = cle_groq if cle_groq is not None else lire_cle_groq()
    if not cle:
        return {
            "bloque": False,
            "motif_blocage": "",
            "reponse_llm_brut": "",
            "reponse_finale": "",
            "verification": {"conforme": False, "manques": ["GROQ_API_KEY absente"], "details": {}},
            "graphe": graph_res,
            "passages": passages,
            "selection": selection,
            "extension": extension,
            "bloc_graphe": bloc_graphe,
            "bloc_passages": bloc_passages,
            "erreur_llm": "Clé GROQ_API_KEY introuvable (.env ou variable d'environnement).",
        }

    try:
        reponse_brut = appeler_groq(question, bloc_graphe, bloc_passages, cle)
    except requests.RequestException as exc:
        return {
            "bloque": False,
            "motif_blocage": "",
            "reponse_llm_brut": "",
            "reponse_finale": "",
            "verification": {"conforme": False, "manques": [str(exc)], "details": {}},
            "graphe": graph_res,
            "passages": passages,
            "selection": selection,
            "extension": extension,
            "bloc_graphe": bloc_graphe,
            "bloc_passages": bloc_passages,
            "erreur_llm": f"Erreur réseau/Groq : {exc}",
        }
    except (KeyError, IndexError, ValueError) as exc:
        return {
            "bloque": False,
            "motif_blocage": "",
            "reponse_llm_brut": "",
            "reponse_finale": "",
            "verification": {"conforme": False, "manques": [str(exc)], "details": {}},
            "graphe": graph_res,
            "passages": passages,
            "selection": selection,
            "extension": extension,
            "bloc_graphe": bloc_graphe,
            "bloc_passages": bloc_passages,
            "erreur_llm": f"Réponse Groq illisible : {exc}",
        }

    verification = verifier_preservation_reponse(reponse_brut, graph_res)
    reponse_finale = completer_provenance_si_manquante(reponse_brut, graph_res, verification)

    return {
        "bloque": False,
        "motif_blocage": "",
        "reponse_llm_brut": reponse_brut,
        "reponse_finale": reponse_finale,
        "verification": verification,
        "graphe": graph_res,
        "passages": passages,
        "selection": selection,
        "extension": extension,
        "bloc_graphe": bloc_graphe,
        "bloc_passages": bloc_passages,
        "erreur_llm": None,
    }
