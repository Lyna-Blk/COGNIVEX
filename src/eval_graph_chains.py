from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

SRC_DIR = Path(__file__).resolve().parent
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from graph_reasoning import MoteurGraphe, preuve_dans_passage  # noqa: E402
from rag_config import ROOT  # noqa: E402

TESTS_PATH = ROOT / "docs" / "evaluation" / "semaine 4" / "graph_queries_tests.json"
REPORT_PATH = ROOT / "docs" / "evaluation" / "semaine 4" / "graph_chains_report.md"


def verifier_test(cas: dict[str, Any], resultat: dict[str, Any]) -> list[str]:
    """Vérifie toutes les assertions attendues pour un cas de test. Retourne la liste des erreurs."""
    erreurs: list[str] = []
    att = cas.get("resultat_attendu", {})

    if "status" in att and resultat.get("status") != att["status"]:
        erreurs.append(f"status attendu '{att['status']}', obtenu '{resultat.get('status')}'")

    if "type_requete" in att and resultat.get("type_requete") != att["type_requete"]:
        erreurs.append(f"type_requete attendu '{att['type_requete']}', obtenu '{resultat.get('type_requete')}'")

    nb_hops_att = cas.get("nb_hops", 0)
    if nb_hops_att > 0 and resultat.get("nb_hops", 0) < nb_hops_att:
        erreurs.append(f"nb_hops attendu >= {nb_hops_att}, obtenu {resultat.get('nb_hops')}")

    dcis_obtenues = {d["dci_id"] for d in resultat.get("dcis_identifiees", [])}
    for dci_att in att.get("dcis_attendues", []):
        if dci_att not in dcis_obtenues:
            erreurs.append(f"DCI manquante : '{dci_att}' (obtenues : {sorted(dcis_obtenues)})")

    if "codes_atc_attendus" in att:
        codes = set(resultat.get("codes_atc", []))
        for code in att["codes_atc_attendus"]:
            if code not in codes:
                erreurs.append(f"Code ATC manquant : '{code}' (obtenus : {sorted(codes)})")

    if "classes_attendues" in att:
        classes = set(resultat.get("classes_therapeutiques", []))
        for cl in att["classes_attendues"]:
            if cl not in classes:
                erreurs.append(f"Classe manquante : '{cl}' (obtenues : {sorted(classes)})")

    if "equivalents_noms_attendus" in att:
        noms_eq = {e["nom_commercial"] for e in resultat.get("equivalents", [])}
        for nom in att["equivalents_noms_attendus"]:
            if nom not in noms_eq:
                erreurs.append(f"Équivalent attendu absent : '{nom}'")

    if "nb_equivalents_min" in att:
        nb_eq = len(resultat.get("equivalents", []))
        if nb_eq < att["nb_equivalents_min"]:
            erreurs.append(f"nb_equivalents attendu >= {att['nb_equivalents_min']}, obtenu {nb_eq}")

    interactions = resultat.get("interactions", [])
    if "min_interactions" in att and len(interactions) < att["min_interactions"]:
        erreurs.append(f"min_interactions={att['min_interactions']}, obtenu {len(interactions)}")
    if "max_interactions" in att and len(interactions) > att["max_interactions"]:
        erreurs.append(f"max_interactions={att['max_interactions']}, obtenu {len(interactions)}")

    if "niveaux_attendus" in att:
        niveaux_obtenus = {i.get("niveau_categorie") for i in interactions}
        for niv in att["niveaux_attendus"]:
            if niv not in niveaux_obtenus:
                erreurs.append(f"Niveau attendu absent : '{niv}' (obtenus : {sorted(niveaux_obtenus)})")

    if "autorite_attendue" in att:
        autorites = {i.get("autorite_source") for i in interactions}
        if att["autorite_attendue"] not in autorites:
            erreurs.append(f"Autorité attendue '{att['autorite_attendue']}' absente ({sorted(autorites)})")

    if att.get("doit_avoir_conflit") and not resultat.get("conflits"):
        erreurs.append("Conflit / divergence attendu(e), mais `conflits` est vide")

    if att.get("doit_avoir_passage_et_preuve"):
        if not interactions:
            erreurs.append("Aucune interaction pour vérifier passage/preuve")
        for inter in interactions:
            if not inter.get("passage", "").strip():
                erreurs.append(f"Interaction {inter.get('id')} sans passage")
            if not inter.get("preuve", "").strip() or not preuve_dans_passage(inter["preuve"], inter["passage"]):
                erreurs.append(f"Interaction {inter.get('id')} : preuve non retrouvée littéralement dans passage (R2)")
            if not inter.get("fichier", "").strip():
                erreurs.append(f"Interaction {inter.get('id')} sans fichier source (R6)")

    if "doit_contenir_avertissement" in att:
        motif = att["doit_contenir_avertissement"].lower()
        averts = " ".join(resultat.get("avertissements", [])).lower()
        if motif not in averts:
            erreurs.append(f"Avertissement attendu contenant '{att['doit_contenir_avertissement']}' absent")

    if "min_sources" in att and len(resultat.get("sources", [])) < att["min_sources"]:
        erreurs.append(f"min_sources={att['min_sources']}, obtenu {len(resultat.get('sources', []))}")

    # Vérification transversale des prédicats attendus dans le chemin
    preds_obtenus = {e.get("predicat") for e in resultat.get("chemin_etapes", [])}
    for pred in cas.get("relations_attendues", []):
        if pred not in preds_obtenus:
            erreurs.append(f"Relation attendue absente du chemin : '{pred}' (obtenues : {sorted(preds_obtenus)})")

    return erreurs



def _decision_et_validation(res: dict[str, Any]) -> tuple[str, str]:
    """
    Détermine la décision et le statut de validation.

    Important:
    - R5 : preuve insuffisante ou information absente.
    - R8 : candidat existant mais non validé humainement.
    - Une interaction non validée ne devient jamais confirmée automatiquement.
    """

    status = str(res.get("status", "")).strip().lower()

    # Récupération des informations de validation disponibles
    sources = res.get("sources", [])

    if not isinstance(sources, list):
        sources = []

    statuts_validation = set()

    for source in sources:
        if not isinstance(source, dict):
            continue

        statut = (
            source.get("statut_validation")
            or source.get("statut_revision")
            or ""
        )

        statut = str(statut).strip().lower()

        if statut:
            statuts_validation.add(statut)

    if statuts_validation:
        validation_txt = ", ".join(sorted(statuts_validation))
    else:
        validation_txt = "statut_non_disponible"

    # 1. Interaction confirmée
    if status == "ok":
        return (
            "Autorisé (confirmé)",
            validation_txt
        )

    # 2. Conflit entre les sources
    if status == "conflit_sources":
        return (
            "Conflit conservé — revue requise (R3/R8)",
            validation_txt
        )

    # 3. Candidat nécessitant une validation humaine
    if status == "a_verifier":
        return (
            "Candidat — validation humaine requise (R8)",
            validation_txt
        )

    # 4. Ambiguïté entre médicaments LASA
    if status == "ambigu_lasa":
        return (
            "Blocage LASA — vérification obligatoire",
            "bloque_lasa"
        )

    # 5. Abstention : identifier le motif réel
    if status == "preuve_insuffisante":

        motif = str(
            res.get(
                "motif_abstention",
                res.get("raison_decision", "")
            )
        ).strip().lower()

        # Cas R8 : une relation existe mais elle n'est pas validée
        if any(mot in motif for mot in (
            "r8",
            "non_valid",
            "non valid",
            "validation humaine",
            "a_reviser",
            "à réviser",
            "statut_revision"
        )):
            return (
                "Abstention R8 — candidat non validé humainement",
                validation_txt
            )

        # Cas R5 : aucune preuve suffisante
        if any(mot in motif for mot in (
            "r5",
            "preuve insuffisante",
            "preuve absente",
            "dci absente",
            "interactant absent",
            "aucune preuve"
        )):
            return (
                "Abstention R5 — preuve insuffisante",
                validation_txt
            )

        # Ne pas inventer le motif si le moteur ne le fournit pas
        return (
            "Abstention prudente — motif à préciser dans le moteur",
            validation_txt
        )

    # 6. Statut inconnu
    return (
        f"Statut non classé : {status}",
        validation_txt
    )



def generer_rapport(
    m_confirmed: MoteurGraphe,
    m_audit: MoteurGraphe,
    resultats_tests: list[tuple[dict[str, Any], dict[str, Any], list[str]]],
) -> str:
    nb_ok = sum(1 for _, _, errs in resultats_tests if not errs)
    nb_total = len(resultats_tests)

    lignes = [
        "# Rapport d'évaluation — Chaînes multi-étapes sur le graphe (Semaine 4)\n",
        "Généré automatiquement par [`src/eval_graph_chains.py`](../../../src/eval_graph_chains.py) "
        "à partir de [`docs/evaluation/semaine 4/graph_queries_tests.json`](graph_queries_tests.json).\n",
        "## 1. État du graphe et des données d'interactions\n",
        f"- **Graphe MIPH** (`data/knowledge_graph/knowledge_graph.graphml`) : "
        f"**{m_confirmed.g.number_of_nodes()} nœuds** et **{m_confirmed.g.number_of_edges()} arêtes**.",
        f"- **Couche interactions en mode `confirmed_only` (R8 strict)** : "
        f"**{len(m_confirmed.interactions)}** arête(s) validée(s), "
        f"**{len(m_confirmed.interactions_rejetees)}** ligne(s) écartée(s) car `statut_revision != 'valide'` ou interactant/preuve manquant.",
        f"- **Couche interactions en mode `audit_candidates` (R1 + R2 littéral)** : "
        f"**{len(m_audit.interactions)}** arête(s) candidates avec `interactant` et `preuve` littérale vérifiée, "
        f"**{len(m_audit.interactions_rejetees)}** ligne(s) écartée(s) (interactant non identifié / preuve manquante).\n",
        "## 2. Synthèse des tests multi-étapes\n",
        f"**Résultat global : {nb_ok}/{nb_total} tests réussis.**\n",
        "| ID | Mode | Hops attendus / obtenus | Status obtenu | Décision & validation | Conflits | Interactions | Résultat |",
        "|---|---|---:|---|---|---:|---:|---|",
    ]

    for cas, res, errs in resultats_tests:
        statut_test = "PASS" if not errs else f"FAIL ({len(errs)})"
        decision, validation_txt = _decision_et_validation(res)
        lignes.append(
            f"| `{cas['id']}` | `{cas['mode']}` | {cas['nb_hops']} / {res.get('nb_hops', 0)} | "
            f"`{res.get('status')}` | {decision} (`{validation_txt}`) | {len(res.get('conflits', []))} | "
            f"{len(res.get('interactions', []))} | **{statut_test}** |"
        )

    lignes.append("\n## 3. Détail des chaînes exécutées et preuves\n")
    for cas, res, errs in resultats_tests:
        decision, validation_txt = _decision_et_validation(res)
        lignes.append(f"### {cas['id']} (`{cas['mode']}`)")
        lignes.append(f"- **Question :** {cas['question']}")
        lignes.append(f"- **Règle de sécurité testée :** {cas['regle_securite_testee']}")
        lignes.append(f"- **Statut obtenu :** `{res.get('status')}` (`type_requete={res.get('type_requete')}`, `nb_hops={res.get('nb_hops')}`)")
        lignes.append(f"- **Décision & statut de validation :** {decision} (`{validation_txt}`)")
        lignes.append(f"- **Résumé :** {res.get('reponse_resume')}")

        if res.get("chemin_etapes"):
            lignes.append("- **Chemin parcouru sur le graphe :**")
            for etape in res["chemin_etapes"][:12]:
                niv = f" [{etape['niveau']}]" if etape.get("niveau") else ""
                date_s = etape.get("date_source", "non précisée")
                stat_v = etape.get("statut_validation", "non précisé")
                lignes.append(
                    f"  - Étape {etape['etape']} : `{etape['sujet']}` —[`{etape['predicat']}`]→ "
                    f"`{etape['objet']}`{niv} *(source : {etape.get('source', '')} | date : {date_s} | validation : `{stat_v}`)*"
                )
            if len(res["chemin_etapes"]) > 12:
                lignes.append(f"  - *(... {len(res['chemin_etapes']) - 12} étapes supplémentaires)*")

        if res.get("conflits"):
            lignes.append("- **Conflits / divergences détectés :**")
            for conf in res["conflits"]:
                lignes.append(
                    f"  - **{conf.get('paire', '')}** : niveaux `{conf.get('niveaux_distincts', [])}` "
                    f"(sources : {', '.join(conf.get('sources_concernees', []))})"
                )

        if res.get("interactions"):
            lignes.append("- **Interactions et preuves littérales :**")
            for inter in res["interactions"]:
                extrait = " ".join(inter["preuve"].split())[:140]
                lignes.append(
                    f"  - `{inter['id']}` | **{inter['niveau_effectif']}** (libellé source : « {inter['niveau_source'] or 'absent'} ») | "
                    f"autorité : `{inter['autorite_source']}` | `{inter['fichier']}` p.{inter['page'] or '?'} "
                    f"(date source : {inter['date_source'] or 'non précisée'} | validation : `{inter['statut_revision']}`) | preuve : « {extrait} »"
                )

        if res.get("avertissements"):
            lignes.append("- **Avertissements / garde-fous :**")
            for av in res["avertissements"]:
                lignes.append(f"  - {av}")

        if errs:
            lignes.append("- **Erreurs détectées :**")
            for e in errs:
                lignes.append(f"  - {e}")
        lignes.append("")

    lignes.extend([
        "## 4. Points d'attention pour l'intégration équipe\n",
        points_extraction(),
        "2. **Personne 1 (Règles de sécurité) :** Les règles R1, R2, R3, R4, R5, R6 et R8 de `regles_securite.md` sont appliquées "
        "directement dans `MoteurGraphe`.",
        "3. **Personne 5 (LLM & Interface Web) :** Utiliser `from graph_reasoning import executer_chaine_graphe` "
        "pour injecter `chemin_etapes`, `interactions`, `conflits`, `sources` et `avertissements` dans le prompt et l'interface Streamlit.",
    ])

    return "\n".join(lignes)


def points_extraction() -> str:
    """
    Point d'attention n°1, CALCULÉ à partir des fichiers (plus de chiffres écrits à la main) :
    DCI du graphe sans ligne dans interactions_tous.csv, lignes sans interactant,
    lignes validées.
    """
    import csv
    import re
    import unicodedata
    import xml.etree.ElementTree as ET

    def cle(texte):
        texte = unicodedata.normalize("NFD", str(texte).lower())
        texte = "".join(c for c in texte if unicodedata.category(c) != "Mn")
        return re.sub(r"[^a-z]", "", texte)

    csv_path = ROOT / "docs" / "evaluation" / "semaine 4" / "interactions_tous.csv"
    graphe = ROOT / "data" / "knowledge_graph" / "knowledge_graph.graphml"

    if not csv_path.is_file() or not graphe.is_file():
        return "1. **Extraction :** fichiers `interactions_tous.csv` ou graphe introuvables."

    with csv_path.open(encoding="utf-8-sig", newline="") as f:
        lignes = list(csv.DictReader(f))

    dci_csv = {cle(l["dci"]) for l in lignes}
    ns = {"g": "http://graphml.graphdrawing.org/xmlns"}
    racine = ET.parse(graphe).getroot().find("g:graph", ns)
    dci_graphe = {
        n.get("id")[4:] for n in racine.findall("g:node", ns) if n.get("id", "").startswith("dci:")
    }
    def presente(nom):
        k = cle(nom)
        # « cotrimoxazole sulfamethoxazole trimethoprime » (graphe) = « cotrimoxazole » (tableau)
        return any(c == k or (len(c) >= 8 and (k.startswith(c) or c.startswith(k))) for c in dci_csv)

    absentes = sorted(d for d in dci_graphe if not presente(d))

    sans_interactant = sum(1 for l in lignes if not (l.get("interactant") or "").strip())
    valides = sum(1 for l in lignes if l.get("statut_revision") == "valide")

    texte_absentes = (
        f"{len(absentes)} DCI du graphe n'ont aucune ligne dans `interactions_tous.csv` ({', '.join(f'`{d}`' for d in absentes)}) "
        "faute de document ou de rubrique d'interactions dans le corpus"
        if absentes else "toutes les DCI du graphe ont au moins une ligne dans `interactions_tous.csv`"
    )

    return (
        f"1. **Extraction (personnes 2 et 3) :** {texte_absentes} ; "
        f"{sans_interactant} ligne(s) sur {len(lignes)} ont un `interactant` vide (à compléter à la main) ; "
        f"**{valides}** ligne(s) sont en `statut_revision = 'valide'`. Les lignes relues par un membre de l'équipe passent en "
        "`valide` avec `python src/appliquer_validations.py` ; le mode strict `confirmed_only` les utilise alors, "
        "sans modifier `src/graph_reasoning.py`."
    )


def main() -> int:
    data = json.loads(TESTS_PATH.read_text(encoding="utf-8"))
    tests = data.get("tests", [])

    m_confirmed = MoteurGraphe(mode="confirmed_only")
    m_audit = MoteurGraphe(mode="audit_candidates")

    resultats_tests: list[tuple[dict[str, Any], dict[str, Any], list[str]]] = []
    for cas in tests:
        mode = cas.get("mode", "confirmed_only")
        moteur = m_confirmed if mode == "confirmed_only" else m_audit
        res = moteur.executer_chaine_graphe(cas["question"])
        errs = verifier_test(cas, res)
        resultats_tests.append((cas, res, errs))

    rapport = generer_rapport(m_confirmed, m_audit, resultats_tests)
    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    REPORT_PATH.write_text(rapport, encoding="utf-8")

    nb_ok = sum(1 for _, _, errs in resultats_tests if not errs)
    print(f"\n===== ÉVALUATION CHAÎNES MULTI-ÉTAPES ({nb_ok}/{len(resultats_tests)} PASS) =====")
    for cas, res, errs in resultats_tests:
        etat = "PASS" if not errs else f"FAIL -> {errs}"
        print(f" - {cas['id']:42s} [{cas['mode']:16s}] hops={res.get('nb_hops')} status={res.get('status'):18s} | {etat}")
    print(f"\nRapport écrit : {REPORT_PATH}")

    return 0 if nb_ok == len(resultats_tests) else 1


if __name__ == "__main__":
    raise SystemExit(main())