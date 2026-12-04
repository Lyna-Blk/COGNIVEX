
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


def norm(texte):
    texte = unicodedata.normalize("NFD", str(texte or "").lower())
    texte = "".join(
        c for c in texte
        if unicodedata.category(c) != "Mn"
    )
    return re.sub(r"[^a-z0-9]+", " ", texte).strip()


def chemin_relatif(fichier):
    fichier = str(fichier).replace("\\", "/")

    position = fichier.lower().find("data/corpus/")
    if position >= 0:
        return fichier[position:]

    position = fichier.lower().find("data/processed_corpus/")
    return fichier[position:] if position >= 0 else fichier


def front_matter(texte):
    texte = texte.replace("\r\n", "\n")
    match = re.match(r"---\s*\n(.*?)\n---\s*\n", texte, re.S)

    meta = {}

    if match:
        for ligne in match.group(1).splitlines():
            if ":" in ligne:
                cle, valeur = ligne.split(":", 1)
                meta[cle.strip()] = valeur.strip().strip('"')

        return meta, texte[match.end():]

    return meta, texte


def type_doc(nom, corps=""):
    nom = norm(nom)

    if "dailymed" in nom:
        return "Etiquetage officiel étranger (DailyMed)"

    if nom.startswith("rcp") or " rcp " in f" {nom} ":
        return "RCP"

    if "notice" in nom:
        return "Notice"

    if re.search(
        r"résumé des caractéristiques|resume des caracteristiques|4\.5\s*interactions",
        corps[:6000],
        re.I,
    ):
        return "RCP"

    if re.search(
        r"que contient cette notice|notice\s*:\s*information|package leaflet",
        corps[:6000],
        re.I,
    ):
        return "Notice"

    return "Autre document"


def autorite(url, fichier, corps=""):
    texte = f"{url} {fichier} {corps[:4000]}".lower()

    if any(x in texte for x in (
        "medicaments.gouv.fr",
        "ansm",
        "anpp",
        "base de données publique",
        "basededonneespublique",
    )):
        return "officielle"

    if any(x in texte for x in (
        "dailymed",
        "nlm.nih",
        "ema.europa",
        "fda.gov",
        "medicines.org.uk",
        "emc",
    )):
        return "officielle étrangère"

    if "dwadz" in texte or "pharmnet" in texte:
        return "secondaire"

    return "secondaire"


PAGE = re.compile(r"^## Page (\d+)\s*$")

DEBUT = re.compile(
    r"^[\s*★•#]*(?:"
    r"4\.5\b.*interaction|"
    r"interactions?\s*(?:avec|médicamenteuses?)|"
    r"autres médicaments et .+|"
    r"prise ou utilisation d.autres médicaments|"
    r"utilisation d.autres médicaments|"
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
    r"fertilité|grossesse|"
    r"conduite de véhicules|"
    r"aliments,? boissons|"
    r"comment prendre|3\.\s*comment|"
    r"pregnancy|effects on ability|"
    r"overdosage|clinical pharmacology|"
    r"information for patients"
    r")",
    re.I,
)

BRUIT = re.compile(
    r"^\s*(?:https?://\S+|\d{1,3}\s*/\s*\d{1,3}|-{3,})\s*$"
)

NIVEAUX = [
    (
        re.compile(r"contre[- ]indiqu", re.I),
        "contre-indication",
    ),
    (
        re.compile(r"d[ée]conseill", re.I),
        "association déconseillée",
    ),
    (
        re.compile(r"pr[ée]cautions?\s+d['’]emploi", re.I),
        "précaution d'emploi",
    ),
    (
        re.compile(r"[àa]\s+prendre en compte", re.I),
        "à prendre en compte",
    ),
]

ENTETE = re.compile(
    r"^[\s*★•#\-]*(?:"
    r"associations?|contre[- ]indiqu|"
    r"a prendre|à prendre|précautions?|d[ée]conseill"
    ")",
    re.I,
)

MOT_CLE = re.compile(
    r"associ|interaction|interact|concomitan|co-?administ|"
    r"d[ée]conseill|contre[- ]indi|autres? m[ée]dicaments?|"
    r"other (?:medicine|drug)|drugs? that|avec le|"
    r"augmente|diminue|risque|increase|decrease|monitor",
    re.I,
)

BRUIT_WEB = re.compile(
    r"Partager|Facebook|WhatsApp|Prix non disponible|"
    r"Start of picture text|Copierle|Suivre la page",
    re.I,
)

PLUS = re.compile(r"^\s*\+\s*(.{3,160})$")

URL = re.compile(r"https?://[^\s)\]>\"']+")

DATE = re.compile(
    r"(?:mis\s*[àa]?\s*jour\s*le|"
    r"date\s*de\s*(?:mise\s*[àa]\s*jour|révision)\s*du\s*texte)"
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

    for cle in ("date_source", "date_mise_a_jour", "date_revision", "updated"):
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

        if not dedans and DEBUT.match(ligne):
            dedans = True
            nombre_lignes = 0

        elif dedans and (
            (FIN.match(ligne) and nombre_lignes > 1)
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


DEBUT_ENTREE = re.compile(
    r"^\s*(?:\+|[·•▪◦\-–]\s|[\uf000-\uf8ff])"
)

FIN_PHRASE = re.compile(r"[.;:!?)]\s*$")


def passages(lignes, max_mots=170):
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

        if page_debut is not None and len(texte.split()) >= 8:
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

        for motif, categorie in NIVEAUX:
            if (
                motif.search(ligne)
                and len(ligne.split()) <= 12
                and ENTETE.match(ligne)
            ):
                vider()
                niveau_source = ligne.strip()
                niveau_categorie = categorie
                break

        if not brut:
            if tampon and mots() >= 40:
                vider()
            continue

        entree = bool(DEBUT_ENTREE.match(ligne))

        if tampon and entree and mots() >= max_mots:
            vider()

        elif tampon and mots() >= 320 and FIN_PHRASE.search(tampon[-1][1]):
            vider()

        if page_debut is None:
            page_debut = page

        tampon.append((page, ligne))

    vider()

    return sortie


FORMULATIONS = re.compile(
    r"ne\s+prenez\s+(?:jamais|pas)[^.\n]{0,120}|"
    r"[ée]vitez\s+de\s+prendre[^.\n]{0,120}|"
    r"ne\s+(?:pas\s+)?(?:utilis|associ|prendre|administr)\w*[^.\n]{0,100}|"
    r"d[ée]conseill\w+|contre-?indiqu\w+|"
    r"augmente[^.\n]{0,100}|diminue[^.\n]{0,100}|"
    r"risque[^.\n]{0,100}|"
    r"not\s+recommended|should\s+be\s+avoided|contraindicated|avoid\w*",
    re.I,
)


def formulation_explicite(passage):
    resultats = []

    for match in FORMULATIONS.finditer(passage):
        texte = " ".join(match.group(0).split())

        if texte.lower() not in [x.lower() for x in resultats]:
            resultats.append(texte)

    return " | ".join(resultats[:3])


def extraire_interactants(passage):
    candidats = []

    for ligne in passage.splitlines():
        match = PLUS.match(ligne)

        if match:
            nom = match.group(1).strip()
            if nom not in candidats:
                candidats.append(nom)

    return candidats


def extraire_effet(passage):
    """
    Extrait uniquement les phrases contenant des indices d'effet.
    Aucune reformulation ni génération automatique.
    """
    effets = []

    for phrase in re.split(r"(?<=[.;!?])\s+|\n", passage):
        phrase = phrase.strip()

        if not phrase:
            continue

        if re.search(
            r"augmente|diminue|risque|toxicité|toxicit|"
            r"hémorrag|hypotension|hyperkaliémie|"
            r"concentration|efficacité|surveillance|"
            r"increase|decrease|risk|toxicity|monitor",
            phrase,
            re.I,
        ):
            if phrase not in effets:
                effets.append(phrase)

    return " | ".join(effets)


def extraire_preuve(interactant, passage):
    for ligne in passage.splitlines():
        if interactant.lower() in ligne.lower():
            return ligne.strip()

    return ""


def etape_a(dci_cli=None):
    resultats = []
    statistiques = []

    if not CORPUS.is_dir():
        raise FileNotFoundError(f"Corpus introuvable : {CORPUS}")

    for dossier in sorted(CORPUS.iterdir()):

        if not dossier.is_dir():
            continue

        fiches = sorted(dossier.glob("*.md"))

        if fiches:
            meta_dci, _ = front_matter(
                fiches[0].read_text(encoding="utf-8", errors="ignore")
            )
            dci = meta_dci.get("dci", dossier.name)
        else:
            dci = dossier.name

        if dci_cli and norm(dci) not in {norm(x) for x in dci_cli}:
            continue

        nombre = 0

        for markdown in sorted(dossier.rglob("*.md")):

            meta, corps = front_matter(
                markdown.read_text(encoding="utf-8", errors="ignore")
            )

            fichier = chemin_relatif(meta.get("source", markdown))

            date_source, date_consultation, url = infos_source(
                corps, meta, fichier
            )

            autorite_document = autorite(url, fichier, corps)
            type_document = type_doc(markdown.name, corps)

            if type_document not in ("RCP", "Notice", "Etiquetage officiel étranger (DailyMed)"):
                continue

            blocs = passages(sections(corps))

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

                effet = extraire_effet(passage)

                if candidats:
                    for interactant in candidats:

                        preuve = extraire_preuve(interactant, passage)

                        resultats.append({
                            "id": f"{PERSONNE}-{len(resultats)+1:04d}",
                            "dci": dci,
                            "type_document": type_document,
                            "interactant_candidat": interactant,
                            "niveau_source": bloc["niveau_source"],
                            "niveau_categorie": niveau,
                            "passage": passage,
                            "preuve": preuve,
                            "mot_cle_interaction": "oui",
                            "fichier": fichier,
                            "page": bloc["page"],
                            "date_source": date_source,
                            "date_consultation": date_consultation,
                            "url": url,
                            "autorite_source": autorite_document,
                            "interactant": interactant,
                            "effet": effet,
                            "justification_effet": effet,
                            "effet_statut": "extrait_direct_du_passage" if effet else "non_identifie",
                            "verifie_litteral": "oui" if preuve else "non",
                            "statut_revision": "a_reviser",
                            "motifs_revision": "validation_humaine_requise",
                            "passage_relation": passage,
                            "formulation_niveau": formulation_explicite(passage),
                            "type_date_source": "",
                            "url_precision": "adresse du document" if url else "",
                            "origine_dates": "métadonnées ou document",
                        })

                        nombre += 1

                else:
                    resultats.append({
                        "id": f"{PERSONNE}-{len(resultats)+1:04d}",
                        "dci": dci,
                        "type_document": type_document,
                        "interactant_candidat": "",
                        "niveau_source": bloc["niveau_source"],
                        "niveau_categorie": niveau,
                        "passage": passage,
                        "preuve": "",
                        "mot_cle_interaction": "oui",
                        "fichier": fichier,
                        "page": bloc["page"],
                        "date_source": date_source,
                        "date_consultation": date_consultation,
                        "url": url,
                        "autorite_source": autorite_document,
                        "interactant": "",
                        "effet": effet,
                        "justification_effet": effet,
                        "effet_statut": "extrait_direct_du_passage" if effet else "non_identifie",
                        "verifie_litteral": "non",
                        "statut_revision": "a_reviser",
                        "motifs_revision": "interactant_a_identifier_manuellement",
                        "passage_relation": passage,
                        "formulation_niveau": formulation_explicite(passage),
                        "type_date_source": "",
                        "url_precision": "adresse du document" if url else "",
                        "origine_dates": "métadonnées ou document",
                    })

                    nombre += 1

        statistiques.append((dci, nombre))

    return resultats, statistiques


def signaler_niveaux_divergents(lignes):
    groupes = {}

    for ligne in lignes:

        interactant = ligne.get("interactant", "")
        niveau = ligne.get("niveau_categorie", "")

        if not interactant or niveau in ("", "non précisé", "mentionnée"):
            continue

        cle = (norm(ligne["dci"]), norm(interactant))
        groupes.setdefault(cle, set()).add(niveau)

    for ligne in lignes:

        cle = (
            norm(ligne["dci"]),
            norm(ligne.get("interactant", "")),
        )

        if cle in groupes and len(groupes[cle]) > 1:

            ligne["statut_revision"] = "a_reviser"

            ligne["motifs_revision"] += (
                " | niveaux_divergents_entre_sources"
            )

    return lignes


def ecrire_csv(chemin, lignes):
    SORTIE.mkdir(parents=True, exist_ok=True)

    with chemin.open("w", newline="", encoding="utf-8-sig") as fichier:

        writer = csv.DictWriter(
            fichier,
            fieldnames=CHAMPS_CSV,
            extrasaction="ignore",
        )

        writer.writeheader()
        writer.writerows(lignes)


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
        parser.error("Utilise --tout ou --dci suivi du nom du DCI.")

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
