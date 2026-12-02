import json
import os
import re

from rag_config import ROOT, normalize
DCI_CONNUES = {
    "amoxicilline", "clavulanique", "clarithromycine", "ciprofloxacine",
    "azithromycine", "levofloxacine", "bisoprolol", "amlodipine", "diclofenac",
    "paracetamol", "codeine", "naproxene", "ketoprofene", "ibuprofene",
    "meloxicam", "celecoxib", "tramadol", "losartan", "valsartan", "ramipril",
    "spironolactone", "indapamide", "hydrochlorothiazide", "ceftriaxone",
    "cefixime", "cefuroxime", "cotrimoxazole", "doxycycline", "metronidazole",
    "methyldopa", "simvastatine", "metformine",
}

_SUFFIXES_E = re.compile(r"(mycine|floxacine|cilline|statine|formine|profene|proxene)$")

DCI_SPECIAUX = {
    "paracetamol": ["acetaminophen"],         
    "cotrimoxazole": ["co-trimoxazole", "sulfamethoxazole", "trimethoprim"],
    "clavulanique": ["clavulanic acid"],
}

DCI_BOOST = 2   

def dci_dans(texte_normalise: str) -> list[tuple[str, list[str]]]:
    """[(nom_fr, [variantes_anglaises])] pour chaque médicament reconnu, ordre stable."""
    trouves, vus = [], set()
    for mot in re.findall(r"[a-z]+", texte_normalise):
        if mot in vus:
            continue
        connu = mot in DCI_CONNUES or _SUFFIXES_E.search(mot)
        if not connu:
            continue
        vus.add(mot)
        variantes = []
        if _SUFFIXES_E.search(mot):
            variantes.append(mot[:-1])
        variantes += DCI_SPECIAUX.get(mot, [])
        trouves.append((mot, variantes))
    return trouves
LEXIQUE = [
    
    (r"\bfemmes? enceintes?|\bgrossesse|\benceintes?\b|\btrimestre",
        ["pregnancy", "pregnant", "fetal", "trimester"]),
    (r"\ballaitement|\ballaiter|\blait maternel",
        ["breastfeeding", "breast-feeding", "lactation", "breast milk"]),
    (r"\bfertilite|\bfecondite", ["fertility"]),
    (r"\bnourrissons?|\bnouveau[ -]?nes?", ["infant", "neonate", "newborn"]),
    (r"\benfants?\b|\bpediatri", ["children", "paediatric", "pediatric"]),
    (r"\bpersonnes? agees?|\bsujets? ages?|\bpatients? ages?|\bgeriatri",
        ["elderly", "geriatric", "older patients"]),
    (r"\binsuffisance renale|\binsuffisants? renaux|\brein\b|\breins\b",
        ["renal impairment", "renal failure", "kidney"]),
    (r"\binsuffisance hepatique|\binsuffisants? hepatiques|\bfoie\b",
        ["hepatic impairment", "liver failure", "liver"]),
    (r"\binsuffisance cardiaque", ["heart failure", "cardiac failure"]),

    (r"\bposologie|\bdosages?\b|\bdoses?\b|\bcombien\b",
        ["dose", "dosage", "posology", "how to take"]),
    (r"\bdose (?:quotidienne|journaliere|maximale|max)|\bmaximale?\b|\bdepasser|\bexceder",
        ["maximum daily dose", "maximum dose", "not exceed", "should not exceed"]),
    (r"\bcontre[ -]?indi",
        ["contraindications", "contraindicated", "do not take"]),
    (r"\beffets? (?:indesirables?|secondaires?)|\bindesirables?\b|\btolerance\b",
        ["adverse reactions", "side effects", "undesirable effects"]),
    (r"\binteractions?\b|\bassocier\b|\bconcomitant|\ben meme temps|\bavec d autres medicaments",
        ["interactions", "drug interactions", "other medicines", "concomitant use"]),
    (r"\bsurdosage|\boverdose|\bintoxication", ["overdose", "overdosage"]),
    (r"\bmises? en garde|\bprecautions?\b|\bavertissements?", ["warnings", "precautions"]),
    
    (r"(?<!contre-)(?<!contre )(?<!contre)\bindications?\b|\bsert a\b|\bpour quoi\b",
        ["indications", "used for", "therapeutic indications"]),
    (r"\bconservation|\bconserver|\bstockage", ["storage", "store"]),
    (r"\bmode d administration|\bvoie orale|\bvoie intraveineuse",
        ["method of administration", "route of administration"]),
    (r"\bconduite\b|\bconduire\b|\bmachines?\b|\bsomnolence",
        ["driving", "machines", "drowsiness"]),
    (r"\bcomposition\b|\bexcipients?\b|\bsubstance active",
        ["composition", "excipients", "active substance"]),
    (r"\bdemi[ -]vie", ["half-life"]),
    (r"\bbiodisponibilite", ["bioavailability"]),

    (r"\bcomprimes?\b", ["tablet", "tablets"]),
    (r"\bgelules?\b", ["capsule", "capsules"]),
    (r"\bsirop\b|\bsuspension buvable", ["syrup", "oral suspension"]),
    (r"\binjectable|\bperfusion", ["injection", "infusion"]),

    (r"\bcardiovasculaires?\b|\bcardiaque|\bcoeur\b|\binfarctus|\bavc\b|\bthrombo",
        ["cardiovascular", "thrombotic events", "heart attack", "stroke"]),
    (r"\bdigestifs?\b|\bgastro[ -]?intestinal|\bulcere|\bestomac|\bhemorragie",
        ["gastrointestinal", "bleeding", "ulceration", "perforation", "stomach"]),
    (r"\bgraves?\b|\bsevere|\bmortel|\bfatal", ["serious", "severe", "fatal"]),
    (r"\bhepatotoxicite|\batteinte hepatique|\btoxicite hepatique",
        ["hepatotoxicity", "liver injury", "liver damage"]),
    (r"\btendon|\btendin|\brupture tendineuse", ["tendon", "tendinitis", "tendon rupture"]),
    (r"\ballergi|\bhypersensibilite|\banaphyla",
        ["allergy", "allergic", "hypersensitivity", "anaphylaxis"]),
    (r"\bhypertendus?\b|\bhypertension|\btension arterielle|\bhypotension",
        ["hypertension", "blood pressure"]),
    (r"\bdiabet", ["diabetes"]),
    (r"\balcool", ["alcohol"]),
    (r"\banticoagulant|\bwarfarine|\bsaignement", ["anticoagulant", "warfarin", "bleeding"]),
    (r"\bpotassium|\bhyperkaliemie", ["potassium", "hyperkalaemia", "hyperkalemia"]),

    (r"\binfection urinaire", ["urinary tract infection", "UTI"]),
    (r"\bantibiotiques?\b|\binfections?\b", ["antibiotic", "infection"]),
    (r"\banti[ -]inflammatoires?", ["anti-inflammatory", "NSAID"]),
    (r"\bantalgiques?\b|\bdouleurs?\b", ["pain", "analgesic"]),
    (r"\bfievre", ["fever"]),
]
_LEXIQUE = [(re.compile(m), t) for m, t in LEXIQUE]

_NOMENCLATURE = re.compile(
    r"\bnomenclature|\bnoms? commerciaux?|\bdci\b|\bdenomination commune"
    r"|\bformes? pharmaceutiques?|\bgeneriques?\b|\brupture (?:temporaire )?de stock"
)


def _norm(question: str) -> str:
    """normalize() + apostrophes remplacées par un espace AVANT (l'azithromycine -> l azithromycine)."""
    return normalize(re.sub(r"[’'`´]", " ", question))


def _concepts(texte: str) -> list[list[str]]:
    return [termes for motif, termes in _LEXIQUE if motif.search(texte)]


def expansion_anglaise(question: str, max_termes: int = 12) -> list[str]:
    """Termes anglais à AJOUTER à la question.

    Ordre : noms de médicaments (variante anglaise + copies de boost), puis termes
    thématiques. `max_termes` ne limite que les termes thématiques.
    """
    texte = _norm(question)
    if _NOMENCLATURE.search(texte):
        return []

    ajouts: list[str] = []
    for nom_fr, variantes in dci_dans(texte):
        ajouts += variantes
        ajouts += [nom_fr] * DCI_BOOST

    themes: list[str] = []
    for termes in _concepts(texte):
        themes += [t for t in termes if t not in themes]
    return ajouts + themes[:max_termes]

CACHE = ROOT / "data" / "processed" / "traductions_cache.json"
MODELE = "openai/gpt-oss-120b"
CONSIGNE = (
    "Translate the following French pharmaceutical question into English. "
    "Keep drug names, brand names, doses and numbers exactly as written. "
    "Use the vocabulary of drug leaflets and summaries of product characteristics "
    "(e.g. pregnancy, breast-feeding, maximum daily dose, contraindications, "
    "side effects). Output only the English question."
)

def traduction_lexique(question: str) -> str:
    """Mini-requête anglaise construite SANS LLM : médicaments + 1 terme par thème.
    Ex. « L'azithromycine peut-elle être prise pendant la grossesse ou l'allaitement ? »
        -> « azithromycin pregnancy breastfeeding »"""
    texte = _norm(question)
    mots = []
    for nom_fr, variantes in dci_dans(texte):
        mots.append(variantes[0] if variantes else nom_fr)
    mots += [termes[0] for termes in _concepts(texte)]
    return " ".join(dict.fromkeys(mots))


def traduire_en(question: str) -> str:
    """Question en anglais. Ordre : cache -> LLM Groq -> repli lexique (jamais vide
    si au moins un terme est reconnu)."""
    cache = {}
    if CACHE.is_file():
        try:
            cache = json.loads(CACHE.read_text(encoding="utf-8"))
        except ValueError:
            cache = {}
    if question in cache:
        return cache[question]

    cle = os.environ.get("GROQ_API_KEY")
    if not cle:
        print("   GROQ_API_KEY absente : repli sur le lexique")
        return traduction_lexique(question)
    try:
        from groq import Groq

        rep = Groq(api_key=cle).chat.completions.create(
            model=MODELE,
            messages=[{"role": "system", "content": CONSIGNE},
                      {"role": "user", "content": question}],
            temperature=0,
            max_completion_tokens=300,
        )
        texte = (rep.choices[0].message.content or "").strip()
    except Exception as erreur:  # réseau, limite de débit...
        print(f"   traduction indisponible ({erreur}) : repli sur le lexique")
        return traduction_lexique(question)

    if not texte:
        return traduction_lexique(question)
    cache[question] = texte
    CACHE.parent.mkdir(parents=True, exist_ok=True)
    CACHE.write_text(json.dumps(cache, ensure_ascii=False, indent=1), encoding="utf-8")
    return texte

_EN = set("the of and to is in for with you your are or if may not be this that from can by on as it have has will should do any".split())
_FR = set("le la les de des du et en pour avec vous votre est ou si peut ne pas etre cette que dans par sur au aux il elle ce qui sont ont doit".split())


def langue_texte(texte: str) -> str:
    mots = normalize(texte).split()
    en, fr = sum(m in _EN for m in mots), sum(m in _FR for m in mots)
    if en > fr * 1.3 and en >= 3:
        return "en"
    if fr > en * 1.3 and fr >= 3:
        return "fr"
    return "indetermine"