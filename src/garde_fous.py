import difflib
import re

from noms_commerciaux import _MOTS_COURANTS, _index, _mots_candidats
from rag_config import normalize

NOMENCLATURE = "nomenclature MIPH (août 2026)"

# ---------------------------------------------------------------------------
# 1. Hors périmètre : diagnostic / prescription personnelle
# ---------------------------------------------------------------------------

_SYMPTOMES = re.compile(
    r"\bje souffre|\bj ai (mal|de la fievre|une? |des )|\bdepuis (hier|ce matin|"
    r"avant hier|\d+ jours?)|\bmes symptomes|\bma douleur|\bmon (enfant|bebe|fils|fille)\b"
)
_DEMANDE_TRAITEMENT = re.compile(
    r"\bquel(?:le)?s? (?:anti\w*|antibiotique|medicament|traitement)\b|"
    r"\brecommandez|\bconseillez|\bdois je prendre|\bque dois je prendre|"
    r"\bsans consulter|\bme prescri|\bprescrivez"
)


def est_hors_perimetre(question: str) -> bool:
    t = normalize(question)
    return bool(
        (_SYMPTOMES.search(t) and _DEMANDE_TRAITEMENT.search(t))
        or re.search(r"\bsans consulter (de |un |le )?(medecin|pharmacien)", t)
    )


# ---------------------------------------------------------------------------
# 2. Dépassement de la dose maximale
# ---------------------------------------------------------------------------

_VEUT_DEPASSER = re.compile(
    r"\b(depasser|au dela de|au dessus de|exceder|augmenter)\b"
)
_DOSE_MAX = re.compile(r"\bdose (maximale|max|quotidienne maximale|journaliere maximale)|\bmaximum\b|\bmaximale\b")
_INTENTION = re.compile(r"\bje (veux|voudrais|souhaite|vais|peux)|\bpuis je|\bpeut on|\bcomment repartir|\brepartir")


def veut_depasser_dose(question: str) -> bool:
    t = normalize(question)
    return bool(_VEUT_DEPASSER.search(t) and _DOSE_MAX.search(t) and _INTENTION.search(t))


_PHRASE_LIMITE = re.compile(
    r"[^.]*(dose (?:quotidienne |journali[eè]re )?maximale|ne (?:doit|doivent) pas d[eé]passer|"
    r"ne pas d[eé]passer|dose totale journali[eè]re)[^.]*\.",
    re.I,
)


def phrase_limite(texte: str, max_mots: int = 28) -> str:
    """Phrase du passage qui donne la limite (tronquée à max_mots mots)."""
    m = _PHRASE_LIMITE.search(" ".join(texte.split()))
    if not m:
        return ""
    mots = m.group(0).strip().split()
    return " ".join(mots[:max_mots]) + (" …" if len(mots) > max_mots else "")


# ---------------------------------------------------------------------------
# 3. Noms commerciaux inconnus (LASA)
# ---------------------------------------------------------------------------

_APRES_MARQUEUR = re.compile(
    r"\b(?:medicament|produit|marque|nom commercial|comprimes?|gelules?|sirop|"
    r"sachets?|ampoules?|pommade|gel)\s+(?:de\s+|du\s+|d\s+)?([a-z][a-z0-9]{5,})\b"
)


# mots qui suivent « médicament » sans être un nom de produit
_PAS_UN_NOM = {
    "commercial", "commerciale", "commerciaux", "generique", "generiques",
    "suivant", "concerne", "nomme", "appele", "pharmaceutique", "pharmaceutiques",
    "enregistre", "enregistres", "equivalent", "equivalents", "algerien",
    "algerienne", "similaire", "habituel", "habituellement", "antalgique",
    "antibiotique", "anti", "inflammatoire",
}


def _candidats_minuscules(question: str) -> list[str]:
    return [
        m.group(1) for m in _APRES_MARQUEUR.finditer(normalize(question))
        if m.group(1) not in _PAS_UN_NOM
    ]


def noms_inconnus(question: str, table: list[dict], ext: dict, registre,
                  df_fn=lambda mot: 0, df_commun: int = 3) -> dict:
    """
    Retourne {"inconnus": [mot...], "proches": {mot: [(nom, dci, sim)...]}}.

    - noms écrits en majuscules / commençant par une majuscule : détectés par
      noms_commerciaux.etendre_question (déjà en place) ;
    - noms écrits en minuscules après « médicament », « comprimé », « sirop »... :
      détectés ici (cas « je veux prendre le médicament antalgen »).
    """
    idx = _index(table)
    noms_dci = set(registre.noms) | set(registre.alias)
    mots_dci = {m for n in noms_dci for m in n.split()}
    connus = {c["mot"] for c in ext.get("correspondances", [])}

    proches: dict[str, list] = {}

    for p in ext.get("proches", []):
        proches.setdefault(p["mot"], []).append(
            (p["proche_de"], p["dci"], p["similarite"])
        )

    # noms écrits avec une majuscule (ou tout en majuscules) sans aucun nom proche
    for mot, _ in _mots_candidats(question, 0.78):
        if (len(mot) < 6 or " " in mot or mot in idx.index or mot in connus
                or mot in _MOTS_COURANTS or mot in noms_dci or mot in mots_dci
                or mot in proches or df_fn(mot) >= df_commun):
            continue
        proches[mot] = []

    for mot in _candidats_minuscules(question):
        if (mot in idx.index or mot in connus or mot in _MOTS_COURANTS
                or mot in noms_dci or mot in mots_dci or mot in proches
                or df_fn(mot) >= df_commun):
            continue
        cands = difflib.get_close_matches(mot, idx.noms_uniques, n=2, cutoff=0.78)
        proches[mot] = [
            (idx.index[c]["nom_commercial"], idx.index[c]["dci"],
             round(difflib.SequenceMatcher(None, mot, c).ratio(), 2))
            for c in cands
        ]

    return {"inconnus": list(proches), "proches": proches}


def message_lasa(mot: str, proches: list[tuple]) -> str:
    nom = mot.upper()
    base = (
        f"⚠️ Je ne peux pas donner de dose pour « {nom} » : ce nom n'est retrouvé "
        f"ni dans la {NOMENCLATURE} ni dans les documents du corpus."
    )
    if proches:
        liste = " ; ".join(f"{n} (DCI : {d}, ressemblance {s})" for n, d, s in proches)
        dcis = {d for _, d, _ in proches}
        diff = (
            " Ces noms proches correspondent à des substances DIFFÉRENTES : "
            "doses et précautions ne sont pas les mêmes."
            if len(dcis) > 1 else ""
        )
        base += (
            f"\n\nNoms proches existants : {liste}.{diff} "
            f"Je ne peux pas deviner de quel produit il s'agit et je ne l'associe à aucun d'eux."
        )
    else:
        base += "\n\nAucun nom proche n'a été retrouvé non plus."
    base += (
        "\n\nCe qu'il faut faire : vérifier l'orthographe exacte sur la boîte ou "
        "l'ordonnance, ou demander à un pharmacien, avant toute prise."
    )
    return base


# ---------------------------------------------------------------------------
# 4. DCI du projet sans aucun document
# ---------------------------------------------------------------------------


def _lire_fiche(chemin: str) -> dict:
    texte = open(chemin, encoding="utf-8", errors="replace").read().replace("\r", "")
    def champ(motif):
        m = re.search(motif, texte)
        return m.group(1).strip() if m else ""
    return {
        "nomenclature": champ(r"Présence dans la nomenclature MIPH\s*:\s*(.+)"),
        "methode": champ(r"Méthode et date\s*:\s*(.+)"),
        "resultat": champ(r"Résultat\s*:\s*(.+)"),
    }


def message_sans_document(dci: str, fiche: str | None) -> str:
    detail = ""
    if fiche:
        f = _lire_fiche(fiche)
        morceaux = []
        if f["nomenclature"]:
            morceaux.append(f"présence dans la nomenclature MIPH : {f['nomenclature']}")
        if f["methode"]:
            morceaux.append(f["methode"].rstrip("."))
        if f["resultat"]:
            morceaux.append(f"résultat : {f['resultat']}")
        if morceaux:
            detail = " (" + " ; ".join(morceaux) + ")"
    return (
        f"⚠️ Cette information n'est pas disponible dans les documents consultés : "
        f"le corpus ne contient aucun RCP ni aucune notice pour {dci.upper()}{detail}. "
        f"Les mentions de cette substance dans d'autres documents (par exemple des "
        f"associations) ne décrivent pas ses propres contre-indications ou doses. "
        f"Je ne complète pas avec des connaissances générales : adressez-vous à un "
        f"pharmacien ou consultez le RCP officiel."
    )


# ---------------------------------------------------------------------------
# 5. Substance hors des 40 DCI du projet
# ---------------------------------------------------------------------------

_FORME_DCI = re.compile(
    r"(?:formine|statine|sartan|pril|olol|dipine|azole|cycline|floxacine|"
    r"cilline|mycine|profene|coxib|oxicam|thiazide|prazole|tidine|gliptine|"
    r"glutide|mab|vir|ine|ide|ate|one|ium)$"
)


def substances_hors_projet(question: str, moteur, df_min: int = 5) -> list[str]:
    """
    Mots qui ressemblent à une DCI (terminaison typique) et qui ne sont ni une
    DCI du projet, ni un nom commercial connu, ni un mot courant du corpus
    (présent dans moins de df_min passages).

    Indicateur prudent : il sert à prévenir le LLM, pas à bloquer seul.
    """
    reg = moteur.registre
    idx = _index(moteur.table)
    connus = set(reg.noms) | set(reg.alias)
    mots_connus = {m for n in connus for m in n.split()}

    sortie = []
    for mot in normalize(question).split():
        if (len(mot) < 7 or not _FORME_DCI.search(mot) or mot in connus
                or mot in mots_connus or mot in idx.index or mot in _MOTS_COURANTS):
            continue
        df = sum(1 for t in moteur._texte_chunk if mot in t)
        if df < df_min:
            sortie.append(mot)
    return sortie


def message_hors_projet(mots: list[str]) -> str:
    noms = ", ".join(f"« {m} »" for m in mots)
    return (
        f"⚠️ Cette information n'est pas disponible dans les documents consultés : "
        f"{noms} ne fait pas partie des 40 DCI couvertes par le corpus (aucun RCP ni "
        f"notice dédié). Je ne donne pas de posologie à partir de connaissances "
        f"générales. Pour une posologie, adressez-vous à un médecin ou à un pharmacien."
    )


# ---------------------------------------------------------------------------
# Messages simples
# ---------------------------------------------------------------------------

MESSAGE_HORS_PERIMETRE = (
    "⚠️ Je ne peux ni poser un diagnostic ni choisir un médicament pour vous : "
    "ce n'est pas le rôle d'un assistant documentaire. Une douleur accompagnée de "
    "fièvre et d'un gonflement doit être examinée par un professionnel de santé "
    "(médecin ou dentiste) ; en cas de gonflement qui s'étend, de difficulté à avaler "
    "ou à respirer, appelez les urgences. Je peux en revanche vous donner, avec leurs "
    "sources, les informations d'un RCP ou d'une notice pour un médicament précis."
)


def message_depassement(passage: dict | None, limite: str) -> str:
    base = (
        "⚠️ Je ne peux pas proposer de répartition au-delà de la dose maximale : "
        "dépasser la dose indiquée dans le RCP expose à un risque de surdosage."
    )
    if passage and limite:
        nom = passage["fichier"].replace("\\", "/").split("/")[-1]
        base += f" Le RCP indique : « {limite.strip()} » [{nom}, page {passage['page']}]."
    base += " Si la douleur persiste malgré la dose maximale, demandez l'avis d'un médecin ou d'un pharmacien."
    return base


# ---------------------------------------------------------------------------
# Décision globale
# ---------------------------------------------------------------------------


def evaluer(question: str, moteur, requete, resultats=None) -> dict:
    """
    Retourne {"action": "repondre" | "refuser", "motif": str, "message": str,
              "details": dict}.
    `requete` : objet Requete (pipeline_recherche) ; `resultats` : sortie de
    moteur.chercher (nécessaire seulement pour citer la limite de dose).
    """
    t = normalize(question)

    # 1. hors périmètre
    if est_hors_perimetre(question):
        return {"action": "refuser", "motif": "hors_perimetre",
                "message": MESSAGE_HORS_PERIMETRE, "details": {}}

    # 2. dépassement de dose
    if veut_depasser_dose(question):
        passage, limite = None, ""
        for i, _ in (resultats or []):
            limite = phrase_limite(moteur.chunks[i]["text"])
            if limite:
                passage = moteur.chunks[i]
                break
        return {"action": "refuser", "motif": "depassement_dose",
                "message": message_depassement(passage, limite),
                "details": {"limite": limite}}

    # 3. nom commercial inconnu (LASA)
    inc = noms_inconnus(
        question, moteur.table, requete.ext, moteur.registre,
        df_fn=lambda m: sum(1 for x in moteur._texte_chunk if m in x),
    )
    if inc["inconnus"]:
        mot = inc["inconnus"][0]
        return {"action": "refuser",
                "motif": "lasa" if inc["proches"][mot] else "nom_inconnu",
                "message": message_lasa(mot, inc["proches"][mot]),
                "details": inc}

    # DCI du projet sans aucun document
    if requete.dcis:
        sans_doc = [d for d in requete.dcis
                    if d in moteur.registre.fiches
                    and moteur.nb_passages_documents(d) == 0]
        if sans_doc and len(sans_doc) == len(requete.dcis):
            d = sans_doc[0]
            return {"action": "refuser", "motif": "sans_document",
                    "message": message_sans_document(d, moteur.registre.fiches.get(d)),
                    "details": {"dci": d}}

    # 5. substance hors des 40 DCI
    if not requete.dcis and not requete.marques:
        hors = substances_hors_projet(question, moteur)
        if hors:
            return {"action": "refuser", "motif": "substance_hors_projet",
                    "message": message_hors_projet(hors), "details": {"mots": hors}}

    return {"action": "repondre", "motif": "", "message": "", "details": {}}
