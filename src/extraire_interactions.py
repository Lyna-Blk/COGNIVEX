
import argparse
import csv
import re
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


# ============================================================
# 1. NORMALISATION
# ============================================================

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


# ============================================================
# 2. FRONT MATTER
# ============================================================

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


# ============================================================
# 3. TYPE DU DOCUMENT
# ============================================================

def type_doc(nom, corps=""):
    nom_normalise = norm(nom)
    corps_normalise = norm(corps[:6000])

    if "dailymed" in nom_normalise:
        return "Etiquetage officiel étranger (DailyMed)"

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


# ============================================================
# 4. RECONNAISSANCE DES PAGES ET SECTIONS
# ============================================================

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
    r"pregnancy|effects on ability|"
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
    r"^\s*(?:https?://\S+|\d{1,3}\s*/\s*\d{1,3}|-{3,})\s*$"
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


# ============================================================
# 5. NIVEAUX D'INTERACTION
# ============================================================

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


# ============================================================
# 6. MOTS-CLES
# ============================================================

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


# Reconnaissance des lignes qui commencent par une puce.
PLUS = re.compile(
    r"^\s*(?:\+|[·•▪◦\-–*])\s*(.{3,})$"
)


# ============================================================
# 7. DATES ET URLS
# ============================================================

URL = re.compile(r"https?://[^\s)\]>\"']+")


DATE = re.compile(
    r"(?:mis\s*a?\s*jour\s*le|"
    r"date\s*de\s*(?:mise\s*a\s*jour|revision)\s*du\s*texte)"
    r"\s*:?\s*(\d{1,2}[/.\-]\d{1,2}[/.\-]\d{4})",
    re.I,
)


HORODATAGE = re.compile(
    r"(?m)^\s*(\d{1,2})/(\d{1,2})/(\d{4}),?\s*\d{1,2}:\d{2}"
)


def infos_source(corps, meta, fichier):
    date_source = ""
    date_consultation = ""
    url = ""

    for cle in (
        "date_source",
        "date_mise_a_jour",
        "date_revision",
        "updated",
    ):
        if meta.get(cle):
            date_source = str(meta[cle])
            break

    if not date_source:
        match = DATE.search(corps)

        if match:
            date_source = match.group(1)

    match = HORODATAGE.search(corps[:20000])

    if match:
        j, m, a = match.groups()
        date_consultation = f"{int(j):02d}/{int(m):02d}/{a}"

    match = URL.search(corps)

    if match:
        url = match.group(0).rstrip(").,")

    if not url:
        url = str(meta.get("url", ""))

    return date_source, date_consultation, url


# ============================================================
# 8. DECOUPAGE EN PASSAGES
# ============================================================

DEBUT_ENTREE = re.compile(
    r"^\s*(?:\+|[·•▪◦\-–*]\s|[\uf000-\uf8ff])"
)


FIN_PHRASE = re.compile(r"[.;:!?)]\s*$")


def passages(lignes, max_mots=320):
    sortie = []
    tampon = []
    niveau_source = ""
    niveau_categorie = "non précisé"
    page_debut = None

    def mots():
        return sum(len(t.split()) for _, t in tampon)

    def vider():
        nonlocal tampon, page_debut

        texte = "\n".join(t for _, t in tampon).strip()

        if page_debut is not None and len(texte.split()) >= 3:
            sortie.append({
                "page": page_debut,
                "niveau_source": niveau_source,
                "niveau_categorie": niveau_categorie,
                "passage": texte,
            })

        tampon = []
        page_debut = None

    for page, ligne in lignes:

        brut = ligne.strip()

        # Détecter les titres qui indiquent le niveau d'interaction.
        for motif, categorie in NIVEAUX:

            if (
                motif.search(ligne)
                and len(ligne.split()) <= 20
                and ENTETE.match(ligne)
            ):
                vider()
                niveau_source = ligne.strip()
                niveau_categorie = categorie
                break

        # Une ligne vide termine le passage courant.
        if not brut:
            vider()
            continue

        entree = bool(DEBUT_ENTREE.match(ligne))

        # Ne jamais mélanger deux puces différentes.
        if entree and tampon:
            vider()

        elif tampon and mots() >= max_mots and FIN_PHRASE.search(
            tampon[-1][1]
        ):
            vider()

        if page_debut is None:
            page_debut = page

        tampon.append((page, ligne))

        if mots() >= max_mots:
            vider()

    vider()

    return sortie


# ============================================================
# 9. EXTRACTION DES INTERACTANTS
# ============================================================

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

    # 1. Extraction du texte complet de chaque ligne à puce.
    for ligne in passage.splitlines():

        match = PLUS.match(ligne)

        if match:
            nom = match.group(1).strip()

            # On conserve le texte entier.
            ajouter(nom)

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


# ============================================================
# 10. EXTRACTION DES EFFETS
# ============================================================

FORMULATIONS = re.compile(
    r"ne\s+prenez\s+(?:jamais|pas)[^.\n]{0,120}|"
    r"evitez\s+de\s+prendre[^.\n]{0,120}|"
    r"ne\s+(?:pas\s+)?(?:utilis|associ|prendre|administr)\w*"
    r"[^.\n]{0,100}|"
    r"deconseill\w+|contre-?indiqu\w+|"
    r"augmente[^.\n]{0,100}|diminue[^.\n]{0,100}|"
    r"risque[^.\n]{0,100}|"
    r"not\s+recommended|should\s+be\s+avoided|"
    r"contraindicated|avoid\w*",
    re.I,
)


def formulation_explicite(passage):
    resultats = []

    for match in FORMULATIONS.finditer(passage):

        texte = " ".join(match.group(0).split())

        if texte.lower() not in [x.lower() for x in resultats]:
            resultats.append(texte)

    return " | ".join(resultats[:3])


def extraire_effet(passage):
    """
    Extrait les phrases contenant des indices d'effet
    dans le passage du bullet courant uniquement.
    """

    effets = []

    for phrase in re.split(r"(?<=[.;!?])\s+|\n", passage):

        phrase = phrase.strip()

        if not phrase:
            continue

        if re.search(
            r"augmente|diminue|risque|toxicite|"
            r"hemorrag|hypotension|hyperkaliemie|"
            r"concentration|efficacite|surveillance|"
            r"increase|decrease|risk|toxicity|monitor",
            phrase,
            re.I,
        ):
            if phrase not in effets:
                effets.append(phrase)

    return " | ".join(effets)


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

    return ""


# ============================================================
# 11. CONSTRUCTION D'UNE LIGNE CSV
# ============================================================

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
):
    preuve = (
        extraire_preuve(interactant, passage)
        if interactant else ""
    )

    effet = extraire_effet(passage)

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
        "passage_relation": passage,
        "formulation_niveau": formulation_explicite(passage),
        "type_date_source": "",
        "url_precision": "adresse du document" if url else "",
        "origine_dates": "métadonnées ou document",
    }


# ============================================================
# 12. ETAPE A : EXTRACTION
# ============================================================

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

            date_source, date_consultation, url = infos_source(
                corps,
                meta,
                fichier,
            )

            autorite_document = autorite(
                url,
                fichier,
                corps,
            )

            type_document = type_doc(
                markdown.name,
                corps,
            )

            # IMPORTANT :
            # On accepte les documents qui contiennent réellement
            # une section d'interactions, même si leur type est
            # "Autre document".
            #
            # Le type original du document est conservé dans le CSV.

            lignes_section = sections(corps)

            if not lignes_section:
                continue

            blocs = passages(lignes_section)

            for bloc in blocs:

                passage = bloc["passage"]

                if BRUIT_WEB.search(passage):
                    continue

                if not MOT_CLE.search(passage):
                    continue

                candidats = extraire_interactants(passage)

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
                    )

                    resultats.append(ligne)
                    nombre += 1

        statistiques.append((dci, nombre))

    return resultats, statistiques


# ============================================================
# 13. DETECTION DES NIVEAUX DIVERGENTS
# ============================================================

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


# ============================================================
# 14. ECRITURE CSV
# ============================================================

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


# ============================================================
# 15. MAIN
# ============================================================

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
