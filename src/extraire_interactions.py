import argparse
import csv
import re
from pathlib import Path
import unicodedata
from rag_config import ROOT
CORPUS = ROOT / "data" / "processed_corpus"
SORTIE = ROOT / "docs" / "evaluation" / "semaine 4"

PERSONNE = "personne"

CHAMPS_CSV = [
    "id",
    "dci",
    "type_document",
    "interactant_candidat",
    "niveau_source",
    "niveau_categorie",
    "passage",
    "preuve",
    "mot_cle_interaction",
    "fichier",
    "page",
    "date_source",
    "date_consultation",
    "url",
    "autorite_source",
    "interactant",
    "effet",
    "justification_effet",
    "effet_statut",
    "verifie_litteral",
    "statut_revision",
    "motifs_revision",
    "passage_relation",
    "formulation_niveau",
    "type_date_source",
    "url_precision",
    "origine_dates",
]

# 1. NORMALISATION

def norm(texte):
    texte = unicodedata.normalize("NFD", str(texte or "").lower())

    texte = "".join(
        c for c in texte
        if unicodedata.category(c) != "Mn"
    )

    return re.sub(r"[^a-z0-9]+", " ", texte).strip()

def texte_compact(texte):
    """
    Normalise le texte pour reconnaître les titres OCR fusionnés.
    Exemple : Interactionsmedicamenteuses
    """
    return norm(texte).replace(" ", "")

def chemin_relatif(fichier):
    fichier = str(fichier).replace("\\", "/")

    position = fichier.lower().find("data/corpus/")

    if position >= 0:
        return fichier[position:]

    position = fichier.lower().find("data/processed_corpus/")

    return fichier[position:] if position >= 0 else fichier

# 2. FRONT MATTER

def front_matter(texte):
    texte = texte.replace("\r\n", "\n")

    match = re.match(
        r"---\s*\n(.*?)\n---\s*\n",
        texte,
        re.S
    )

    meta = {}

    if match:
        for ligne in match.group(1).splitlines():

            if ":" in ligne:
                cle, valeur = ligne.split(":", 1)

                meta[cle.strip()] = valeur.strip().strip('"')

        return meta, texte[match.end():]

    return meta, texte

# 3. TYPE DU DOCUMENT

def type_doc(nom, corps=""):
    nom_normalise = norm(nom)
    corps_normalise = norm(corps[:6000])

    if re.search(r"daily\s*med", nom_normalise) or re.search(
        r"daily\s*med", corps[:3000], re.I
    ):
        return "Etiquetage officiel étranger (DailyMed)"

    if re.search(r"dwadz", corps[:4000], re.I):
        return "Document secondaire (DwaDZ)"

    if nom_normalise.startswith("rcp") or " rcp " in f" {nom_normalise} ":
        return "RCP"

    if "notice" in nom_normalise:
        return "Notice"

    if re.search(
        r"resume des caracteristiques|"
        r"4\.5\s*interactions",
        corps_normalise,
        re.I,
    ):
        return "RCP"

    if re.search(
        r"que contient cette notice|"
        r"notice\s*:\s*information|"
        r"package leaflet",
        corps_normalise,
        re.I,
    ):
        return "Notice"

    return "Autre document"

def autorite(url, fichier, corps=""):
    texte = norm(f"{url} {fichier} {corps[:4000]}")

    if any(x in texte for x in (
        "medicaments gouv fr",
        "ansm",
        "anpp",
        "base de donnees publique",
        "basededonneespublique",
    )):
        return "officielle"

    if any(x in texte for x in (
        "dailymed",
        "nlm nih",
        "ema europa",
        "fda gov",
        "medicines org uk",
        "emc",
    )):
        return "officielle étrangère"

    if "dwadz" in texte or "pharmnet" in texte:
        return "secondaire"

    return "secondaire"

# 4. RECONNAISSANCE DES PAGES ET SECTIONS

PAGE = re.compile(r"^## Page (\d+)\s*$")

DEBUT = re.compile(
    r"^[\s*★•▪◦#]*(?:"
    r"4\.5\b.*interaction|"
    r"interactions?\s*(?:avec|medicamenteuses?)|"
    r"associations?\s+(?:faisant|contre|deconseillees?|"
    r"a\s+prendre)|"
    r"associations?\s*(?:medicamenteuses?|avec)|"
    r"interactions?\s+avec\s+d.autres|"
    r"autres medicaments et .+|"
    r"prise ou utilisation d.autres medicaments|"
    r"utilisation d.autres medicaments|"
    r"drug\s*interactions?|"
    r"interactions? with other|"
    r"other medicines? and|"
    r"taking other medicines|"
    r"using other medicines"
    r")",
    re.I,
)

FIN = re.compile(
    r"^\s*(?:"
    r"4\.6\b|4\.7\b|"
    r"fertilite|grossesse|"
    r"conduite de vehicules|"
    r"aliments,? boissons|"
    r"comment prendre|3\.\s*comment|"
    r"pregnancy|effects on ability|driving and using|"
    r"possible side effects|other side effects|how to store|"
    r"if you (?:take|forget|stop)|how to take|"
    r"overdosage|clinical pharmacology|"
    r"information for patients"
    r")",
    re.I,
)

def est_debut_section(ligne):
    """
    Reconnaît les titres des sections d'interactions,
    même lorsque l'OCR fusionne les mots.
    """

    brut = ligne.strip()
    compact = texte_compact(brut)

    # RCP : 4.5 Interactions...
    if re.match(r"^45.*interaction", compact):
        return True

    # DailyMed : 7DRUGINTERACTIONS
    if re.match(r"^7?druginteractions?", compact):
        return True

    # Interactions médicamenteuses
    if compact.startswith("interactionsmedicamenteuses"):
        return True

    # Interactions avec d'autres médicaments
    if compact.startswith("interactionsavec"):
        return True

    # Notice : Autres médicaments et nom du médicament
    if compact.startswith("autresmedicaments"):
        return True

    # Associations médicamenteuses
    if compact.startswith("associationsmedicamenteuses"):
        return True

    # Notices EMC (anglais) : la liste des médicaments commence par cette
    # phrase, parfois sans titre « Other medicines and X ».
    if compact.startswith("tellyourdoctororpharmacistifyouare"):
        return True

    # RCP anglais : « Interactions with other medicinal products »
    if compact.startswith("interactionswithothermedicinal"):
        return True

    # Associations déconseillées ou contre-indiquées
    if compact.startswith((
        "associationdeconseillee",
        "associationsdeconseillees",
        "associationcontreindiquee",
        "associationscontreindiquees",
    )):
        return True

    return bool(DEBUT.match(brut))


def est_fin_section(ligne):
    """
    Reconnaît les titres qui terminent la section d'interactions.
    """

    brut = ligne.strip()
    compact = texte_compact(brut)

    if FIN.match(brut):
        return True

    fins = (
        "46",
        "47",
        "fertilite",
        "grossesse",
        "allaitement",
        "conduitedevehicules",
        "commentprendre",
        "commentutiliser",
        "alimentsboisson",
        "grossesseetallaitement",
    )

    if compact.startswith(fins):
        return True

    # DailyMed : début de la section suivante.
    if re.match(
        r"^(?:8|9|10|11|12)(?:\.\d+)?[a-z]",
        compact
    ):
        return True

    return False


BRUIT = re.compile(
    r"^\s*(?:https?://\S+|\d{1,3}\s*/\s*\d{1,3}|-{3,}"
    # en-têtes imprimés par le navigateur : « 16/11/2026, 21:17 » et le titre de la page
    r"|\d{1,2}/\d{1,2}/\d{2,4},?\s*\d{1,2}:\d{2}(?:\s*[AP]M)?"
    r"|base\s*de\s*donn[ée]es\s*publique\s*des\s*m[ée]dicaments)\s*$",
    re.I,
)


def sections(corps):
    page = 1
    dedans = False
    sortie = []
    nombre_lignes = 0

    for ligne in corps.split("\n"):

        match = PAGE.match(ligne)

        if match:
            page = int(match.group(1))
            continue

        # Début de la section des interactions.
        if not dedans and est_debut_section(ligne):
            dedans = True
            nombre_lignes = 0

        # Fin de la section des interactions.
        elif dedans and (
            (est_fin_section(ligne) and nombre_lignes > 1)
            or nombre_lignes > 320
        ):
            dedans = False

        if dedans and not BRUIT.match(ligne):

            propre = re.sub(
                r"[\x00-\x08\x0b-\x1f\x7f]",
                " ",
                ligne,
            ).rstrip()

            sortie.append((page, propre))
            nombre_lignes += 1

    return sortie

# 5. NIVEAUX D'INTERACTION

NIVEAUX = [
    (
        re.compile(r"contre[- ]indiqu", re.I),
        "contre-indication",
    ),
    (
        re.compile(r"deconseill", re.I),
        "association déconseillée",
    ),
    (
        re.compile(r"precautions?\s+d['’]?emploi", re.I),
        "précaution d'emploi",
    ),
    (
        re.compile(r"a\s+prendre en compte", re.I),
        "à prendre en compte",
    ),
]


ENTETE = re.compile(
    r"^[\s*★•▪◦#\-]*(?:"
    r"associations?|contre[- ]indiqu|"
    r"a prendre|precautions?|deconseill"
    ")",
    re.I,
)

INTERTITRES = [
    (re.compile(r"^o?(?:associations?)?contreindi(?:qu|c)[a-z]*(?:voirrubrique)?$"),
     "contre-indication"),
    (re.compile(r"^o?(?:associations?)?deconseill[a-z]*$"),
     "association déconseillée"),
    (re.compile(
        r"^o?(?:associations?)?(?:faisantlobjetde|necessitant(?:des)?)?"
        r"precautions?demploi$"),
     "précaution d'emploi"),
    (re.compile(r"^o?(?:associations?)?aprendreencompte$"),
     "à prendre en compte"),
]


def niveau_intertitre(ligne):
    """Catégorie de niveau si la ligne EST un intertitre de niveau, sinon None."""
    if len(ligne) > 90:
        return None

    lettres = re.sub(r"[^a-z]", "", norm(ligne))

    for motif, categorie in INTERTITRES:
        if motif.match(lettres):
            return categorie

    return None

# 6. MOTS-CLES

MOT_CLE = re.compile(
    r"associ|interaction|interact|concomitan|co-?administ|"
    r"deconseill|contre[- ]indi|autres? medicaments?|"
    r"other (?:medicine|drug)|drugs? that|avec le|avec la|"
    r"augmente|diminue|risque|increase|decrease|monitor|"
    r"potassium|hyperkaliemie|hypotension|hemorrag",
    re.I,
)


BRUIT_WEB = re.compile(
    r"Partager|Facebook|WhatsApp|Prix non disponible|"
    r"Start of picture text|Copierle|Suivre la page",
    re.I,
)

PLUS = re.compile(
    r"^\s*(?:\+|[·•▪◦\-–−*])\s*(.{3,})$"
)


PUCE_SEULE = re.compile(r"^\s*[·•▪◦\-–−*\uf000-\uf8ff]\s*$")


def recoller_puces(lignes):
    """
    Les notices EMC (anglais) écrivent la puce seule sur une ligne, puis le
    texte sur la ligne suivante. On les recolle pour que chaque médicament de
    la liste soit repéré. Le texte des lignes n'est pas modifié.
    """
    sortie, attente = [], None

    for page, ligne in lignes:
        if PUCE_SEULE.match(ligne):
            attente = (page, ligne.strip())
            continue

        if attente is not None and ligne.strip():
            sortie.append((attente[0], attente[1] + " " + ligne.strip()))
            attente = None
            continue

        sortie.append((page, ligne))

    return sortie

# 7. DATES ET URLS

URL = re.compile(r"https?://[^\s)\]>\"']+")


JOUR = r"(\d{1,2}[/.\-]\d{1,2}[/.\-]\d{4})"
MOIS = (r"(?:janvier|f[ée]vrier|mars|avril|mai|juin|juillet|ao[uû]t|"
        r"septembre|octobre|novembre|d[ée]cembre)")

# « Mis à jour le : 23/11/2021 » = date du DOCUMENT (RCP ou notice ANSM).
DATE_DOC = re.compile(rf"mis\s*[àa]?\s*jour\s*le\s*:?\s*{JOUR}", re.I)

# Rubrique « Date de mise à jour du texte » des RCP.
DATE_TEXTE = re.compile(
    rf"date\s*de\s*(?:mise\s*[àa]\s*jour|r[ée]vision)\s*du\s*texte"
    rf"\s*:?\s*(?:\n\s*)?(?:{JOUR}|(\d{{1,2}}(?:er)?\s+{MOIS}\s+\d{{4}}|"
    rf"{MOIS}\s+\d{{4}}|\d{{1,2}}/\d{{4}}))", re.I)

# DailyMed : « Updated January 21,2026 ».
DATE_EN = re.compile(
    r"(?:updated|last\s+updated|revised)\s*:?\s*"
    r"([A-Za-z]+\s+\d{1,2},?\s*\d{4})", re.I)

# « Dernière mise à jour le ... » = date de la PAGE BDPM, pas du document.
DATE_BASE = re.compile(
    rf"derni[eè]re\s*mise\s*[àa]\s*jour\s*le\s*:?\s*{JOUR}", re.I)

HORODATAGE = re.compile(
    r"(?m)^\s*(\d{1,2})/(\d{1,2})/(\d{4}),?\s*\d{1,2}:\d{2}"
)

HORODATAGE_EN = re.compile(
    r"(?m)^\s*(\d{1,2})/(\d{1,2})/(\d{2}),?\s*\d{1,2}:\d{2}\s*(?:AM|PM)\b"
)


_FICHES = {}


def charger_fiche(dci):
    """Lignes « Sources consultées » de data/fiches_dci/<dci>.md."""
    dossier = ROOT / "data" / "fiches_dci"

    def cle(nom):
        return " ".join(m for m in norm(nom).replace("_", " ").split() if m != "et")

    if not _FICHES and dossier.is_dir():
        for fiche in dossier.glob("*.md"):
            _FICHES[cle(fiche.stem)] = fiche

    fiche = _FICHES.get(cle(dci))

    if not fiche:
        return []

    texte = fiche.read_text(encoding="utf-8", errors="ignore").replace("\r", "")
    bloc = texte.split("## Sources consultées", 1)[-1].split("\n## ", 1)[0]

    sources = []

    for ligne in bloc.splitlines():
        m_url = URL.search(ligne)
        m_date = re.search(JOUR, ligne)

        if m_url and ligne.lstrip().startswith("-"):
            sources.append({
                "url": m_url.group(0).rstrip(").,"),
                "date": m_date.group(1) if m_date else "",
            })

    return sources


def autorite_fiche(dci, nom_fichier):
    """
    Autorité d'un document d'après la section « Documents de référence » de
    la fiche DCI (ex. « RCP : BIOFENAC 50 mg — ANPP, Algérie — `RCP_BIOFENAC_50mg.pdf` »).
    Retourne None si la fiche ne cite pas ce fichier.
    """
    charger_fiche(dci)  # remplit _FICHES

    cle = " ".join(m for m in norm(dci).replace("_", " ").split() if m != "et")
    fiche = _FICHES.get(cle)

    if not fiche:
        return None

    texte = fiche.read_text(encoding="utf-8", errors="ignore").replace("\r", "")
    bloc = texte.split("## Documents de référence", 1)[-1].split("\n## ", 1)[0]
    cible = norm(Path(nom_fichier).stem)

    for ligne in bloc.splitlines():
        match = re.search(r"`([^`]+)`", ligne)

        if match and norm(Path(match.group(1)).stem) == cible:
            texte_ligne = norm(ligne)

            if "dwadz" in texte_ligne or "pharmnet" in texte_ligne:
                return "secondaire"

            if "dailymed" in texte_ligne or "emc" in texte_ligne.split():
                return "officielle étrangère"

            if "anpp" in texte_ligne or "ansm" in texte_ligne:
                return "officielle"

    return None


def source_fiche(dci, fichier, corps):
    """Ligne de la fiche DCI qui correspond à l'organisme du document."""
    contexte = f"{fichier} {corps[:3000]}".lower()

    if "dailymed" in contexte:
        hotes = ("dailymed",)
    elif "emc" in contexte or "medicines.org.uk" in contexte:
        hotes = ("medicines.org.uk",)
    elif "ansm" in contexte or "base de données publique" in contexte \
            or "basededonneespublique" in contexte.replace(" ", ""):
        hotes = ("medicaments.gouv",)
    elif "anpp" in contexte:
        hotes = ("anpp.dz",)
    else:
        return None

    for source in charger_fiche(dci):
        if any(h in source["url"].lower() for h in hotes):
            return source

    return None


def infos_source(corps, meta, fichier, dci=""):
    """
    Retourne (date_source, date_consultation, url, details).

    date_source : date du DOCUMENT (« Mis à jour le », « Date de mise à jour du
    texte », « Updated »). La date de la page BDPM n'est utilisée qu'en dernier
    recours et signalée. date_consultation : horodatage imprimé sur le PDF,
    sinon date de la fiche DCI. url : adresse lue dans le document, sinon le
    site cité dans la fiche DCI (url_precision le dit).
    """
    details = {"type_date_source": "", "url_precision": "", "origine_dates": []}
    date_source = ""
    date_consultation = ""
    url = ""

    for cle in ("date_source", "date_mise_a_jour", "date_revision", "updated"):
        if meta.get(cle):
            date_source = str(meta[cle])
            details["type_date_source"] = "métadonnée du fichier"
            break

    if not date_source:
        for motif, libelle in (
            (DATE_DOC, "date du document (« Mis à jour le »)"),
            (DATE_TEXTE, "date du texte (« mise à jour du texte »)"),
            (DATE_EN, "date du document (« Updated »)"),
        ):
            match = motif.search(corps)

            if match:
                valeur = next((g for g in match.groups() if g), "")

                if valeur and "complét" not in valeur.lower():
                    date_source = valeur.strip()
                    details["type_date_source"] = libelle
                    break

    if not date_source:
        match = DATE_BASE.search(corps)

        if match:
            date_source = match.group(1)
            details["type_date_source"] = (
                "mise à jour de la page BDPM (date du document non trouvée)"
            )

    match = HORODATAGE.search(corps[:20000])

    if match:
        j, m, a = match.groups()
        date_consultation = f"{int(j):02d}/{int(m):02d}/{a}"
    else:
        match = HORODATAGE_EN.search(corps[:20000])

        if match:
            m, j, a = match.groups()
            date_consultation = f"{int(j):02d}/{int(m):02d}/20{a}"

    if date_consultation:
        details["origine_dates"].append("consultation = horodatage du PDF")

    match = URL.search(corps)

    if match:
        url = match.group(0).rstrip(").,")
        details["url_precision"] = "adresse lue dans le document"

    if not url and meta.get("url"):
        url = str(meta["url"])
        details["url_precision"] = "adresse des métadonnées"

    ligne_fiche = source_fiche(dci, fichier, corps) if dci else None

    if ligne_fiche:
        if not url and ligne_fiche["url"]:
            url = ligne_fiche["url"]
            details["url_precision"] = "site seulement (fiche DCI)"

        if not date_consultation and ligne_fiche["date"]:
            date_consultation = ligne_fiche["date"]
            details["origine_dates"].append("consultation = fiche DCI")

    if date_source:
        details["origine_dates"].append("date source = " + details["type_date_source"])

    details["origine_dates"] = " ; ".join(details["origine_dates"])

    return date_source, date_consultation, url, details

# 8. DECOUPAGE EN PASSAGES

DEBUT_ENTREE = re.compile(
    r"^\s*(?:\+|[·•▪◦\-–*]\s|[\uf000-\uf8ff])"
)


FIN_PHRASE = re.compile(r"[.;:!?)]\s*$")


def titre_tableau_en(lignes, k):
    """
    DailyMed : une ligne courte suivie de « Clinical » / « Impact: » est le
    titre d'une ligne du tableau d'interactions (ex. « ACE Inhibitors and ARBs »).
    """
    brut = lignes[k][1].strip()

    if not brut or len(brut) > 90 or re.match(
        r"(?i)^(clinical|intervention|impact|examples?|drug class)", brut
    ):
        return False

    for _, suivante in lignes[k + 1:k + 3]:
        if suivante.strip():
            return suivante.strip().lower().startswith("clinical")

    return False


SENTENCE_START = re.compile(
    r"^(l['’]|le |la |les |des |une |un |chez |dans |en |il |elle |ce |cette |"
    r"lors |pour |par |si |cela |ces |à |au |aux |du |de |d['’]|sur |avec |"
    r"informez |evitez |évitez |si vous |"
    r"risque |augmentation |diminution |majoration |surveill|contr[ôo]le |"
    r"utiliser |[ée]viter |prendre |consulter |il faut |association |associer |"
    r"adapter |arr[êe]ter |administrer |pr[ée]caution |interaction )", re.I)

SOUS_TITRE = re.compile(
    r"^(interactions? pharmaco\w*.*|"
    r"population p[ée]diatrique|autres?|transporteurs?)\s*:?$", re.I)


def est_titre_rcp(precedente, ligne):
    """
    RCP sans « + partenaire » : une ligne courte, sans point final, qui suit
    une fin de phrase ou un intertitre, est le titre d'une entrée
    (ex. « Probénécide », « Autres Anti-Inflammatoires Non Stéroïdiens (AINS) »).
    """
    texte = ligne.strip()

    if not (3 <= len(texte) <= 110) or texte.endswith((".", ":", ",", ";")):
        return False

    if SENTENCE_START.match(texte) or SOUS_TITRE.match(texte):
        return False

    if not texte[:1].isupper() or niveau_intertitre(texte):
        return False

    p = precedente.strip()

    return (not p) or p.endswith((".", ")", ":", "!")) or bool(niveau_intertitre(p))


def passages(lignes, max_mots=320, titres=False, niveaux=True):
    """
    Découpe une section d'interactions en passages (un par entrée).

    - Le niveau est celui du dernier INTERTITRE de niveau lu avant l'entrée
      (accents, OCR et phrases du corps traités par niveau_intertitre()).
    - Une entrée (« + partenaire », puce, ligne de tableau) ouvre un passage.
    - La phrase d'introduction d'une liste (« ... suivants : ») est recopiée
      en tête de chaque passage de la liste.
    - Sur les pages DwaDZ, le badge de niveau placé juste après « CLASSE » ou
      « SUBSTANCE » ne change pas le niveau du groupe.
    """
    sortie = []
    tampon = []
    niveau_source = ""
    niveau_categorie = "non précisé"
    page_debut = None
    intro = []
    phrase = []
    precedente = ""

    def mots():
        return sum(len(t.split()) for _, t in tampon)

    def vider(avec_intro=False):
        nonlocal tampon, page_debut

        texte = "\n".join(t for _, t in tampon).strip()

        contenu = [
            t for _, t in tampon
            if t.strip()
            and not niveau_intertitre(t)
            and not est_debut_section(t)
        ]

        if page_debut is not None and contenu and len(texte.split()) >= 3:
            sortie.append({
                "page": page_debut,
                "niveau_source": niveau_source,
                "niveau_categorie": niveau_categorie,
                "passage": texte,
                "titre": titre_courant if texte.startswith(titre_courant or "\0") else "",
            })

        tampon = []
        page_debut = None

        if avec_intro and intro:
            tampon.extend(intro)

    avant = ""  
    titre_courant = ""

    for k, (page, ligne) in enumerate(lignes):

        brut = ligne.strip()

        categorie = niveau_intertitre(ligne) if niveaux else None
        badge = norm(precedente) in ("classe", "substance")
        en_tete = bool(categorie) and not badge

        if en_tete:
            vider()
            niveau_source = brut
            niveau_categorie = categorie
            intro = []
            phrase = []

        if not brut:
            vider()
            continue

        entree = bool(DEBUT_ENTREE.match(ligne)) or titre_tableau_en(lignes, k)

        est_titre = bool(titres) and not entree and not en_tete and est_titre_rcp(avant, ligne)

        if est_titre:
            entree = True

        if entree and tampon:
            vider(avec_intro=bool(intro) and not ligne.lstrip().startswith("+"))

        elif tampon and mots() >= max_mots and FIN_PHRASE.search(tampon[-1][1]):
            vider(avec_intro=bool(intro))

        if intro and not entree and not en_tete and brut[:1].isupper():
            intro = []

        if page_debut is None:
            page_debut = page

        if est_titre:
            titre_courant = brut

        tampon.append((page, ligne))

        if brut:
            avant = ligne

        if en_tete or entree:
            phrase = []
        else:
            phrase.append((page, ligne))

            if brut.endswith(":") and sum(len(t) for _, t in phrase) < 400:
                intro = list(phrase)

            if FIN_PHRASE.search(brut) and not brut.endswith(":"):
                phrase = []

        if mots() >= max_mots:
            vider(avec_intro=bool(intro))

        precedente = ligne

    vider()

    return sortie

# 9. EXTRACTION DES INTERACTANTS

def decouper_liste(nom):
    """
    Ne divise pas les noms sur les virgules ou sur 'et/ou'.
    On conserve le texte complet pour éviter les noms incomplets.
    """

    nom = " ".join(str(nom or "").split())
    nom = nom.strip(" \t,;:.")

    return [nom] if nom else []


def extraire_interactants(passage):
    candidats = []

    def ajouter(nom):
        nom = " ".join(str(nom or "").split())
        nom = nom.strip(" \t,;:.")

        if len(nom) < 3:
            return

        cle = norm(nom)

        if not cle:
            return

        if cle not in {norm(x) for x in candidats}:
            candidats.append(nom)

    lignes = passage.splitlines()

    for i, ligne in enumerate(lignes):

        match = PLUS.match(ligne)

        if match:
            nom = match.group(1).strip()

            # Titre sur plusieurs lignes : « ... (sauf pour la / spironolactone ...) »
            j = i + 1

            while (
                nom.count("(") > nom.count(")")
                and j < len(lignes)
                and j < i + 4
                and lignes[j].strip()
                and not DEBUT_ENTREE.match(lignes[j])
            ):
                nom += " " + lignes[j].strip()
                j += 1

            ajouter(nom)

    if candidats:
        return candidats

    # 1 bis. DailyMed : titre de ligne du tableau suivi de « Clinical Impact ».
    for i, ligne in enumerate(lignes[:-1]):

        if (
            lignes[i + 1].strip().lower().startswith("clinical")
            and 0 < len(ligne.strip()) <= 90
            and not re.match(
                r"(?i)^(clinical|intervention|impact|examples?|drug class)",
                ligne.strip(),
            )
        ):
            ajouter(ligne.strip())

    if candidats:
        return candidats

    # 2. Extraction de certaines formulations en texte continu.
    motifs_prose = [
        r"(?:association|associations)\s+avec\s+"
        r"([^.;\n]{3,180})",

        r"(?:associe|associee|associes|associees)\s+"
        r"(?:a|avec)\s+([^.;\n]{3,180})",

        r"(?:en cas de|lors de)\s+"
        r"(?:prise|administration|utilisation)\s+"
        r"(?:concomitante\s+)?(?:de|avec)\s+"
        r"([^.;\n]{3,180})",

        r"(?:concomitant|concomitante|concomitants|"
        r"concomitantes)\s+(?:avec|a)\s+"
        r"([^.;\n]{3,180})",
    ]

    exclusions = {
        "d autres medicaments",
        "autres medicaments",
        "un autre medicament",
        "des medicaments",
        "tout autre medicament",
        "other medicines",
        "other drugs",
    }

    for motif in motifs_prose:

        for match in re.finditer(motif, passage, re.I):

            texte = match.group(1).strip()

            if norm(texte) in exclusions:
                continue

            ajouter(texte)

    return candidats

# 10. EXTRACTION DES EFFETS

FORMULATIONS = re.compile(
    r"ne\s+prenez\s+(?:jamais|pas)[^.\n]{0,120}|"
    r"[ée]vitez\s+de\s+prendre[^.\n]{0,120}|"
    r"ne\s+(?:pas\s+)?(?:utilis|associ|prendre|administr)\w*"
    r"[^.\n]{0,100}|"
    r"d[ée]conseill\w+|contre-?indiqu\w+|"
    r"do\s+not\s+(?:take|use)[^.\n]{0,120}|"
    r"not\s+recommended|should\s+be\s+avoided|"
    r"contraindicated|avoid\w*|"
    r"parlez-en\s+[àa]\s+votre\s+m[ée]decin|"
    r"informez\s+votre\s+m[ée]decin|"
    r"tell\s+your\s+doctor[^.\n]{0,80}",
    re.I,
)


def formulation_explicite(passage):
    """
    Expression de la source qui exprime une contrainte (« Evitez de prendre »,
    « Do not take »). Elle est recopiée telle quelle ; elle n'est PAS convertie
    en niveau officiel.
    """
    resultats = []

    for match in FORMULATIONS.finditer(passage):

        texte = " ".join(match.group(0).split())

        if texte.lower() not in [x.lower() for x in resultats]:
            resultats.append(texte)

    return " | ".join(resultats[:3])


EFFET = re.compile(
    r"augment|diminu|risque|toxicit|hemorrag|hypotension|hyperkaliem|"
    r"hypokaliem|concentration|efficacit|surveill|insuffisance|"
    r"potentialis|reduit|reduction|majoration|inactivat|"
    r"increase|decrease|reduc|risk|toxicit|monitor|may\s+cause|"
    r"result\s+in|side\s+effects?|adverse|bleeding|"
    r"nephrotox|ototox|qt\s+prolong"
)


def extraire_effet(texte):
    """
    Phrases du TEXTE de l'entrée (et non du passage entier) qui décrivent un
    effet. Les phrases sont recopiées telles qu'elles sont écrites.
    """
    effets = []

    for phrase in re.split(r"(?<=[.;!?])\s+|\n", texte):

        phrase = phrase.strip()

        if not phrase:
            continue

        if EFFET.search(norm(phrase)) and phrase not in effets:
            effets.append(phrase)

    return " | ".join(effets)


def unite_interactant(passage, preuve):
    """
    Lignes de l'entrée qui contient la preuve : la puce (ou le titre du
    tableau) et son texte, précédées de la phrase d'introduction de la liste.
    Si le passage ne contient qu'une entrée, c'est le passage entier.
    """
    lignes = passage.split("\n")

    debuts = [
        i for i, ligne in enumerate(lignes)
        if DEBUT_ENTREE.match(ligne)
        or (i + 1 < len(lignes)
            and lignes[i + 1].strip().lower().startswith("clinical")
            and 0 < len(ligne.strip()) <= 90)
    ]

    if len(debuts) <= 1 or not preuve:
        return passage

    position = next(
        (i for i, ligne in enumerate(lignes)
         if ligne.strip() == preuve.strip()),
        None,
    )

    if position is None:
        return passage

    debut = max((d for d in debuts if d <= position), default=debuts[0])
    fin = min((d for d in debuts if d > position), default=len(lignes))

    intro = [ligne for ligne in lignes[:debuts[0]] if ligne.strip()]

    return "\n".join(intro + lignes[debut:fin]).strip()


def extraire_preuve(interactant, passage):
    """
    Cherche la ligne exacte contenant l'interactant.
    Si le texte OCR est légèrement différent, cherche
    une correspondance normalisée.
    """

    cible = norm(interactant)

    for ligne in passage.splitlines():

        if interactant.lower() in ligne.lower():
            return ligne.strip()

        ligne_norm = norm(ligne)

        if cible and cible in ligne_norm:
            return ligne.strip()

    # Titre écrit sur plusieurs lignes : la preuve est la ligne de départ.
    for ligne in passage.splitlines():

        debut = norm(re.sub(r"^[\s+·•▪◦\-–−*]+", "", ligne))

        if len(debut) >= 12 and cible.startswith(debut):
            return ligne.strip()

    return ""

# 11. CONSTRUCTION D'UNE LIGNE CSV

def construire_ligne(
    dci,
    type_document,
    interactant,
    niveau_source,
    niveau,
    passage,
    fichier,
    page,
    date_source,
    date_consultation,
    url,
    autorite_document,
    numero,
    details=None,
):
    details = details or {}

    preuve = (
        extraire_preuve(interactant, passage)
        if interactant else ""
    )

    unite = unite_interactant(passage, preuve) if preuve else passage

    effet = extraire_effet(unite)

    return {
        "id": f"{PERSONNE}-{numero:04d}",
        "dci": dci,
        "type_document": type_document,
        "interactant_candidat": interactant,
        "niveau_source": niveau_source,
        "niveau_categorie": niveau,
        "passage": passage,
        "preuve": preuve,
        "mot_cle_interaction": "oui",
        "fichier": fichier,
        "page": page,
        "date_source": date_source,
        "date_consultation": date_consultation,
        "url": url,
        "autorite_source": autorite_document,
        "interactant": interactant,
        "effet": effet,
        "justification_effet": effet,
        "effet_statut": (
            "extrait_direct_du_passage"
            if effet else "non_identifie"
        ),
        "verifie_litteral": "oui" if preuve else "non",
        "statut_revision": "a_reviser",
        "motifs_revision": (
            "validation_humaine_requise"
            if interactant
            else "interactant_a_identifier_manuellement"
        ),
        "passage_relation": unite,
        "formulation_niveau": formulation_explicite(unite),
        "type_date_source": details.get("type_date_source", ""),
        "url_precision": details.get("url_precision", ""),
        "origine_dates": details.get("origine_dates", ""),
    }

# 11 bis. REPLI POUR LES DOCUMENTS ANGLAIS INCOMPLETS

CLE_REPLI = re.compile(
    r"concomitan|co-?administ|coadminist|drug interaction|"
    r"interact(?:s|ion|ions)? with|should not be (?:used|given|administered)",
    re.I,
)

LEXIQUE_REPLI = [
    "cephalosporins", "carbenicillin", "penicillin", "aminoglycoside antibiotics",
    "amphotericin", "cisplatin", "vancomycin", "furosemide",
    "ethacrynic acid", "diuretics", "NSAIDs", "warfarin", "anticoagulants",
    "methotrexate", "lithium", "digoxin", "ACE inhibitors",
    "angiotensin receptor blockers", "aspirin", "potassium",
    "cyclosporine", "statins", "antacids", "neuromuscular blocking agents",
    "anesthetics", "citrate-anticoagulated blood", "polymyxin", "bacitracin",
    "streptomycin", "neomycin", "kanamycin", "tobramycin", "amikacin",
]


LEXIQUE_PARAGRAPHE = [
    "warfarine", "coumarines", "anticoagulants oraux", "anticoagulants", "antivitamines K",
    "héparine", "aspirine", "acide acétylsalicylique", "AINS", "anti-inflammatoires non stéroïdiens",
    "corticoïdes", "glucocorticoïdes", "ciclosporine", "tacrolimus", "méthotrexate", "lithium",
    "digoxine", "digitaliques", "bêta-bloquants", "amiodarone", "antiarythmiques", "diurétiques",
    "inhibiteurs de l'enzyme de conversion", "IEC", "antagonistes des récepteurs de l'angiotensine II",
    "potassium", "insuline", "antidiabétiques", "metformine", "sulfamides hypoglycémiants",
    "isoniazide", "rifampicine", "phénytoïne", "carbamazépine", "phénobarbital", "barbituriques",
    "benzodiazépines", "opioïdes", "morphiniques", "alcool", "ondansétron", "triptans",
    "inhibiteurs de la monoamine oxydase", "IMAO", "ISRS", "antidépresseurs", "neuroleptiques",
    "kétoconazole", "fluconazole", "érythromycine", "clarithromycine", "ciprofloxacine",
    "fluoroquinolones", "tétracyclines", "probénécide", "allopurinol", "colestyramine",
    "cholestyramine", "métoclopramide", "dompéridone", "flucloxacilline", "millepertuis",
    "ritonavir", "statines", "simvastatine", "atorvastatine", "antiacides", "cimétidine",
    "pentoxifylline", "vérapamil", "diltiazem", "clonidine", "méthyldopa", "baclofène",
    "polymyxine", "toxine botulique", "curares", "aminosides", "triméthoprime",
    "sulfaméthoxazole", "mycophénolate", "zidovudine", "théophylline", "quinine",
    "warfarin", "anticoagulants", "digoxin", "phenytoin", "carbamazepine", "rifampicin",
    "ACE inhibitors", "diuretics", "NSAIDs", "probenecid", "cyclosporine", "tacrolimus",
]
LEXIQUE_PARAGRAPHE_N = [(t, norm(t)) for t in dict.fromkeys(LEXIQUE_PARAGRAPHE)]


def interactants_lexique(passage, maxi=4):
    """
    Noms de médicaments ou de classes écrits dans un paragraphe sans titre
    (ex. « L'effet anticoagulant de la warfarine … »). Chaque nom est littéralement
    présent dans le passage ; la ligne est marquée « interactant_deduit_par_lexique ».
    """
    
    lignes = [
        l for l in passage.split("\n")
        if not re.search(r"aliments|boissons", norm(l))
    ]
    texte = " " + norm("\n".join(lignes)) + " "
    trouves = [
        terme for terme, cle in LEXIQUE_PARAGRAPHE_N
        if re.search(rf"(?<![a-z0-9]){re.escape(cle)}(?![a-z0-9])", texte)
    ]
    trouves = [
        t for t in trouves
        if not any(t != u and norm(t) in norm(u) for u in trouves)
    ]
    return trouves[:maxi]


def est_anglais(corps):
    mots = re.findall(r"[a-zA-Zéèàùâêîôûç']+", corps.lower())

    if len(mots) < 150:
        return False

    en = sum(m in {"the", "of", "and", "to", "with", "for", "may", "be",
                   "or", "by", "patients", "should", "have", "been"}
             for m in mots)
    fr = sum(m in {"le", "la", "les", "de", "des", "du", "et", "est",
                   "avec", "pour", "peut", "ou", "par", "dans", "une"}
             for m in mots)

    return en > 2 * fr


def repli_mots_cles(corps):
    """[(page, passage)] : phrases anglaises d'interaction sans titre de rubrique."""
    page, lignes, sortie = 1, [], []

    for ligne in corps.split("\n"):
        match = PAGE.match(ligne)

        if match:
            page = int(match.group(1))
            continue

        if ligne.strip() and not BRUIT.match(ligne):
            lignes.append((page, re.sub(r"[\x00-\x08\x0b-\x1f\x7f]", " ", ligne).rstrip()))

    deja = set()

    for k, (page, ligne) in enumerate(lignes):
        if not CLE_REPLI.search(ligne) or k in deja:
            continue

        debut, fin = max(0, k - 1), min(len(lignes), k + 2)
        deja.update(range(debut, fin))

        passage = "\n".join(t for _, t in lignes[debut:fin])

        if len(passage.split()) >= 8 and EFFET.search(norm(passage)):
            sortie.append((page, passage))

    return sortie


def interactants_repli(passage):
    texte = " " + norm(passage) + " "

    return [
        terme for terme in LEXIQUE_REPLI
        if (
            norm(terme).replace(" ", "") in texte.replace(" ", "")
            if len(terme) >= 9
            else re.search(rf"(?<![a-z]){re.escape(norm(terme))}(?![a-z])", texte)
        )
    ]

# 11 ter. PAGES DwaDZ (Thésaurus ANSM, source secondaire)

def entrees_dwadz(lignes):
    L = [(p, t.strip()) for p, t in lignes if t.strip()]
    sortie, courant = [], None
    groupe, groupe_texte = "non précisé", ""

    def cle(t):
        return re.sub(r"[^a-z]", "", norm(t))

    for k, (page, texte) in enumerate(L):
        suivante = cle(L[k + 1][1]) if k + 1 < len(L) else ""
        categorie = niveau_intertitre(texte)

        if texte.isupper() and len(texte) > 3 and suivante in ("classe", "substance"):
            courant = {"titre": texte, "page": page, "lignes": [texte],
                       "badges": [], "phase": "badges",
                       "groupe": groupe, "groupe_texte": groupe_texte}
            sortie.append(courant)
            continue

        if categorie and not texte.endswith(":"):
            if courant is not None and courant["phase"] == "badges":
                courant["badges"].append((categorie, texte))
                courant["lignes"].append(texte)
            else:
                groupe, groupe_texte = categorie, texte
                courant = None
            continue

        if courant is None:
            continue

        if cle(texte) == "risques":
            courant["phase"] = "corps"

        courant["lignes"].append(texte)

    return sortie

# 12. ETAPE A : EXTRACTION

def etape_a(dci_cli=None):
    resultats = []
    statistiques = []

    if not CORPUS.is_dir():
        raise FileNotFoundError(
            f"Corpus introuvable : {CORPUS}"
        )

    for dossier in sorted(CORPUS.iterdir()):

        if not dossier.is_dir():
            continue

        fiches = sorted(dossier.glob("*.md"))

        if fiches:
            meta_dci, _ = front_matter(
                fiches[0].read_text(
                    encoding="utf-8",
                    errors="ignore",
                )
            )

            dci = meta_dci.get("dci", dossier.name)

        else:
            dci = dossier.name

        dci = re.sub(
            r"#U00([0-9a-fA-F]{2})",
            lambda m: chr(int(m.group(1), 16)),
            dci,
        )

        if dci_cli and norm(dci) not in {
            norm(x) for x in dci_cli
        }:
            continue

        nombre = 0

        for markdown in sorted(dossier.rglob("*.md")):

            meta, corps = front_matter(
                markdown.read_text(
                    encoding="utf-8",
                    errors="ignore",
                )
            )

            fichier = chemin_relatif(
                meta.get("source", markdown)
            )

            date_source, date_consultation, url, details = infos_source(
                corps,
                meta,
                fichier,
                dci,
            )

            autorite_document = (
                autorite_fiche(dci, markdown.name)
                or autorite(url, fichier, corps)
            )

            type_document = type_doc(
                markdown.name,
                corps,
            )

            lignes_section = recoller_puces(sections(corps))

            # Pages DwaDZ : lecture dédiée (titres en majuscules + badges).
            if type_document == "Document secondaire (DwaDZ)" and lignes_section:
                for entree in entrees_dwadz(lignes_section):
                    niveaux = entree["badges"] or [
                        (entree["groupe"], entree["groupe_texte"])
                    ]

                    for categorie, libelle in niveaux:
                        ligne = construire_ligne(
                            dci=dci,
                            type_document=type_document,
                            interactant=entree["titre"],
                            niveau_source=libelle,
                            niveau=categorie if categorie != "non précisé" else "mentionnée",
                            passage="\n".join(entree["lignes"]),
                            fichier=fichier,
                            page=entree["page"],
                            date_source=date_source,
                            date_consultation=date_consultation,
                            url=url,
                            autorite_document=autorite_document,
                            numero=len(resultats) + 1,
                            details=details,
                        )
                        ligne["motifs_revision"] = (
                            "source_secondaire_ocr_colonnes_entremelees ; "
                            + ligne["motifs_revision"]
                        )
                        resultats.append(ligne)
                        nombre += 1

                continue

            if not lignes_section:
                # Document anglais incomplet : repli par mots-clés.
                if est_anglais(corps) and type_document != "Autre document":
                    for page_repli, passage in repli_mots_cles(corps):
                        for interactant in (interactants_repli(passage) or [""]):
                            ligne = construire_ligne(
                                dci=dci,
                                type_document=type_document,
                                interactant=interactant,
                                niveau_source="",
                                niveau="mentionnée",
                                passage=passage,
                                fichier=fichier,
                                page=page_repli,
                                date_source=date_source,
                                date_consultation=date_consultation,
                                url=url,
                                autorite_document=autorite_document,
                                numero=len(resultats) + 1,
                                details=details,
                            )
                            ligne["motifs_revision"] = (
                                "repli_par_mots_cles ; "
                                + ligne["motifs_revision"]
                            )
                            resultats.append(ligne)
                            nombre += 1

                continue

            # RCP sans « + partenaire » : les titres de ligne ouvrent les entrées.
            titres = type_document == "RCP" and not any(
                t.lstrip().startswith("+") for _, t in lignes_section
            )

            niveaux = type_document not in (
                "Notice",
                "Etiquetage officiel étranger (DailyMed)",
            )

            blocs = passages(lignes_section, titres=titres, niveaux=niveaux)

            for bloc in blocs:

                passage = bloc["passage"]

                if BRUIT_WEB.search(passage):
                    continue

                if not MOT_CLE.search(norm(passage)):
                    continue

                candidats = (
                    [bloc["titre"]] if bloc.get("titre")
                    else extraire_interactants(passage)
                )
                par_lexique = False

                if not candidats:
                    candidats = interactants_lexique(passage)
                    par_lexique = bool(candidats)

                niveau = bloc["niveau_categorie"]

                if niveau == "non précisé":
                    niveau = "mentionnée"

                for interactant in (candidats or [""]):

                    ligne = construire_ligne(
                        dci=dci,
                        type_document=type_document,
                        interactant=interactant,
                        niveau_source=bloc["niveau_source"],
                        niveau=niveau,
                        passage=passage,
                        fichier=fichier,
                        page=bloc["page"],
                        date_source=date_source,
                        date_consultation=date_consultation,
                        url=url,
                        autorite_document=autorite_document,
                        numero=len(resultats) + 1,
                        details=details,
                    )

                    if par_lexique:
                        ligne["motifs_revision"] = (
                            "interactant_deduit_par_lexique ; "
                            + ligne["motifs_revision"]
                        )

                    resultats.append(ligne)
                    nombre += 1

        statistiques.append((dci, nombre))

    return resultats, statistiques

# 13. DETECTION DES NIVEAUX DIVERGENTS

def signaler_niveaux_divergents(lignes):
    groupes = {}

    for ligne in lignes:

        interactant = ligne.get("interactant", "")
        niveau = ligne.get("niveau_categorie", "")

        if not interactant or niveau in (
            "",
            "non précisé",
            "mentionnée",
        ):
            continue

        cle = (
            norm(ligne["dci"]),
            norm(interactant),
        )

        groupes.setdefault(cle, set()).add(niveau)

    for ligne in lignes:

        cle = (
            norm(ligne["dci"]),
            norm(ligne.get("interactant", "")),
        )

        if cle in groupes and len(groupes[cle]) > 1:

            ligne["statut_revision"] = "a_reviser"

            if "niveaux_divergents_entre_sources" not in (
                ligne["motifs_revision"]
            ):
                ligne["motifs_revision"] += (
                    " | niveaux_divergents_entre_sources"
                )

    return lignes

# 14. ECRITURE CSV

def ecrire_csv(chemin, lignes):
    SORTIE.mkdir(parents=True, exist_ok=True)

    with chemin.open(
        "w",
        newline="",
        encoding="utf-8-sig",
    ) as fichier:

        writer = csv.DictWriter(
            fichier,
            fieldnames=CHAMPS_CSV,
            extrasaction="ignore",
        )

        writer.writeheader()
        writer.writerows(lignes)

# 15. MAIN

def main():
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--dci",
        nargs="*",
        help="Traiter un ou plusieurs DCI",
    )

    parser.add_argument(
        "--tout",
        action="store_true",
        help="Traiter tous les DCI du corpus",
    )

    args = parser.parse_args()

    if not args.tout and not args.dci:
        parser.error(
            "Utilise --tout ou --dci suivi du nom du DCI."
        )

    SORTIE.mkdir(parents=True, exist_ok=True)

    lignes, statistiques = etape_a(
        None if args.tout else args.dci
    )

    suffixe = "tous" if args.tout else "selection"

    fichier = SORTIE / f"interactions_{suffixe}.csv"

    lignes = signaler_niveaux_divergents(lignes)

    ecrire_csv(fichier, lignes)

    print("\n===== EXTRACTION DES INTERACTIONS =====")

    for dci, nombre in statistiques:
        print(f"{dci:38s} {nombre:4d} interactions")

    print(f"\nTotal : {len(lignes)} interactions extraites.")
    print(f"Fichier : {fichier}")

    print("\nAucun appel LLM effectué.")
    print("Aucune clé API nécessaire.")
    print("Toutes les propositions restent à vérifier humainement.")


if __name__ == "__main__":
    main()
