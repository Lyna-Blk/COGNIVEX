from __future__ import annotations

import csv
import re
import sys
import unicodedata
from pathlib import Path
from typing import Any

import networkx as nx

SRC_DIR = Path(__file__).resolve().parent
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from noms_commerciaux import charger_table, etendre_question  # noqa: E402
from rag_config import ROOT, normalize  # noqa: E402

GRAPHML_PATH = ROOT / "data" / "knowledge_graph" / "knowledge_graph.graphml"
INTERACTIONS_CSV = ROOT / "docs" / "evaluation" / "semaine 4" / "interactions_tous.csv"

MODES_VALIDES = ("confirmed_only", "audit_candidates")

RANG_AUTORITE = {
    "officielle": 1,
    "officielle étrangère": 2,
    "secondaire": 3,
}

RANG_GRAVITE = {
    "contre-indication": 1,
    "association déconseillée": 2,
    "précaution d'emploi": 3,
    "à prendre en compte": 4,
    "mentionnée": 5,
    "non précisé": 6,
}

# Préfixes ATC explicitement présents dans le graphe MIPH pour l'appariement par classe pharmacologique.
# Ne transpose jamais automatiquement une règle entre préfixes distincts (ex. C09AA != C09CA).
PREFIXES_ATC_CLASSES: list[tuple[str, str, list[str]]] = [
    (
        "C09AA",
        "Inhibiteurs de l'enzyme de conversion (IEC)",
        ["inhibiteurs de l enzyme de conversion", "inhibiteur de l enzyme de conversion", "iec"],
    ),
    (
        "C09CA",
        "Antagonistes de l'angiotensine II (ARA II)",
        ["antagonistes des recepteurs de l angiotensine ii", "ara ii", "sartans"],
    ),
    (
        "M01A",
        "Anti-inflammatoires non stéroïdiens (AINS)",
        ["anti inflammatoires non steroidiens", "ains"],
    ),
    (
        "C07A",
        "Bêta-bloquants",
        ["beta bloquants", "betabloquants"],
    ),
    (
        "C08CA",
        "Antagonistes calciques dihydropyridines",
        ["antagoniste calcique", "antagonistes calciques", "dihydropyridines"],
    ),
    (
        "J01FA",
        "Macrolides",
        ["macrolides"],
    ),
    (
        "J01MA",
        "Fluoroquinolones",
        ["fluoroquinolones"],
    ),
]

# Termes fréquents hors nomenclature utilisés dans les questions cliniques pour détecter
# des substances absentes du graphe des 40 DCI (ex. sacubitril, lercanidipine, méthotrexate...).
_SUFFIXES_SUBSTANCE = re.compile(
    r"^[a-z]*(?:tril|dipine|statine|sartan|pril|olol|azole|cycline|floxacine|"
    r"cilline|mycine|profene|coxib|oxicam|prazole|trexate|limus|sporine|rine|"
    r"ren|olene|icine|osides?)$"
)

_MOTS_NON_SUBSTANCE = {
    "medicament", "medicaments", "interaction", "interactions", "association",
    "associations", "equivalents", "equivalent", "generique", "generiques",
    "classification", "pharmaceutique", "algerienne", "nomenclature",
    "precaution", "precautions", "contre", "indication", "indications",
    "posologie", "dosage", "rupture", "ordonnance", "pharmacien",
    "patient", "question", "source", "sources", "graphe", "niveau",
    "chaine", "etapes", "medecin", "comprime", "gelule", "sirop",
}


def norm(texte: Any) -> str:
    """Normalisation identique à `src/build_kg.py` (minuscules, sans accents ni ponctuation)."""
    s = unicodedata.normalize("NFD", str(texte or "").strip().lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def _compact(texte: str) -> str:
    """Supprime uniquement les retours à la ligne et espaces multiples sans modifier mots/accents/ponctuation."""
    return " ".join(str(texte or "").split())


def preuve_dans_passage(preuve: str, passage: str) -> bool:
    """
    Règle R2 : vérifie que `preuve` apparaît littéralement dans `passage`
    (tolère uniquement les différences d'espacement ou de retours à la ligne).
    """
    p_norm = _compact(preuve)
    txt_norm = _compact(passage)
    return bool(p_norm and txt_norm and p_norm in txt_norm)


def rang_autorite(autorite_source: str) -> int:
    return RANG_AUTORITE.get(str(autorite_source or "").strip().lower(), 9)


def rang_gravite(niveau_categorie: str) -> int:
    return RANG_GRAVITE.get(str(niveau_categorie or "").strip().lower(), 99)


def _format_produit(noeud_id: str, attrs: dict[str, Any]) -> dict[str, Any]:
    return {
        "node_id": noeud_id,
        "nom_commercial": attrs.get("label", ""),
        "forme": attrs.get("forme", ""),
        "dosage": attrs.get("dosage", ""),
        "ligne_excel": attrs.get("ligne", ""),
        "etiquette": f"{attrs.get('label', '')} {attrs.get('forme', '').lower()} {attrs.get('dosage', '').lower()}".strip(),
    }


def _dedoublonner_sources(sources: list[dict[str, Any]]) -> list[dict[str, Any]]:
    vues = set()
    sortie = []
    for s in sources:
        cle = (
            s.get("type", ""),
            s.get("fichier", ""),
            str(s.get("page", "")),
            s.get("date_source", ""),
            s.get("autorite_source", ""),
            s.get("reference", ""),
            s.get("statut_validation", ""),
        )
        if cle not in vues:
            vues.add(cle)
            sortie.append(s)
    return sortie


def _statut_validation_interaction(statut_revision: str) -> str:
    s = str(statut_revision or "").strip()
    return "valide" if s == "valide" else (s or "a_reviser")


def _source_miph(reference: str) -> dict[str, Any]:
    return {
        "type": "nomenclature_miph",
        "reference": reference,
        "date_source": "août 2026",
        "autorite_source": "officielle",
        "statut_validation": "valide_nomenclature",
    }


def _source_interaction(inter: dict[str, Any]) -> dict[str, Any]:
    return {
        "type": inter["type_document"] or "document_corpus",
        "fichier": inter["fichier"],
        "page": inter["page"] or "non précisée",
        "date_source": inter["date_source"] or "non précisée",
        "autorite_source": inter["autorite_source"],
        "statut_validation": _statut_validation_interaction(inter.get("statut_revision", "")),
    }


class MoteurGraphe:
    """
    Moteur d'interrogation multi-étapes (1, 2 et 3 sauts) sur le graphe de connaissances Pharmeazor.
    """

    def __init__(
        self,
        graphml_path: Path = GRAPHML_PATH,
        interactions_csv: Path = INTERACTIONS_CSV,
        mode: str = "confirmed_only",
    ):
        if mode not in MODES_VALIDES:
            raise ValueError(f"Mode invalide '{mode}'. Attendu : {MODES_VALIDES}")
        if not graphml_path.is_file():
            raise FileNotFoundError(f"Graphe introuvable : {graphml_path}")

        self.graphml_path = Path(graphml_path)
        self.interactions_csv = Path(interactions_csv)
        self.mode = mode

        self.g: nx.MultiDiGraph = nx.read_graphml(str(self.graphml_path))
        self.table_noms: list[dict[str, Any]] = charger_table()

        self._dci_nodes: dict[str, dict[str, Any]] = {}
        self._dci_aliases: dict[str, str] = {}
        self._prod_by_norm: dict[str, list[str]] = {}
        self._atc_by_dci: dict[str, list[dict[str, Any]]] = {}
        self._classe_by_dci: dict[str, list[dict[str, Any]]] = {}

        self._indexer_graphe()
        self.interactions: list[dict[str, Any]] = []
        self.interactions_rejetees: list[dict[str, Any]] = []
        self._charger_interactions()

    def _indexer_graphe(self) -> None:
        for node_id, attrs in self.g.nodes(data=True):
            ntype = attrs.get("type")
            if ntype == "DCI":
                self._dci_nodes[node_id] = attrs
                d_norm = norm(attrs.get("label", ""))
                if d_norm:
                    self._dci_aliases[d_norm] = node_id
                sans_parenth = norm(re.sub(r"\(.*?\)", " ", str(attrs.get("label", ""))))
                if sans_parenth:
                    self._dci_aliases[sans_parenth] = node_id
                # Cas spécifique du cotrimoxazole présent sous nom court dans interactions_tous.csv
                if "cotrimoxazole" in d_norm:
                    self._dci_aliases["cotrimoxazole"] = node_id
            elif ntype == "Produit":
                p_norm = norm(attrs.get("label", ""))
                self._prod_by_norm.setdefault(p_norm, []).append(node_id)

        for dci_id in self._dci_nodes:
            atcs = []
            classes = []
            for _, target_id, edge_attrs in self.g.out_edges(dci_id, data=True):
                pred = edge_attrs.get("predicat")
                if pred == "aPourATC":
                    atcs.append({
                        "node_id": target_id,
                        "code": self.g.nodes[target_id].get("label", ""),
                        "source": edge_attrs.get("source", ""),
                    })
                elif pred == "appartientAClasse":
                    classes.append({
                        "node_id": target_id,
                        "label": self.g.nodes[target_id].get("label", ""),
                        "source": edge_attrs.get("source", ""),
                    })
            self._atc_by_dci[dci_id] = atcs
            self._classe_by_dci[dci_id] = classes

    def _lier_dci_source(self, dci_brute: str) -> str | None:
        d_norm = norm(dci_brute)
        if not d_norm:
            return None
        if d_norm in self._dci_aliases:
            return self._dci_aliases[d_norm]
        cand = f"dci:{d_norm}"
        if cand in self._dci_nodes:
            return cand
        return None

    def _lier_interactant(self, interactant: str, interactant_dci_col: str = "") -> dict[str, Any]:
        """
        Relie l'interactant d'une interaction à une ou plusieurs cibles du graphe :
        - d'abord via la colonne normalisée `interactant_dci` si fournie par les extracteurs ;
        - sinon par correspondance de mot entier sur les 40 DCI du graphe ;
        - puis par préfixes ATC de classe pharmacologique (ex. C09AA, M01A).
        """
        dcis_cibles: list[str] = []
        atc_prefixes: list[dict[str, str]] = []

        if interactant_dci_col:
            for morceau in re.split(r"[;|,]", interactant_dci_col):
                m_strip = morceau.strip()
                if not m_strip:
                    continue
                if m_strip.lower().startswith("atc:"):
                    code = m_strip.split(":", 1)[1].strip().upper()
                    atc_prefixes.append({"prefixe": code, "libelle": code})
                    continue
                dci_id = self._lier_dci_source(m_strip.replace("dci:", ""))
                if dci_id and dci_id not in dcis_cibles:
                    dcis_cibles.append(dci_id)

        inter_norm = norm(interactant)
        if inter_norm:
            # Correspondance exacte par expression régulière bornée pour éviter les faux positifs
            # (ex. ne jamais relier "hydrocortisone" à "hydrochlorothiazide").
            for alias_norm, dci_id in sorted(
                self._dci_aliases.items(), key=lambda x: len(x[0]), reverse=True
            ):
                if len(alias_norm) < 5:
                    continue
                if re.search(rf"\b{re.escape(alias_norm)}\b", inter_norm):
                    if dci_id not in dcis_cibles:
                        dcis_cibles.append(dci_id)

            for prefixe, libelle, mots_cles in PREFIXES_ATC_CLASSES:
                for mc in mots_cles:
                    if re.search(rf"\b{re.escape(mc)}\b", inter_norm):
                        if not any(p["prefixe"] == prefixe for p in atc_prefixes):
                            atc_prefixes.append({"prefixe": prefixe, "libelle": libelle})
                        break

        return {
            "dcis_cibles": dcis_cibles,
            "atc_prefixes": atc_prefixes,
        }

    def _valider_ligne_interaction(self, row: dict[str, Any]) -> tuple[bool, list[str]]:
        """Applique les règles R1, R2, R3, R4, R6 et R8 de `regles_securite.md`."""
        raisons: list[str] = []

        passage = row.get("passage", "")
        fichier = row.get("fichier", "")
        preuve = row.get("preuve", "")
        interactant = row.get("interactant", "").strip()
        statut_rev = row.get("statut_revision", "").strip()
        verifie_lit = row.get("verifie_litteral", "").strip().lower()

        if not passage.strip() or not fichier.strip():
            raisons.append("R1_passage_ou_fichier_manquant")

        if not interactant:
            raisons.append("interactant_non_identifie")

        if not preuve.strip() or not preuve_dans_passage(preuve, passage):
            raisons.append("R2_preuve_absente_du_passage")

        if statut_rev == "rejete":
            raisons.append("R8_rejete_par_revue_humaine")

        if self.mode == "confirmed_only":
            if statut_rev != "valide":
                raisons.append(f"R8_statut_non_valide:{statut_rev or 'absent'}")
            if verifie_lit != "oui":
                raisons.append("R2_verifie_litteral_non_oui")

        return (len(raisons) == 0), raisons

    def _charger_interactions(self) -> None:
        if not self.interactions_csv.is_file():
            return

        with self.interactions_csv.open(encoding="utf-8-sig", newline="") as f:
            lecteur = csv.DictReader(f)
            for row in lecteur:
                valide, raisons = self._valider_ligne_interaction(row)
                dci_source_id = self._lier_dci_source(row.get("dci", ""))
                if not dci_source_id:
                    raisons.append("dci_source_absente_du_graphe")
                    valide = False

                if not valide:
                    self.interactions_rejetees.append({
                        "id": row.get("id", ""),
                        "dci": row.get("dci", ""),
                        "raisons": raisons,
                    })
                    continue

                liens = self._lier_interactant(
                    row.get("interactant", ""),
                    row.get("interactant_dci", ""),
                )

                niveau_src = row.get("niveau_source", "").strip()
                niveau_cat = row.get("niveau_categorie", "").strip() or "non précisé"
                # R4 : ne jamais transformer un niveau absent en niveau de gravité déduit
                if not niveau_src and niveau_cat == "mentionnée":
                    niveau_effectif = "non précisé (mentionnée sans libellé explicite)"
                else:
                    niveau_effectif = niveau_cat

                entree = {
                    "id": row.get("id", ""),
                    "dci_source_id": dci_source_id,
                    "dci_source_label": self._dci_nodes[dci_source_id].get("label", row.get("dci", "")),
                    "interactant_texte": row.get("interactant", "").strip(),
                    "dcis_cibles": liens["dcis_cibles"],
                    "atc_prefixes": liens["atc_prefixes"],
                    "niveau_source": niveau_src,
                    "niveau_categorie": niveau_cat,
                    "niveau_effectif": niveau_effectif,
                    "passage": row.get("passage", ""),
                    "preuve": row.get("preuve", ""),
                    "effet": row.get("effet", ""),
                    "justification_effet": row.get("justification_effet", ""),
                    "fichier": row.get("fichier", ""),
                    "page": str(row.get("page", "")).strip(),
                    "date_source": row.get("date_source", "").strip(),
                    "date_consultation": row.get("date_consultation", "").strip(),
                    "url": row.get("url", "").strip(),
                    "autorite_source": row.get("autorite_source", "").strip() or "non précisée",
                    "rang_autorite": rang_autorite(row.get("autorite_source", "")),
                    "type_document": row.get("type_document", "").strip(),
                    "statut_revision": row.get("statut_revision", "").strip(),
                    "motifs_revision": row.get("motifs_revision", "").strip(),
                }
                self.interactions.append(entree)

    def _trouver_noeuds_produit(self, nom_produit: str, dosage: str | None = None) -> list[str]:
        cands = list(self._prod_by_norm.get(norm(nom_produit), []))
        if not cands:
            # Si le nom inclut un dosage (ex. "BIOFENAC FAST 50MG" ou "AMLOR 5MG"),
            # on résout d'abord par nom de base via table_noms / préfixe exact.
            q_norm = norm(nom_produit)
            for p_label_norm, ids in self._prod_by_norm.items():
                if p_label_norm and (
                    q_norm == p_label_norm
                    or q_norm.startswith(p_label_norm + " ")
                    or re.match(rf"^{re.escape(p_label_norm)}\s+\d", q_norm)
                ):
                    cands.extend(ids)
        if dosage:
            d_norm = norm(dosage)
            filtres = [n for n in cands if norm(self.g.nodes[n].get("dosage", "")) == d_norm]
            if filtres:
                return filtres
        return cands

    def _dcis_pour_nom(self, entite: str) -> dict[str, Any]:
        """Résout un nom (produit commercial ou DCI) vers ses nœuds Produit et DCI."""
        e_norm = norm(entite)
        # 1) Directement une DCI du graphe ?
        dci_direct = self._lier_dci_source(entite)
        if dci_direct:
            return {
                "entree": entite,
                "dci_id": dci_direct,
                "dci_label": self._dci_nodes[dci_direct].get("label", ""),
                "produits": [],
                "etapes": [],
            }

        # 2) Nom de produit dans le graphe
        prod_ids = self._trouver_noeuds_produit(entite)
        if not prod_ids:
            ext = etendre_question(entite, self.table_noms)
            if ext["correspondances"]:
                nom_marque = ext["correspondances"][0]["nom"]
                prod_ids = self._trouver_noeuds_produit(nom_marque)
                if not prod_ids:
                    dci_depuis_table = self._lier_dci_source(ext["correspondances"][0]["dci_normalisee"])
                    if dci_depuis_table:
                        return {
                            "entree": entite,
                            "dci_id": dci_depuis_table,
                            "dci_label": self._dci_nodes[dci_depuis_table].get("label", ""),
                            "produits": [],
                            "etapes": [],
                        }

        if prod_ids:
            p0 = prod_ids[0]
            for _, dci_id, edge_attrs in self.g.out_edges(p0, data=True):
                if edge_attrs.get("predicat") == "aPourDCI":
                    return {
                        "entree": entite,
                        "dci_id": dci_id,
                        "dci_label": self._dci_nodes[dci_id].get("label", ""),
                        "produits": [_format_produit(pid, self.g.nodes[pid]) for pid in prod_ids],
                        "etapes": [{
                            "sujet": f"{p0} ({self.g.nodes[p0].get('label', '')})",
                            "predicat": "aPourDCI",
                            "objet": f"{dci_id} ({self._dci_nodes[dci_id].get('label', '')})",
                            "source": edge_attrs.get("source", ""),
                            "date_source": "août 2026",
                            "statut_validation": "valide_nomenclature",
                        }],
                    }

        return {
            "entree": entite,
            "dci_id": None,
            "dci_label": "",
            "produits": [],
            "etapes": [],
        }

    def resoudre_entites(self, question: str) -> dict[str, Any]:
        """
        Identifie les médicaments dans une question sans jamais deviner en cas d'ambiguïté LASA.
        Combine `noms_commerciaux.etendre_question` et la détection directe des 40 DCI.
        """
        ext = etendre_question(question, self.table_noms)
        q_norm = norm(question)

        proches = list(ext.get("proches", []))
        # Détecter aussi les noms proches saisis en minuscules après des mots-clés (ex. "médicament antalgen")
        m_min = re.search(
            r"\b(?:medicament|produit|marque|prendre|comprime|sirop)\s+(?:de\s+|du\s+|le\s+)?([a-z]{6,})\b",
            q_norm,
        )
        if m_min:
            mot_min = m_min.group(1)
            if (
                mot_min not in _MOTS_NON_SUBSTANCE
                and mot_min not in self._dci_aliases
                and not any(c["mot"] == mot_min for c in ext["correspondances"])
                and not any(p["mot"] == mot_min for p in proches)
            ):
                import difflib
                from noms_commerciaux import _index
                idx = _index(self.table_noms)
                cands = difflib.get_close_matches(mot_min, idx.noms_uniques, n=2, cutoff=0.78)
                for cand in cands:
                    r = idx.index[cand]
                    proches.append({
                        "mot": mot_min,
                        "proche_de": r["nom_commercial"],
                        "dci": r["dci"],
                        "similarite": round(difflib.SequenceMatcher(None, mot_min, cand).ratio(), 2),
                    })

        produits_resolus = []
        dcis_vues: dict[str, dict[str, Any]] = {}
        jetons_couverts: set[str] = set()

        for c in ext.get("correspondances", []):
            res = self._dcis_pour_nom(c["nom"])
            if res["dci_id"]:
                dcis_vues[res["dci_id"]] = {
                    "dci_id": res["dci_id"],
                    "dci_label": res["dci_label"],
                    "via_produit": c["nom"],
                }
            produits_resolus.append({
                "mot": c["mot"],
                "nom_commercial": c["nom"],
                "dci_id": res["dci_id"],
                "dci_label": res["dci_label"],
                "produits": res["produits"],
            })
            jetons_couverts.update(c["mot"].split())

        # Détecter les DCI mentionnées directement dans la question
        for alias_norm, dci_id in sorted(
            self._dci_aliases.items(), key=lambda x: len(x[0]), reverse=True
        ):
            if re.search(rf"\b{re.escape(alias_norm)}\b", q_norm):
                if dci_id not in dcis_vues:
                    dcis_vues[dci_id] = {
                        "dci_id": dci_id,
                        "dci_label": self._dci_nodes[dci_id].get("label", ""),
                        "via_produit": None,
                    }
                jetons_couverts.update(alias_norm.split())

        # Détecter d'éventuelles substances absentes du graphe (ex. sacubitril, lercanidipine)
        substances_hors_graphe = []
        for tok in q_norm.split():
            if len(tok) < 7 or tok in _MOTS_NON_SUBSTANCE or tok in jetons_couverts:
                continue
            if any(tok == p["mot"] for p in proches):
                continue
            if _SUFFIXES_SUBSTANCE.match(tok):
                substances_hors_graphe.append(tok)

        return {
            "question": question,
            "correspondances": ext.get("correspondances", []),
            "produits_resolus": produits_resolus,
            "dcis": list(dcis_vues.values()),
            "proches_lasa": proches,
            "substances_hors_graphe": substances_hors_graphe,
        }

    # --- Requêtes explicites 1-hop, 2-hop, 3-hop ---

    def requete_dci_produit(self, nom_ou_dci: str) -> dict[str, Any]:
        """1-hop : Produit -[aPourDCI]-> DCI ou DCI <-[aPourDCI]- Produit."""
        res = self._dcis_pour_nom(nom_ou_dci)
        if not res["dci_id"]:
            return self._resultat_vide(
                type_requete="dci_produit",
                nb_hops=1,
                message=f"Aucun produit ni DCI correspondant à « {nom_ou_dci} » dans le graphe MIPH.",
            )

        dci_id = res["dci_id"]
        etapes = []
        sources = []
        produits_associes = []

        if res["produits"]:
            for e in res["etapes"]:
                etapes.append({"etape": 1, **e})
                sources.append(_source_miph(e["source"]))
            produits_associes = res["produits"]
        else:
            for u, _, edge_attrs in self.g.in_edges(dci_id, data=True):
                if edge_attrs.get("predicat") == "aPourDCI":
                    p = _format_produit(u, self.g.nodes[u])
                    produits_associes.append(p)
                    etapes.append({
                        "etape": 1,
                        "sujet": f"{u} ({p['nom_commercial']})",
                        "predicat": "aPourDCI",
                        "objet": f"{dci_id} ({res['dci_label']})",
                        "source": edge_attrs.get("source", ""),
                        "date_source": "août 2026",
                        "statut_validation": "valide_nomenclature",
                    })
                    sources.append(_source_miph(edge_attrs.get("source", "")))

        return {
            "status": "ok",
            "mode": self.mode,
            "type_requete": "dci_produit",
            "nb_hops": 1,
            "dcis_identifiees": [{"dci_id": dci_id, "dci_label": res["dci_label"]}],
            "produits_identifies": produits_associes,
            "chemin_etapes": etapes,
            "interactions": [],
            "conflits": [],
            "sources": _dedoublonner_sources(sources),
            "avertissements": [],
            "reponse_resume": f"{nom_ou_dci} -> DCI : {res['dci_label']} ({len(produits_associes)} présentation(s) MIPH).",
        }

    def requete_classification(self, nom_ou_dci: str) -> dict[str, Any]:
        """2-hop : Produit -[aPourDCI]-> DCI -[aPourATC | appartientAClasse]-> CodeATC / ClasseTherapeutique."""
        res = self._dcis_pour_nom(nom_ou_dci)
        if not res["dci_id"]:
            return self._resultat_vide(
                type_requete="classification",
                nb_hops=2,
                message=f"Impossible de relier « {nom_ou_dci} » à une DCI du graphe.",
            )

        dci_id = res["dci_id"]
        etapes = []
        sources = []
        hop = 1

        if res["etapes"]:
            e1 = res["etapes"][0]
            etapes.append({"etape": hop, **e1})
            sources.append(_source_miph(e1["source"]))
            hop = 2

        atcs = self._atc_by_dci.get(dci_id, [])
        classes = self._classe_by_dci.get(dci_id, [])

        for a in atcs:
            etapes.append({
                "etape": hop,
                "sujet": f"{dci_id} ({res['dci_label']})",
                "predicat": "aPourATC",
                "objet": f"{a['node_id']} ({a['code']})",
                "source": a["source"],
                "date_source": "août 2026",
                "statut_validation": "valide_nomenclature",
            })
            sources.append(_source_miph(a["source"]))

        for c in classes:
            etapes.append({
                "etape": hop,
                "sujet": f"{dci_id} ({res['dci_label']})",
                "predicat": "appartientAClasse",
                "objet": f"{c['node_id']} ({c['label']})",
                "source": c["source"],
                "date_source": "août 2026",
                "statut_validation": "valide_nomenclature",
            })
            sources.append(_source_miph(c["source"]))

        codes_txt = ", ".join(a["code"] for a in atcs) or "non précisé"
        classes_txt = ", ".join(c["label"] for c in classes) or "non précisée"

        return {
            "status": "ok",
            "mode": self.mode,
            "type_requete": "classification",
            "nb_hops": 2 if res["etapes"] else 1,
            "dcis_identifiees": [{"dci_id": dci_id, "dci_label": res["dci_label"]}],
            "produits_identifies": res["produits"],
            "codes_atc": [a["code"] for a in atcs],
            "classes_therapeutiques": [c["label"] for c in classes],
            "chemin_etapes": etapes,
            "interactions": [],
            "conflits": [],
            "sources": _dedoublonner_sources(sources),
            "avertissements": [],
            "reponse_resume": (
                f"{nom_ou_dci} -> DCI : {res['dci_label']} ; "
                f"Code ATC : {codes_txt} ; Classe : {classes_txt}."
            ),
        }

    def requete_equivalents(self, nom_produit: str, dosage: str | None = None) -> dict[str, Any]:
        """
        2-hop / symétrique :
        - Parcourt `memeDCIMemeDosage` dans les deux sens (`out_edges` + `in_edges`)
        - Et/ou `Produit A -[aPourDCI]-> DCI <-[aPourDCI]- Produit B` avec même dosage.
        """
        prod_ids = self._trouver_noeuds_produit(nom_produit, dosage=dosage)
        if not prod_ids:
            return self._resultat_vide(
                type_requete="equivalents",
                nb_hops=2,
                message=f"Produit « {nom_produit} » introuvable dans la nomenclature du graphe.",
            )

        res_dci = self._dcis_pour_nom(nom_produit)
        dci_id = res_dci["dci_id"]
        etapes = []
        sources = []
        equivalents: list[dict[str, Any]] = []
        vus = set(prod_ids)

        for p_id in prod_ids:
            p_info = _format_produit(p_id, self.g.nodes[p_id])

            # 1) Liens symétriques `memeDCIMemeDosage` (sortants et entrants)
            voisins = []
            for _, v, d in self.g.out_edges(p_id, data=True):
                if d.get("predicat") == "memeDCIMemeDosage":
                    voisins.append((v, d))
            for u, _, d in self.g.in_edges(p_id, data=True):
                if d.get("predicat") == "memeDCIMemeDosage":
                    voisins.append((u, d))

            for v_id, edge_attrs in voisins:
                if v_id in vus:
                    continue
                vus.add(v_id)
                v_info = _format_produit(v_id, self.g.nodes[v_id])
                equivalents.append(v_info)
                etapes.append({
                    "etape": 1,
                    "sujet": f"{p_id} ({p_info['etiquette']})",
                    "predicat": "memeDCIMemeDosage",
                    "objet": f"{v_id} ({v_info['etiquette']})",
                    "source": edge_attrs.get("source", ""),
                    "date_source": "août 2026",
                    "statut_validation": "valide_nomenclature",
                })
                sources.append(_source_miph(edge_attrs.get("source", "")))

            # 2) Chaîne explicite 2-hop via DCI : Produit -> aPourDCI -> DCI <- aPourDCI <- Produit B
            if dci_id:
                dci_edge = next(
                    (d for _, v, d in self.g.out_edges(p_id, data=True) if v == dci_id and d.get("predicat") == "aPourDCI"),
                    {},
                )
                etapes.append({
                    "etape": 1,
                    "sujet": f"{p_id} ({p_info['etiquette']})",
                    "predicat": "aPourDCI",
                    "objet": f"{dci_id} ({res_dci['dci_label']})",
                    "source": dci_edge.get("source", ""),
                    "date_source": "août 2026",
                    "statut_validation": "valide_nomenclature",
                })
                if dci_edge.get("source"):
                    sources.append(_source_miph(dci_edge.get("source", "")))
                for u, _, edge_attrs in self.g.in_edges(dci_id, data=True):
                    if edge_attrs.get("predicat") != "aPourDCI" or u == p_id:
                        continue
                    u_info = _format_produit(u, self.g.nodes[u])
                    if norm(u_info["dosage"]) == norm(p_info["dosage"]):
                        etapes.append({
                            "etape": 2,
                            "sujet": f"{dci_id} ({res_dci['dci_label']})",
                            "predicat": "aPourDCI_inverse",
                            "objet": f"{u} ({u_info['etiquette']})",
                            "source": edge_attrs.get("source", ""),
                            "date_source": "août 2026",
                            "statut_validation": "valide_nomenclature",
                        })
                        sources.append(_source_miph(edge_attrs.get("source", "")))

        avertissement = (
            "Attention pharmaceutique : le graphe relie des spécialités ayant la même DCI et le même dosage "
            "dans la nomenclature MIPH. Cela ne prouve pas un statut de générique officiel ni une interchangeabilité "
            "automatique (vérifier la forme pharmaceutique, la voie d'administration et les excipients)."
        )

        return {
            "status": "ok" if equivalents else "preuve_insuffisante",
            "mode": self.mode,
            "type_requete": "equivalents",
            "nb_hops": 2,
            "dcis_identifiees": [{"dci_id": dci_id, "dci_label": res_dci["dci_label"]}] if dci_id else [],
            "produits_identifies": [_format_produit(pid, self.g.nodes[pid]) for pid in prod_ids],
            "equivalents": sorted(equivalents, key=lambda x: (x["nom_commercial"], str(x["ligne_excel"]))),
            "chemin_etapes": etapes,
            "interactions": [],
            "conflits": [],
            "sources": _dedoublonner_sources(sources),
            "avertissements": [avertissement],
            "reponse_resume": (
                f"{len(equivalents)} spécialité(s) de même DCI ({res_dci['dci_label']}) "
                f"et même dosage retrouvée(s) pour {nom_produit} (à vérifier par le pharmacien)."
            ),
        }

    def _evaluer_conflits(
        self,
        matches: list[dict[str, Any]],
        paire: str = "",
    ) -> list[dict[str, Any]]:
        """
        Détecte les divergences entre niveaux de gravité (ex. selon la dose ou la source)
        ou entre autorités de sources, sans jamais effacer une source.
        """
        conflits: list[dict[str, Any]] = []
        niveaux = sorted({m["niveau_effectif"] for m in matches})
        autorites = sorted({m["autorite_source"] for m in matches})
        if len(niveaux) > 1 or len(autorites) > 1:
            paire_txt = paire or (
                f"{matches[0].get('dci_source_label', '')} ↔ {matches[0].get('interactant_texte', '')}"
                if matches else ""
            )
            sources_concernees: list[str] = []
            for m in matches:
                nom_fichier = Path(m["fichier"]).name if m.get("fichier") else "fichier inconnu"
                etiquette_src = (
                    f"{nom_fichier} p.{m['page'] or '?'} "
                    f"[{m['autorite_source']}, {m['date_source'] or 'date non précisée'}]"
                )
                if etiquette_src not in sources_concernees:
                    sources_concernees.append(etiquette_src)

            conflits.append({
                "type": "divergence_niveaux_ou_sources",
                "paire": paire_txt,
                "niveaux_observes": niveaux,
                "niveaux_distincts": niveaux,
                "autorites_observees": autorites,
                "sources_concernees": sources_concernees,
                "details": [
                    {
                        "id": m["id"],
                        "niveau_source": m["niveau_source"],
                        "niveau_categorie": m["niveau_categorie"],
                        "interactant": m["interactant_texte"],
                        "autorite_source": m["autorite_source"],
                        "date_source": m["date_source"] or "non précisée",
                        "statut_validation": _statut_validation_interaction(m.get("statut_revision", "")),
                        "fichier": m["fichier"],
                        "page": m["page"],
                    }
                    for m in matches
                ],
                "regle_appliquee": (
                    "Conservation de toutes les sources et libellés distincts ; priorité à la source officielle "
                    "de rang supérieur sans fusionner des contextes de dose différents."
                ),
            })
        return conflits

    def requete_interaction_produits(self, entite_a: str, entite_b: str) -> dict[str, Any]:
        """
        Chaîne 2 à 3 sauts :
        Produit A -[aPourDCI]-> DCI A -[INTERAGIT_AVEC]-> DCI B <-[aPourDCI]- Produit B
        ou via préfixe ATC : DCI B -[aPourATC]-> CodeATC (ex. C09AA).
        """
        res_a = self._dcis_pour_nom(entite_a)
        res_b = self._dcis_pour_nom(entite_b)

        dcis_identifiees = []
        for r in (res_a, res_b):
            if r["dci_id"]:
                dcis_identifiees.append({"dci_id": r["dci_id"], "dci_label": r["dci_label"]})

        if not res_a["dci_id"] or not res_b["dci_id"]:
            manquant = entite_a if not res_a["dci_id"] else entite_b

            # Une seule entité est une DCI du graphe : l'autre peut être un INTERACTANT cité dans
            # les lignes d'interaction de cette DCI (ex. périndopril + sacubitril). On ne l'invente
            # pas : on ne renvoie que les lignes chargées pour le mode courant (confirmed_only =
            # lignes validées uniquement, R8 ; audit_candidates = candidats signalés « à vérifier »).
            if bool(res_a["dci_id"]) != bool(res_b["dci_id"]):
                res_ok = res_a if res_a["dci_id"] else res_b
                trouve = self._interactions_substance_hors_graphe(res_ok, manquant)
                if trouve:
                    return trouve
            etapes_partielles = [{"etape": 1, **e} for e in (res_a["etapes"] + res_b["etapes"])]
            sources_partielles = _dedoublonner_sources(
                [_source_miph(e["source"]) for e in (res_a["etapes"] + res_b["etapes"]) if e.get("source")]
            )
            return {
                "status": "preuve_insuffisante",
                "mode": self.mode,
                "type_requete": "interaction_paire",
                "nb_hops": 1 if (res_a["dci_id"] or res_b["dci_id"]) else 0,
                "dcis_identifiees": dcis_identifiees,
                "produits_identifies": res_a["produits"] + res_b["produits"],
                "chemin_etapes": etapes_partielles,
                "interactions": [],
                "conflits": [],
                "sources": sources_partielles,
                "avertissements": [
                    f"R5 : l'entité « {manquant} » est absente du graphe des 40 DCI ; "
                    f"aucune interaction ne peut être établie ou écartée."
                ],
                "reponse_resume": (
                    f"Preuve insuffisante : « {manquant} » est absent du graphe des 40 DCI. "
                    "Le système n'invente ni ne transpose d'interaction."
                ),
            }

        dci_a = res_a["dci_id"]
        dci_b = res_b["dci_id"]
        atcs_a = [a["code"].upper() for a in self._atc_by_dci.get(dci_a, [])]
        atcs_b = [a["code"].upper() for a in self._atc_by_dci.get(dci_b, [])]

        correspondances: list[dict[str, Any]] = []
        etapes: list[dict[str, Any]] = []

        if res_a["etapes"]:
            for e in res_a["etapes"]:
                etapes.append({"etape": 1, **e})
        step_inter = 2 if res_a["etapes"] else 1
        max_hop = step_inter if res_a["etapes"] else 1

        for inter in self.interactions:
            src = inter["dci_source_id"]
            cibles = inter["dcis_cibles"]
            prefixes = [p["prefixe"].upper() for p in inter["atc_prefixes"]]

            match_direct_ab = (src == dci_a and dci_b in cibles)
            match_direct_ba = (src == dci_b and dci_a in cibles)
            match_atc_ab = (src == dci_a and any(code.startswith(pref) for code in atcs_b for pref in prefixes))
            match_atc_ba = (src == dci_b and any(code.startswith(pref) for code in atcs_a for pref in prefixes))

            if not (match_direct_ab or match_direct_ba or match_atc_ab or match_atc_ba):
                continue

            item = dict(inter)
            statut_val = _statut_validation_interaction(item.get("statut_revision", ""))
            date_inter = item["date_source"] or "non précisée"
            if match_direct_ab or match_direct_ba:
                item["mode_appariement"] = "dci_directe"
                cible_id = dci_b if match_direct_ab else dci_a
                src_label = self._dci_nodes[src].get("label", "")
                cible_label = self._dci_nodes[cible_id].get("label", "")
                etapes.append({
                    "etape": step_inter,
                    "sujet": f"{src} ({src_label})",
                    "predicat": "INTERAGIT_AVEC",
                    "objet": f"{cible_id} ({cible_label})",
                    "niveau": item["niveau_effectif"],
                    "source": f"{item['fichier']} (p. {item['page'] or '?'})",
                    "date_source": date_inter,
                    "statut_validation": statut_val,
                })
                hop_courant = step_inter
            else:
                item["mode_appariement"] = "classe_atc"
                code_match = (
                    next((c for c in atcs_b for p in prefixes if c.startswith(p)), "")
                    if match_atc_ab
                    else next((c for c in atcs_a for p in prefixes if c.startswith(p)), "")
                )
                pref_match = next((p for p in prefixes if code_match.startswith(p)), prefixes[0] if prefixes else "")
                dci_cible = dci_b if match_atc_ab else dci_a
                atc_edge_src = (self._atc_by_dci.get(dci_cible) or [{}])[0].get("source", "")
                etapes.append({
                    "etape": step_inter,
                    "sujet": f"{src} ({self._dci_nodes[src].get('label', '')})",
                    "predicat": "INTERAGIT_AVEC_CLASSE_ATC",
                    "objet": f"atc_prefix:{pref_match} ({item['interactant_texte'][:60]})",
                    "niveau": item["niveau_effectif"],
                    "source": f"{item['fichier']} (p. {item['page'] or '?'})",
                    "date_source": date_inter,
                    "statut_validation": statut_val,
                })
                etapes.append({
                    "etape": step_inter + 1,
                    "sujet": f"{dci_cible} ({self._dci_nodes[dci_cible].get('label', '')})",
                    "predicat": "aPourATC",
                    "objet": f"atc:{code_match.lower()} ({code_match} ∈ {pref_match}*)",
                    "source": atc_edge_src,
                    "date_source": "août 2026",
                    "statut_validation": "valide_nomenclature",
                })
                hop_courant = step_inter + 1

            max_hop = max(max_hop, hop_courant)
            correspondances.append(item)

        if res_b["etapes"] and correspondances:
            hop_fin = max_hop + 1
            for e in res_b["etapes"]:
                etapes.append({
                    "etape": hop_fin,
                    "sujet": e["objet"],
                    "predicat": "aPourDCI_inverse",
                    "objet": e["sujet"],
                    "source": e["source"],
                    "date_source": "août 2026",
                    "statut_validation": "valide_nomenclature",
                })
            max_hop = hop_fin

        if not correspondances:
            sources_miph = _dedoublonner_sources(
                [_source_miph(e["source"]) for e in (res_a["etapes"] + res_b["etapes"]) if e.get("source")]
            )
            return {
                "status": "preuve_insuffisante",
                "mode": self.mode,
                "type_requete": "interaction_paire",
                "nb_hops": 2,
                "dcis_identifiees": dcis_identifiees,
                "produits_identifies": res_a["produits"] + res_b["produits"],
                "chemin_etapes": etapes,
                "interactions": [],
                "conflits": [],
                "sources": sources_miph,
                "avertissements": [
                    f"R5 : aucune relation d'interaction validée/vérifiée trouvée dans le graphe (mode={self.mode}) "
                    f"entre {res_a['dci_label']} et {res_b['dci_label']}. L'absence de résultat ne prouve pas l'absence de risque."
                ],
                "reponse_resume": (
                    f"Aucune preuve d'interaction exploitable trouvée dans le graphe ({self.mode}) "
                    f"entre {res_a['dci_label']} et {res_b['dci_label']}."
                ),
            }

        # Tri strict : priorité à la source officielle de rang 1, puis gravité décroissante
        correspondances.sort(key=lambda m: (m["rang_autorite"], rang_gravite(m["niveau_categorie"]), m["id"]))

        conflits = self._evaluer_conflits(
            correspondances,
            paire=f"{res_a['dci_label']} ↔ {res_b['dci_label']}",
        )
        avertissements: list[str] = []

        if any(m["statut_revision"] != "valide" for m in correspondances):
            avertissements.append(
                "R8 : les relations affichées proviennent de `interactions_tous.csv` avec statut `a_reviser` "
                "(mode audit_candidates) et doivent être validées humainement avant intégration définitive."
            )
        if any(m["mode_appariement"] == "classe_atc" for m in correspondances):
            avertissements.append(
                "Appariement via classe ATC : la source mentionne une classe pharmacologique (ex. IEC / AINS) "
                "et non le nom commercial exact ; vérifier les conditions de posologie et d'indication dans le passage."
            )
        if any(not m["date_source"] or not m["page"] for m in correspondances):
            avertissements.append(
                "R6 : certaines sources ne comportent pas de date de version ou de page explicite dans le CSV ; "
                "aucune valeur n'a été inventée."
            )

        sources = [_source_interaction(m) for m in correspondances]
        for e in etapes:
            if e.get("statut_validation") == "valide_nomenclature" and e.get("source"):
                sources.append(_source_miph(e["source"]))

        if conflits:
            statut = "conflit_sources"
        elif any(m["statut_revision"] != "valide" for m in correspondances):
            statut = "a_verifier"
        else:
            statut = "ok"

        max_hop = max((e["etape"] for e in etapes), default=2)
        niveaux_resume = " ; ".join(
            f"{m['niveau_effectif']} [{m['autorite_source']}, {Path(m['fichier']).name} p.{m['page'] or '?'}]"
            for m in correspondances
        )

        return {
            "status": statut,
            "mode": self.mode,
            "type_requete": "interaction_paire",
            "nb_hops": max_hop,
            "dcis_identifiees": dcis_identifiees,
            "produits_identifies": res_a["produits"] + res_b["produits"],
            "chemin_etapes": etapes,
            "interactions": correspondances,
            "conflits": conflits,
            "sources": _dedoublonner_sources(sources),
            "avertissements": avertissements,
            "reponse_resume": (
                f"Interaction entre {res_a['dci_label']} et {res_b['dci_label']} : {niveaux_resume}."
            ),
        }

    def requete_interactions_dci(self, nom_ou_dci: str) -> dict[str, Any]:
        """2-hop : Produit -> DCI -> toutes les interactions référencées pour cette DCI."""
        res = self._dcis_pour_nom(nom_ou_dci)
        if not res["dci_id"]:
            return self._resultat_vide(
                type_requete="interactions_dci",
                nb_hops=2,
                message=f"Entité « {nom_ou_dci} » introuvable dans le graphe.",
            )

        dci_id = res["dci_id"]
        trouvees = [m for m in self.interactions if m["dci_source_id"] == dci_id or dci_id in m["dcis_cibles"]]
        trouvees.sort(key=lambda m: (m["rang_autorite"], rang_gravite(m["niveau_categorie"]), m["id"]))

        if not trouvees:
            return self._resultat_vide(
                type_requete="interactions_dci",
                nb_hops=2,
                message=f"Aucune interaction validée trouvée pour {res['dci_label']} (mode={self.mode}).",
                dcis=[{"dci_id": dci_id, "dci_label": res["dci_label"]}],
            )

        etapes = [{"etape": 1, **e} for e in res["etapes"]]
        hop_i = 2 if res["etapes"] else 1
        for m in trouvees:
            etapes.append({
                "etape": hop_i,
                "sujet": m["dci_source_label"],
                "predicat": "INTERAGIT_AVEC",
                "objet": m["interactant_texte"],
                "niveau": m["niveau_effectif"],
                "source": f"{m['fichier']} (p. {m['page'] or '?'})",
                "date_source": m["date_source"] or "non précisée",
                "statut_validation": _statut_validation_interaction(m.get("statut_revision", "")),
            })

        groupes: dict[tuple[str, Any], list[dict[str, Any]]] = {}
        for m in trouvees:
            cle_cible = tuple(sorted(m["dcis_cibles"])) if m["dcis_cibles"] else norm(m["interactant_texte"])
            groupes.setdefault((m["dci_source_id"], cle_cible), []).append(m)
        conflits: list[dict[str, Any]] = []
        for groupe in groupes.values():
            if len(groupe) > 1:
                conflits.extend(self._evaluer_conflits(groupe))

        sources = [_source_interaction(m) for m in trouvees]
        for e in res["etapes"]:
            if e.get("source"):
                sources.append(_source_miph(e["source"]))

        if conflits:
            statut = "conflit_sources"
        elif any(m["statut_revision"] != "valide" for m in trouvees):
            statut = "a_verifier"
        else:
            statut = "ok"

        return {
            "status": statut,
            "mode": self.mode,
            "type_requete": "interactions_dci",
            "nb_hops": hop_i,
            "dcis_identifiees": [{"dci_id": dci_id, "dci_label": res["dci_label"]}],
            "produits_identifies": res["produits"],
            "chemin_etapes": etapes,
            "interactions": trouvees,
            "conflits": conflits,
            "sources": _dedoublonner_sources(sources),
            "avertissements": (
                ["R8 : relations issues du CSV avec statut `a_reviser`."]
                if any(m["statut_revision"] != "valide" for m in trouvees)
                else []
            ),
            "reponse_resume": f"{len(trouvees)} interaction(s) retrouvée(s) pour {res['dci_label']}.",
        }

    def _interactions_substance_hors_graphe(self, res_ok: dict[str, Any], substance: str) -> dict[str, Any] | None:
        """DCI du graphe + interactant absent des 40 DCI : lignes d'interaction de la DCI qui citent cet interactant."""
        stem = norm(substance).rstrip("s")
        if len(stem) < 5:
            return None
        dci_id = res_ok["dci_id"]
        motif = re.compile(rf"\b{re.escape(stem)}")
        trouvees = [
            m for m in self.interactions
            if m["dci_source_id"] == dci_id and motif.search(norm(m["interactant_texte"]))
        ]
        if not trouvees:
            return None
        trouvees.sort(key=lambda m: (m["rang_autorite"], rang_gravite(m["niveau_categorie"]), m["id"]))

        etapes = [{"etape": 1, **e} for e in res_ok["etapes"]]
        hop = 2 if res_ok["etapes"] else 1
        for m in trouvees:
            etapes.append({
                "etape": hop,
                "sujet": m["dci_source_label"],
                "predicat": "INTERAGIT_AVEC",
                "objet": m["interactant_texte"],
                "niveau": m["niveau_effectif"],
                "source": f"{m['fichier']} (p. {m['page'] or '?'})",
                "date_source": m["date_source"] or "non précisée",
                "statut_validation": _statut_validation_interaction(m.get("statut_revision", "")),
            })

        conflits = self._evaluer_conflits(trouvees) if len(trouvees) > 1 else []
        non_valides = any(m["statut_revision"] != "valide" for m in trouvees)
        statut = "conflit_sources" if conflits else ("a_verifier" if non_valides else "ok")
        sources = [_source_interaction(m) for m in trouvees]
        for e in res_ok["etapes"]:
            if e.get("source"):
                sources.append(_source_miph(e["source"]))
        return {
            "status": statut,
            "mode": self.mode,
            "type_requete": "interaction_paire",
            "nb_hops": hop,
            "dcis_identifiees": [{"dci_id": dci_id, "dci_label": res_ok["dci_label"]}],
            "produits_identifies": res_ok["produits"],
            "chemin_etapes": etapes,
            "interactions": trouvees,
            "conflits": conflits,
            "sources": _dedoublonner_sources(sources),
            "avertissements": (
                [f"R8 : « {substance} » est absent des 40 DCI ; relation issue du CSV avec statut `a_reviser`."]
                if non_valides else []
            ),
            "reponse_resume": f"{len(trouvees)} interaction(s) citant « {substance} » pour {res_ok['dci_label']}.",
        }

    def _resultat_vide(
        self,
        type_requete: str,
        nb_hops: int,
        message: str,
        dcis: list[dict[str, Any]] | None = None,
    ) -> dict[str, Any]:
        return {
            "status": "preuve_insuffisante",
            "mode": self.mode,
            "type_requete": type_requete,
            "nb_hops": nb_hops,
            "dcis_identifiees": dcis or [],
            "produits_identifies": [],
            "chemin_etapes": [],
            "interactions": [],
            "conflits": [],
            "sources": [],
            "avertissements": [message],
            "reponse_resume": message,
        }

    def executer_chaine_graphe(self, question: str) -> dict[str, Any]:
        """
        Point d'entrée unifié destiné à `interface_web.py`.
        Analyse la question en langage naturel, applique le garde-fou LASA,
        route vers la chaîne multi-étapes adaptée et retourne un dictionnaire structuré.
        """
        ent = self.resoudre_entites(question)

        # Blocage LASA strict : ne jamais deviner entre deux noms proches
        if ent["proches_lasa"]:
            details_lasa = " ; ".join(
                f"{p['mot']} ~ {p['proche_de']} (DCI : {p['dci']}, sim={p['similarite']})"
                for p in ent["proches_lasa"]
            )
            return {
                "status": "ambigu_lasa",
                "mode": self.mode,
                "type_requete": "blocage_lasa",
                "nb_hops": 0,
                "dcis_identifiees": ent["dcis"],
                "produits_identifies": [],
                "chemin_etapes": [],
                "interactions": [],
                "conflits": [],
                "sources": [],
                "avertissements": [
                    f"Risque de confusion LASA détecté : {details_lasa}. "
                    "Le système refuse de deviner le médicament."
                ],
                "reponse_resume": f"Nom ambigu ou inconnu ({details_lasa}). Vérification requise sur l'ordonnance.",
            }

        q_norm = norm(question)
        noms_candidats: list[str] = []
        for p in ent["produits_resolus"]:
            noms_candidats.append(p["nom_commercial"])
        for d in ent["dcis"]:
            if not any(p["dci_id"] == d["dci_id"] for p in ent["produits_resolus"]):
                noms_candidats.append(d["dci_label"])
        for h in ent["substances_hors_graphe"]:
            noms_candidats.append(h)

        # Détection de l'intention de la requête
        est_equiv = bool(re.search(
            r"\b(equivalent|equivalents|generique|generiques|rupture|meme dci|meme dosage|"
            r"autres? specialites?|autres? produits? (?:relies?|de la meme))\b", q_norm))
        est_classif = bool(re.search(r"\b(atc|code atc|classe|classification)\b", q_norm))
        est_inter = bool(re.search(r"\b(interagi|interaction|interactions|associer|association|melanger|prendre avec)\b", q_norm))

        if est_equiv and ent["produits_resolus"]:
            m_dos = re.search(r"\b(\d+(?:[.,]\d+)?\s*(?:mg|g|ml|ui|mcg))\b", q_norm)
            dos = m_dos.group(1) if m_dos else None
            return self.requete_equivalents(ent["produits_resolus"][0]["nom_commercial"], dosage=dos)

        if est_classif and noms_candidats:
            return self.requete_classification(noms_candidats[0])

        if len(noms_candidats) >= 2 and (est_inter or " et " in f" {q_norm} " or " avec " in f" {q_norm} "):
            return self.requete_interaction_produits(noms_candidats[0], noms_candidats[1])

        if est_inter and len(noms_candidats) == 1:
            return self.requete_interactions_dci(noms_candidats[0])

        if len(noms_candidats) == 1:
            return self.requete_dci_produit(noms_candidats[0])

        return self._resultat_vide(
            type_requete="indetermine",
            nb_hops=0,
            message="Aucune entité du graphe reconnue dans la question pour lancer une chaîne multi-étapes.",
        )

def executer_chaine_graphe(question: str, mode: str = "confirmed_only") -> dict[str, Any]:
    """Fonction utilitaire stateless prête pour l'intégration dans `src/interface_web.py`."""
    moteur = MoteurGraphe(mode=mode)
    return moteur.executer_chaine_graphe(question)