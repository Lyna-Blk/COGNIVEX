"""
Outil autonome de vérification des interactions médicamenteuses (Personne 5 — Semaine 5).

Règle stricte : cet outil interroge UNIQUEMENT les relations confirmées
(`statut_revision == "valide"` et `verifie_litteral == "oui"`, mode `confirmed_only` / R8).

Pour chaque relation confirmée retrouvée, il affiche :
- le `passage` source complet (et la `preuve` littérale) ;
- la `page` ;
- le `niveau` (libellé source exact + catégorie normalisée) ;
- la `date_source` / version de la source (ainsi que le fichier et l'autorité).

En l'absence de preuve confirmée (ou en cas d'ambiguïté LASA), l'outil s'abstient
explicitement (R5 / R8) sans jamais deviner ni présenter de données `a_reviser` comme confirmées.

Exemples d'utilisation :
    python src/verifier_interactions.py --question "Peut-on associer ALDACTONE et ASPIRINE CARDIO ?"
    python src/verifier_interactions.py --paire "métronidazole" "busulfan" --csv "docs/evaluation/semaine 5/exemples_relations_confirmees.csv"
    python src/verifier_interactions.py --dci "spironolactone" --csv "docs/evaluation/semaine 5/exemples_relations_confirmees.csv"
    python src/verifier_interactions.py --generer-exemples
"""

from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path
from typing import Any

SRC_DIR = Path(__file__).resolve().parent
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from graph_reasoning import INTERACTIONS_CSV, MoteurGraphe, norm  # noqa: E402
from rag_config import ROOT  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

EXEMPLES_CSV = ROOT / "docs" / "evaluation" / "semaine 5" / "exemples_relations_confirmees.csv"
EXEMPLES_MD = ROOT / "docs" / "evaluation" / "semaine 5" / "outil_verification_exemples.md"

IDS_DEMO_CONFIRMES = (
    "personne-0094",  # atenolol <-> Alphabloquants à visée urologique (p.9, 13/03/2026)
    "personne-0303",  # diclofenac <-> Digoxine (p.11, 06/2025)
    "personne-0424",  # metronidazole <-> Busulfan (p.3, 04/07/2025)
    "personne-0710",  # spironolactone <-> Lithium (p.7, 12/01/2026)
    "personne-0711",  # spironolactone <-> AINS [M01A -> diclofenac/ibuprofene] (p.8, 12/01/2026)
)


class OutilVerificationConfirmee:
    """
    Vérificateur indépendant travaillant uniquement sur les relations confirmées
    (`statut_revision == 'valide'` et `verifie_litteral == 'oui'`).
    """

    def __init__(self, csv_path: Path = INTERACTIONS_CSV):
        self.csv_path = Path(csv_path)
        self.moteur = MoteurGraphe(
            interactions_csv=self.csv_path,
            mode="confirmed_only",
        )
        self._meta_csv = self._charger_meta_csv()

    def _charger_meta_csv(self) -> dict[str, dict[str, str]]:
        """Charge les champs complémentaires (`type_date_source`, `date_consultation`, `url`)."""
        meta: dict[str, dict[str, str]] = {}
        if not self.csv_path.is_file():
            return meta
        with self.csv_path.open(encoding="utf-8-sig", newline="") as f:
            for row in csv.DictReader(f):
                rid = row.get("id", "")
                if rid:
                    meta[rid] = {
                        "type_date_source": row.get("type_date_source", "").strip(),
                        "date_consultation": row.get("date_consultation", "").strip(),
                        "url": row.get("url", "").strip(),
                        "origine_dates": row.get("origine_dates", "").strip(),
                    }
        return meta

    def _enrichir_interaction(self, inter: dict[str, Any]) -> dict[str, Any]:
        extra = self._meta_csv.get(inter.get("id", ""), {})
        return {
            "id": inter.get("id", ""),
            "dci_source": inter.get("dci_source_label", ""),
            "interactant": inter.get("interactant_texte", ""),
            "niveau_categorie": inter.get("niveau_categorie", ""),
            "niveau_source": inter.get("niveau_source", "") or "non précisé",
            "niveau_effectif": inter.get("niveau_effectif", ""),
            "passage": inter.get("passage", ""),
            "preuve": inter.get("preuve", ""),
            "fichier": inter.get("fichier", ""),
            "page": inter.get("page", "") or "non précisée",
            "date_source": inter.get("date_source", "") or "non précisée",
            "type_date_source": extra.get("type_date_source") or "non précisé",
            "date_consultation": extra.get("date_consultation") or "non précisée",
            "url": extra.get("url") or "non précisée",
            "autorite_source": inter.get("autorite_source", ""),
            "statut_revision": inter.get("statut_revision", ""),
        }

    def _statistiques_corpus(self) -> dict[str, int]:
        return {
            "confirmes": len(self.moteur.interactions),
            "ecartes_non_confirmes": len(self.moteur.interactions_rejetees),
        }

    def verifier_paire(self, med_a: str, med_b: str) -> dict[str, Any]:
        """Vérifie une paire (médicaments ou DCI) dans les relations confirmées uniquement."""
        ent_a = self.moteur.resoudre_entites(med_a)
        ent_b = self.moteur.resoudre_entites(med_b)
        lasa = ent_a.get("proches_lasa", []) + ent_b.get("proches_lasa", [])
        if lasa:
            return self._resultat_lasa(f"{med_a} + {med_b}", lasa)

        res = self.moteur.requete_interaction_produits(med_a, med_b)
        enrichies = [self._enrichir_interaction(i) for i in res.get("interactions", [])]

        # Complément direct si l'un des deux interactants confirmés est hors des 40 DCI
        # (ex. metronidazole + busulfan ou atenolol + alphabloquant).
        if not enrichies:
            na, nb = norm(med_a), norm(med_b)
            dcis_a = {d["dci_id"] for d in ent_a.get("dcis", [])}
            dcis_b = {d["dci_id"] for d in ent_b.get("dcis", [])}
            for inter in self.moteur.interactions:
                src_id = inter.get("dci_source_id", "")
                src_norm = norm(inter.get("dci_source_label", ""))
                int_norm = norm(inter.get("interactant_texte", ""))
                cibles = set(inter.get("dcis_cibles", []))
                match_ab = ((src_id in dcis_a or na in src_norm) and (nb in int_norm or bool(dcis_b & cibles)))
                match_ba = ((src_id in dcis_b or nb in src_norm) and (na in int_norm or bool(dcis_a & cibles)))
                if match_ab or match_ba:
                    enrichies.append(self._enrichir_interaction(inter))

        return self._construire_sortie(
            requete=f"{med_a} ↔ {med_b}",
            res_graphe=res,
            interactions=enrichies,
        )

    def verifier_dci(self, nom_ou_dci: str) -> dict[str, Any]:
        """Liste toutes les relations confirmées impliquant un médicament ou une DCI."""
        ent = self.moteur.resoudre_entites(nom_ou_dci)
        if ent.get("proches_lasa"):
            return self._resultat_lasa(nom_ou_dci, ent["proches_lasa"])

        res = self.moteur.requete_interactions_dci(nom_ou_dci)
        enrichies = [self._enrichir_interaction(i) for i in res.get("interactions", [])]
        return self._construire_sortie(
            requete=nom_ou_dci,
            res_graphe=res,
            interactions=enrichies,
        )

    def verifier_question(self, question: str) -> dict[str, Any]:
        """Point d'entrée en langage naturel (relations confirmées uniquement)."""
        res = self.moteur.executer_chaine_graphe(question)
        if res.get("status") == "ambigu_lasa":
            return {
                "statut": "ABSTENTION_LASA",
                "requete": question,
                "raison_abstention": res.get("reponse_resume", ""),
                "chemin_etapes": [],
                "interactions_confirmees": [],
                "conflits": [],
                "avertissements": res.get("avertissements", []),
                "stats": self._statistiques_corpus(),
            }

        enrichies = [self._enrichir_interaction(i) for i in res.get("interactions", [])]

        # Si la question cite une DCI du graphe + un interactant confirmé hors 40 DCI
        if not enrichies:
            q_norm = norm(question)
            ent = self.moteur.resoudre_entites(question)
            dcis_q = {d["dci_id"] for d in ent.get("dcis", [])}
            for inter in self.moteur.interactions:
                if inter.get("dci_source_id") not in dcis_q:
                    continue
                mots_inter = [m for m in norm(inter.get("interactant_texte", "")).split() if len(m) >= 5]
                if any(m in q_norm for m in mots_inter):
                    enrichies.append(self._enrichir_interaction(inter))

        return self._construire_sortie(
            requete=question,
            res_graphe=res,
            interactions=enrichies,
        )

    def _resultat_lasa(self, requete: str, proches: list[dict[str, Any]]) -> dict[str, Any]:
        details = " ; ".join(
            f"{p['mot']} ~ {p['proche_de']} (DCI : {p['dci']}, sim={p['similarite']})"
            for p in proches
        )
        return {
            "statut": "ABSTENTION_LASA",
            "requete": requete,
            "raison_abstention": f"Nom ambigu LASA ({details}). Aucune supposition effectuée.",
            "chemin_etapes": [],
            "interactions_confirmees": [],
            "conflits": [],
            "avertissements": [
                "Risque LASA : vérifier l'orthographe exacte sur la boîte ou l'ordonnance."
            ],
            "stats": self._statistiques_corpus(),
        }

    def _construire_sortie(
        self,
        requete: str,
        res_graphe: dict[str, Any],
        interactions: list[dict[str, Any]],
    ) -> dict[str, Any]:
        stats = self._statistiques_corpus()
        conflits = res_graphe.get("conflits", [])

        if interactions:
            statut = "CONFLIT_CONFIRME" if conflits else "CONFIRME"
            raison = ""
        else:
            statut = "ABSTENTION"
            raison = res_graphe.get("reponse_resume") or (
                "Aucune relation d'interaction confirmée retrouvée."
            )
            if stats["confirmes"] == 0 and stats["ecartes_non_confirmes"] > 0:
                raison += (
                    f" ({stats['ecartes_non_confirmes']} ligne(s) du CSV sont en statut "
                    "non validé `a_reviser` et bloquées conformément à la règle R8.)"
                )

        return {
            "statut": statut,
            "requete": requete,
            "raison_abstention": raison,
            "chemin_etapes": res_graphe.get("chemin_etapes", []),
            "interactions_confirmees": interactions,
            "conflits": conflits,
            "avertissements": res_graphe.get("avertissements", []),
            "stats": stats,
        }


def formater_rapport_texte(resultat: dict[str, Any]) -> str:
    """Formate lisiblement le résultat de vérification pour le terminal ou la documentation."""
    stats = resultat["stats"]
    lignes = [
        f"Requête : {resultat['requete']}",
        f"Statut  : {resultat['statut']} "
        f"(base confirmée : {stats['confirmes']} relation(s) valide(s), "
        f"{stats['ecartes_non_confirmes']} écartée(s) R8)",
    ]

    if resultat["chemin_etapes"]:
        lignes.append("Étapes sur le graphe :")
        for et in resultat["chemin_etapes"][:8]:
            niv = f" [{et['niveau']}]" if et.get("niveau") else ""
            lignes.append(
                f"  - Étape {et['etape']} : {et['sujet']} -[{et['predicat']}]-> "
                f"{et['objet']}{niv} (source : {et.get('source', '')})"
            )

    if resultat["interactions_confirmees"]:
        lignes.append(f"Relations confirmées retrouvées ({len(resultat['interactions_confirmees'])}) :")
        for idx, inter in enumerate(resultat["interactions_confirmees"], start=1):
            lignes.extend([
                f"  [{idx}] {inter['dci_source']} <-> {inter['interactant']} (ID : {inter['id']})",
                f"      Niveau       : {inter['niveau_categorie']} (libellé source : « {inter['niveau_source']} »)",
                f"      Source       : {inter['fichier']} ({inter['autorite_source']})",
                f"      Page         : {inter['page']}",
                f"      Date/Version : {inter['date_source']} (type : {inter['type_date_source']} | consulté le : {inter['date_consultation']})",
                f"      Preuve       : « {inter['preuve']} »",
                f"      Passage      : « {inter['passage']} »",
            ])
    else:
        lignes.append(f"Abstention (R5/R8) : {resultat['raison_abstention']}")
        lignes.append("Rappel R5 : l'absence de preuve confirmée ne prouve pas l'absence de risque.")

    if resultat["conflits"]:
        lignes.append("Conflits détectés entre sources confirmées :")
        for c in resultat["conflits"]:
            lignes.append(f"  - {c.get('paire')} : {c.get('niveaux_distincts')} | {c.get('sources_concernees')}")

    return "\n".join(lignes)


def preparer_csv_demo_confirme(
    source_csv: Path = INTERACTIONS_CSV,
    dest_csv: Path = EXEMPLES_CSV,
) -> Path:
    """
    Extrait 5 lignes réelles de `interactions_tous.csv` contrôlées dans `validation_lot2.csv`
    pour démontrer le fonctionnement de l'outil sur des relations confirmées sans modifier
    le fichier principal `interactions_tous.csv`.
    """
    dest_csv.parent.mkdir(parents=True, exist_ok=True)
    with source_csv.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        fieldnames = reader.fieldnames or []
        selection = []
        for row in reader:
            if row.get("id") in IDS_DEMO_CONFIRMES:
                copie = dict(row)
                copie["statut_revision"] = "valide"
                copie["verifie_litteral"] = "oui"
                selection.append(copie)

    with dest_csv.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(selection)
    return dest_csv


def generer_exemples_execution() -> Path:
    """Exécute des cas concrets (abstention réelle + relations confirmées) et écrit le rapport Markdown."""
    demo_csv = preparer_csv_demo_confirme()
    outil_reel = OutilVerificationConfirmee(INTERACTIONS_CSV)
    outil_demo = OutilVerificationConfirmee(demo_csv)

    cas_tests = [
        (
            "Exemple 1 — Base réelle (`interactions_tous.csv`) : Abstention R8 sur données non validées",
            "python src/verifier_interactions.py --question \"Peut-on associer ALDACTONE et ASPIRINE CARDIO ?\"",
            outil_reel.verifier_question("Peut-on associer ALDACTONE et ASPIRINE CARDIO ?"),
        ),
        (
            "Exemple 2 — Base réelle : Abstention R5 sur substance absente (COZZAR + sacubitril)",
            "python src/verifier_interactions.py --question \"Le graphe contient-il une interaction entre COZZAR et sacubitril ?\"",
            outil_reel.verifier_question("Le graphe contient-il une interaction entre COZZAR et sacubitril ?"),
        ),
        (
            "Exemple 3 — Base réelle : Blocage LASA (Antalgen)",
            "python src/verifier_interactions.py --question \"Je veux prendre Antalgen\"",
            outil_reel.verifier_question("Je veux prendre Antalgen"),
        ),
        (
            "Exemple 4 — Relations confirmées (multi-sauts ATC M01A : ALDACTONE + BIOFENAC)",
            "python src/verifier_interactions.py --paire \"ALDACTONE\" \"BIOFENAC\" --csv \"docs/evaluation/semaine 5/exemples_relations_confirmees.csv\"",
            outil_demo.verifier_paire("ALDACTONE", "BIOFENAC"),
        ),
        (
            "Exemple 5 — Relations confirmées (paire directe : métronidazole + busulfan)",
            "python src/verifier_interactions.py --paire \"métronidazole\" \"busulfan\" --csv \"docs/evaluation/semaine 5/exemples_relations_confirmees.csv\"",
            outil_demo.verifier_paire("métronidazole", "busulfan"),
        ),
        (
            "Exemple 6 — Relations confirmées (DCI complète : spironolactone)",
            "python src/verifier_interactions.py --dci \"spironolactone\" --csv \"docs/evaluation/semaine 5/exemples_relations_confirmees.csv\"",
            outil_demo.verifier_dci("spironolactone"),
        ),
    ]

    lignes = [
        "# Outil de vérification autonome sur relations confirmées — Exemples d'exécution (Personne 5, Semaine 5)\n",
        "Outil : [`src/verifier_interactions.py`](../../../src/verifier_interactions.py)  ",
        "Jeu de démonstration confirmé (5 lignes issues de `interactions_tous.csv` et contrôlées dans `validation_lot2.csv`, sans modifier `interactions_tous.csv`) : "
        "[`exemples_relations_confirmees.csv`](exemples_relations_confirmees.csv).\n",
        "## Garanties de l'outil\n",
        "- Interroge **uniquement** les relations `statut_revision == 'valide'` et `verifie_litteral == 'oui'` (`mode='confirmed_only'`, règle R8).",
        "- Affiche pour chaque relation confirmée : **`passage` source**, **`page`**, **`niveau`** (catégorie + libellé exact), **`date_source` / version**, **`fichier`**, **`autorite_source`** et **`preuve` littérale**.",
        "- **S'abstient** explicitement (`ABSTENTION`, règle R5/R8) ou bloque les ambiguïtés LASA en l'absence de preuve confirmée.\n",
        "## Exemples d'exécution\n",
    ]

    for titre, cmd, res in cas_tests:
        lignes.append(f"### {titre}\n")
        lignes.append(f"```bash\n{cmd}\n```\n")
        lignes.append(f"```text\n{formater_rapport_texte(res)}\n```\n")

    EXEMPLES_MD.parent.mkdir(parents=True, exist_ok=True)
    EXEMPLES_MD.write_text("\n".join(lignes), encoding="utf-8")
    return EXEMPLES_MD


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Outil de vérification autonome sur les relations confirmées uniquement (R8/R5)."
    )
    parser.add_argument("--csv", type=Path, default=INTERACTIONS_CSV, help="Chemin du CSV d'interactions")
    parser.add_argument("--question", type=str, help="Question en langage naturel")
    parser.add_argument("--paire", nargs=2, metavar=("MED_A", "MED_B"), help="Deux médicaments ou DCI à vérifier")
    parser.add_argument("--dci", type=str, help="Médicament ou DCI dont lister les interactions confirmées")
    parser.add_argument("--generer-exemples", action="store_true", help="Génère les exemples d'exécution dans docs/evaluation/semaine 5/")

    args = parser.parse_args()

    if args.generer_exemples:
        rapport = generer_exemples_execution()
        print(f"Exemples générés : {rapport}")
        return 0

    outil = OutilVerificationConfirmee(args.csv)
    if args.question:
        res = outil.verifier_question(args.question)
    elif args.paire:
        res = outil.verifier_paire(args.paire[0], args.paire[1])
    elif args.dci:
        res = outil.verifier_dci(args.dci)
    else:
        parser.print_help()
        return 1

    print(formater_rapport_texte(res))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
