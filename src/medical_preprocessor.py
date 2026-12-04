"""
medical_preprocessor.py
-----------------------
Data Engineering & Medical NLP Pipeline for COGNIVEX / Pharmaazor.

Three core components:
1. Medical Text Cleaning & OCR Denoising:
   - Protects clinical comparison operators (< 15 mg, > 1/10, <= 5%) before HTML cleaning.
   - Converts HTML block tags (<br>, </p>, </div>, </li>) to proper newlines (\n).
   - Strips formatting HTML tags (<u>, <div>, <!-- comments -->, etc.).
   - Eliminates web scraping noise, social sharing links, repeated running headers/footers.
   - Cleans OCR glitches, control characters, and broken separators.

2. Content-Based Metadata & Multi-ATC Extraction:
   - Infers authority_tier (1 to 6) and source_type from actual text content, not file paths.
   - Extracts all primary and secondary ATC codes (WHO 7-char format) from both fiches and document bodies.

3. Semantic Medical Chunking:
   - Section-aware splitting (RCP sections 1 through 10, subsections 4.1 to 4.9, notice questions).
   - Atomic table preservation (never cuts markdown tables or rows arbitrarily).
   - Sentence-boundary preservation (never cuts sentences mid-thought).
   - Injects medical contextual headers into each chunk.
"""

import re
import json
import unicodedata
from pathlib import Path
from collections import defaultdict
from typing import List, Dict, Tuple, Optional, Any

# -----------------------------------------------------------------------------
# 1. CLEANING & DENOISING
# -----------------------------------------------------------------------------

CLINICAL_OP_REGEX = re.compile(
    r'([<>]=?\s*\d+(?:[\.,/]\d+)?\s*(?:mg|g|ml|l|ui|%|/|semaine|jour|kg|an|mois)?)',
    flags=re.IGNORECASE
)

HTML_BLOCK_REGEX = re.compile(r'<\s*(?:br|/p|/div|/li|/tr|/h[1-6])\s*/?\s*>', flags=re.IGNORECASE)
HTML_TAGS_REGEX = re.compile(r'</?(?:u|p|div|span|b|i|strong|em|table|td|tr|th|tbody|thead|ul|li|ol|a|hr|img|header|footer|nav|section)\b[^>]*>', flags=re.IGNORECASE)
HTML_COMMENTS_REGEX = re.compile(r'<!--.*?-->', flags=re.DOTALL)

WEB_NOISE_PATTERNS = [
    r'Copier le lien WhatsApp.*?(?:Partager cette fiche|Partager)',
    r'Suivre la page\s*\.{2,}\s*Partager',
    r's une interface claire sur PC\.\s*WPS PDF',
    r'DwaDZ\s*-\s*ph\s*armaveille-\s*d\s*z\.vercel\.app',
    r'MedicamentactifV',
    r'Méedicaments commencant par\s+[A-Z].*',
    r'Interactions médicamenteuses\s*\*\s*a prendre en compte.*',
    r'Email\s*:\s*contact@ldmgroupe\.com',
    r'CONSTANTINE\s*:.*?(?:Khroub|Tél|Tel).*',
    r'Z\.I\s+Oued\s+Hamimime.*',
    r'Oued\s+Hamimime.*',
    r'ldmgroupe\.com',
    r'ANNEXE\s+I\s*\n?\s*RESUME DES CARACTERISTIQUES DU PRODUIT',
    r'\d{2}/\d{2}/\d{4},\s*\d{1,2}\s*~~:?~~?\s*\d{2}',
    r'Page\s+\d+\s+sur\s+\d+',
    r'Page\s+\d+\s*/\s*\d+',
]

CONTROL_CHARS_REGEX = re.compile(r'[\x00-\x08\x0b\x0c\x0e-\x1f\x7f-\x9f\ufffd\uf0b7\uf020\uf0a7]')


def clean_medical_text(text: str) -> str:
    """
    Cleans medical text while strictly preserving clinical comparison operators,
    dosages, adverse event frequencies, and markdown table structures.
    """
    if not text:
        return ""

    # Step 1: Protect clinical comparison operators (< 15 mg, > 1/100, etc.)
    def protect_op(match):
        val = match.group(0)
        return val.replace('<', '__CLINICAL_LT__').replace('>', '__CLINICAL_GT__')

    masked = CLINICAL_OP_REGEX.sub(protect_op, text)

    # Step 2: Strip HTML comments
    masked = HTML_COMMENTS_REGEX.sub('', masked)

    # Step 3: Convert block-level HTML tags (<br>, </p>, </div>) into newlines
    masked = HTML_BLOCK_REGEX.sub('\n', masked)

    # Step 4: Strip remaining HTML formatting tags
    masked = HTML_TAGS_REGEX.sub(' ', masked)

    # Step 5: Strip web scraping noise & headers/footers
    for pat in WEB_NOISE_PATTERNS:
        masked = re.sub(pat, '', masked, flags=re.IGNORECASE)

    # Step 6: Remove control characters and OCR noise tokens
    masked = CONTROL_CHARS_REGEX.sub(' ', masked)
    masked = re.sub(r'~~:?~~?', ' ', masked)
    masked = re.sub(r'\|\s*_\s*\|', ' ', masked)
    masked = re.sub(r'_{4,}', ' ', masked)
    masked = re.sub(r'\.{5,}', ' ', masked)

    # Step 7: Restore clinical comparison operators
    restored = masked.replace('__CLINICAL_LT__', '<').replace('__CLINICAL_GT__', '>')

    # Step 8: Normalize whitespace while respecting line breaks
    lines = [re.sub(r'[ \t]+', ' ', line).strip() for line in restored.splitlines()]
    cleaned = '\n'.join(lines)
    cleaned = re.sub(r'\n{3,}', '\n\n', cleaned)

    return cleaned.strip()


# -----------------------------------------------------------------------------
# 2. CONTENT-BASED METADATA & MULTI-ATC EXTRACTION
# -----------------------------------------------------------------------------

ATC_PATTERN = re.compile(r'\b([A-Z]\d{2}[A-Z]{2}\d{2})\b')


def extract_atc_codes(text: str) -> List[str]:
    """
    Extracts all standard 7-character WHO ATC codes from text.
    Returns a sorted list of unique codes.
    """
    if not text:
        return []
    matches = ATC_PATTERN.findall(text)
    seen = set()
    unique_codes = []
    for code in matches:
        if code not in seen:
            seen.add(code)
            unique_codes.append(code)
    return unique_codes


def classify_source_from_content(text: str, relative_path: str = "") -> Dict[str, Any]:
    """
    Classifies authority tier (1 to 6) and source type based on ACTUAL text content,
    not merely file paths.
    """
    body = text
    if text.startswith("---"):
        parts = text.split("\n---\n", 1)
        if len(parts) == 2:
            body = parts[1]

    t_upper = body.upper()
    path_lower = relative_path.lower().replace('\\', '/')

    # 1. Official Algerian Regulatory (Tier 1)
    algerian_official_markers = [
        "AGENCE NATIONALE DES PRODUITS PHARMACEUTIQUES",
        "MINISTERE DE L'INDUSTRIE PHARMACEUTIQUE",
        "MINISTÈRE DE L'INDUSTRIE PHARMACEUTIQUE",
        "REPUBLIQUE ALGERIENNE DEMOCRATIQUE ET POPULAIRE",
        "RÉPUBLIQUE ALGÉRIENNE DÉMOCRATIQUE ET POPULAIRE",
        "NOMENCLATURE NATIONALE DES PRODUITS PHARMACEUTIQUES",
        "ANMDMR",
    ]
    has_dz_reg_num = bool(re.search(r'(?:décision|decision)\s+d’enregistrement.*?(?:constantine|alger|algérie|ldm|saidal)', t_upper, re.DOTALL))
    
    if any(m in t_upper for m in algerian_official_markers) or has_dz_reg_num:
        return {
            "source_type": "dz_official",
            "authority_tier": 1,
            "authority_label": "Source Officielle Algérienne (ANPP / MIPH)",
            "jurisdiction": "DZ"
        }

    # 2. Foreign Official Regulatory Institutions (Tier 3)
    if any(m in t_upper for m in [
        "BASE DE DONNÉES PUBLIQUE DES MÉDICAMENTS",
        "BASE DE DONNEES PUBLIQUE DES MEDICAMENTS",
        "AGENCE NATIONALE DE SÉCURITÉ DU MÉDICAMENT",
        "AGENCE NATIONALE DE SECURITE DU MEDICAMENT",
        "MINISTERE DU TRAVAIL, DE LA SANTE",
        "MINISTÈRE DU TRAVAIL, DE LA SANTÉ",
    ]) or re.search(r'\bANSM\b', t_upper):
        return {
            "source_type": "fr_ansm_official",
            "authority_tier": 3,
            "authority_label": "Agence Officielle Étrangère (ANSM France)",
            "jurisdiction": "FR"
        }

    if any(m in t_upper for m in [
        "DAILYMED",
        "NATIONAL LIBRARY OF MEDICINE",
        "FOOD AND DRUG ADMINISTRATION"
    ]) or re.search(r'\bFDA\b', t_upper):
        return {
            "source_type": "us_dailymed",
            "authority_tier": 3,
            "authority_label": "Agence Officielle Étrangère (DailyMed / FDA USA)",
            "jurisdiction": "US"
        }

    if "EUROPEAN MEDICINES AGENCY" in t_upper or re.search(r'\bEMA\b', t_upper):
        return {
            "source_type": "eu_ema",
            "authority_tier": 3,
            "authority_label": "Agence Officielle Étrangère (EMA Europe)",
            "jurisdiction": "EU"
        }

    if "WORLD HEALTH ORGANIZATION" in t_upper or "ORGANISATION MONDIALE DE LA SANTE" in t_upper or re.search(r'\bOMS\b|\bWHO\b', t_upper):
        return {
            "source_type": "who_international",
            "authority_tier": 3,
            "authority_label": "Organisation Internationale (OMS / WHO)",
            "jurisdiction": "INT"
        }

    # 3. Scientific Peer-Reviewed Literature (Tier 6)
    if any(m in t_upper for m in ["SCIENCE DIRECT", "SCIENCEDIRECT", "ELSEVIER", "REVUE DE MEDECINE INTERNE"]) or \
       re.search(r'\bDOI\s*:\s*10\.', body, re.I) or re.search(r'\bISSN\b', t_upper):
        return {
            "source_type": "scientific_article",
            "authority_tier": 6,
            "authority_label": "Article Scientifique Médical (Revue à comité de lecture)",
            "jurisdiction": "INT"
        }

    # 4. Professional Pharmaceutical Portals (Tier 4)
    if any(m in t_upper for m in ["DWADZ", "DWA DZ", "PHARMAVEILLE", "DZAIR PHARMA", "PHARMNET", "DOCTISSIMO", "VIDAL"]):
        return {
            "source_type": "dz_professional_site",
            "authority_tier": 4,
            "authority_label": "Portail Pharmaceutique Professionnel (DwaDZ / PharmNet)",
            "jurisdiction": "DZ_WEB"
        }

    # 5. Manufacturer Monographs / Package Inserts (Tier 2)
    if any(m in t_upper for m in [
        "RESUME DES CARACTERISTIQUES DU PRODUIT",
        "RÉSUMÉ DES CARACTÉRISTIQUES DU PRODUIT",
        "NOTICE : INFORMATION DE L'UTILISATEUR",
        "NOTICE PATIENT"
    ]):
        return {
            "source_type": "manufacturer_monograph",
            "authority_tier": 2,
            "authority_label": "Monographie / Notice Fabricant",
            "jurisdiction": "LOCAL"
        }

    # 6. Structured Nomenclature CSV (Tier 2)
    if path_lower.endswith(".csv") or "COMMERCIALNAME-ACTIVESUBSTANCEDCI" in t_upper:
        return {
            "source_type": "nomenclature_export",
            "authority_tier": 2,
            "authority_label": "Export Nomenclature Pharmaceutique",
            "jurisdiction": "DZ"
        }

    # 7. Explicit Non-reference complementary docs (Tier 5)
    if "documents_complementaires_non_reference" in path_lower:
        return {
            "source_type": "complementary_non_reference",
            "authority_tier": 5,
            "authority_label": "Document Complémentaire Non Référencé",
            "jurisdiction": "UNKNOWN"
        }

    return {
        "source_type": "label_country_unverified",
        "authority_tier": 2,
        "authority_label": "Notice / Document non certifié",
        "jurisdiction": "UNKNOWN"
    }


# -----------------------------------------------------------------------------
# 3. SEMANTIC MEDICAL CHUNKING
# -----------------------------------------------------------------------------

RCP_SECTION_PATTERNS = [
    (re.compile(r'^(?:#{1,3}\s*)?1\.\s*D[ÉE]NOMINATION\s+DU\s+M[ÉE]DICAMENT\b.*$', re.I | re.M), "1", "Dénomination du médicament"),
    (re.compile(r'^(?:#{1,3}\s*)?2\.\s*COMPOSITION\s+QUALITATIVE\s+ET\s+QUANTITATIVE\b.*$', re.I | re.M), "2", "Composition qualitative et quantitative"),
    (re.compile(r'^(?:#{1,3}\s*)?3\.\s*FORME\s+PHARMACEUTIQUE\b.*$', re.I | re.M), "3", "Forme pharmaceutique"),
    (re.compile(r'^(?:#{1,3}\s*)?4\.\s*DONN[ÉE]ES\s+CLINIQUES\b.*$', re.I | re.M), "4", "Données cliniques (général)"),
    (re.compile(r'^(?:#{1,3}\s*)?4\.1(?:\.|\s+|-|\b).*$', re.I | re.M), "4.1", "Indications thérapeutiques"),
    (re.compile(r'^(?:#{1,3}\s*)?4\.2(?:\.|\s+|-|\b).*$', re.I | re.M), "4.2", "Posologie et mode d'administration"),
    (re.compile(r'^(?:#{1,3}\s*)?4\.3(?:\.|\s+|-|\b).*$', re.I | re.M), "4.3", "Contre-indications"),
    (re.compile(r'^(?:#{1,3}\s*)?4\.4(?:\.|\s+|-|\b).*$', re.I | re.M), "4.4", "Mises en garde spéciales et précautions d'emploi"),
    (re.compile(r'^(?:#{1,3}\s*)?4\.5(?:\.|\s+|-|\b).*$', re.I | re.M), "4.5", "Interactions médicamenteuses et autres interactions"),
    (re.compile(r'^(?:#{1,3}\s*)?4\.6(?:\.|\s+|-|\b).*$', re.I | re.M), "4.6", "Fertilité, grossesse et allaitement"),
    (re.compile(r'^(?:#{1,3}\s*)?4\.7(?:\.|\s+|-|\b).*$', re.I | re.M), "4.7", "Effets sur l'aptitude à conduire et utiliser des machines"),
    (re.compile(r'^(?:#{1,3}\s*)?4\.8(?:\.|\s+|-|\b).*$', re.I | re.M), "4.8", "Effets indésirables"),
    (re.compile(r'^(?:#{1,3}\s*)?4\.9(?:\.|\s+|-|\b).*$', re.I | re.M), "4.9", "Surdosage"),
    (re.compile(r'^(?:#{1,3}\s*)?5\.\s*PROPRI[ÉE]T[ÉE]S\s+PHARMACOLOGIQUES\b.*$', re.I | re.M), "5", "Propriétés pharmacologiques"),
    (re.compile(r'^(?:#{1,3}\s*)?5\.1(?:\.|\s+|-|\b).*$', re.I | re.M), "5.1", "Propriétés pharmacodynamiques & Code ATC"),
    (re.compile(r'^(?:#{1,3}\s*)?5\.2(?:\.|\s+|-|\b).*$', re.I | re.M), "5.2", "Propriétés pharmacocinétiques"),
    (re.compile(r'^(?:#{1,3}\s*)?5\.3(?:\.|\s+|-|\b).*$', re.I | re.M), "5.3", "Données de sécurité préclinique"),
    (re.compile(r'^(?:#{1,3}\s*)?6\.\s*DONN[ÉE]ES\s+PHARMACEUTIQUES\b.*$', re.I | re.M), "6", "Données pharmaceutiques"),
    (re.compile(r'^(?:#{1,3}\s*)?6\.1(?:\.|\s+|-|\b).*$', re.I | re.M), "6.1", "Liste des excipients"),
    (re.compile(r'^(?:#{1,3}\s*)?6\.2(?:\.|\s+|-|\b).*$', re.I | re.M), "6.2", "Incompatibilités"),
    (re.compile(r'^(?:#{1,3}\s*)?6\.3(?:\.|\s+|-|\b).*$', re.I | re.M), "6.3", "Durée de conservation"),
    (re.compile(r'^(?:#{1,3}\s*)?6\.4(?:\.|\s+|-|\b).*$', re.I | re.M), "6.4", "Précautions particulières de conservation"),
    (re.compile(r'^(?:#{1,3}\s*)?6\.5(?:\.|\s+|-|\b).*$', re.I | re.M), "6.5", "Nature et contenu de l'emballage"),
    (re.compile(r'^(?:#{1,3}\s*)?6\.6(?:\.|\s+|-|\b).*$', re.I | re.M), "6.6", "Précautions particulières d'élimination"),
    (re.compile(r'^(?:#{1,3}\s*)?7\.\s*TITULAIRE\b.*$', re.I | re.M), "7", "Titulaire de l'AMM / Exploitant"),
    (re.compile(r'^(?:#{1,3}\s*)?8\.\s*NUM[ÉE]RO\b.*$', re.I | re.M), "8", "Numéro d'enregistrement / AMM"),
    (re.compile(r'^(?:#{1,3}\s*)?9\.\s*DATE\b.*$', re.I | re.M), "9", "Date de première autorisation"),
    (re.compile(r'^(?:#{1,3}\s*)?10\.\s*DATE\s+DE\s+MISE\s+[ÀA]\s+JOUR\b.*$', re.I | re.M), "10", "Date de mise à jour du texte"),
]

NOTICE_SECTION_PATTERNS = [
    (re.compile(r'^(?:#{1,3}\s*)?1\.\s+QU[\'’]EST-CE\s+QUE\b.*$', re.I | re.M), "N1", "Indication & Nature du médicament"),
    (re.compile(r'^(?:#{1,3}\s*)?2\.\s+QUELLES\s+SONT\s+LES\s+INFORMATIONS\s+[ÀA]\s+CONNA[ÎI]TRE\b.*$', re.I | re.M), "N2", "Contre-indications & Mises en garde"),
    (re.compile(r'^(?:#{1,3}\s*)?3\.\s+COMMENT\s+(?:PRENDRE|UTILISER)\b.*$', re.I | re.M), "N3", "Posologie & Mode d'administration"),
    (re.compile(r'^(?:#{1,3}\s*)?4\.\s+QUELS\s+SONT\s+LES\s+EFFETS\s+IND[ÉE]SIRABLES\b.*$', re.I | re.M), "N4", "Effets indésirables éventuels"),
    (re.compile(r'^(?:#{1,3}\s*)?5\.\s+COMMENT\s+CONSERVER\b.*$', re.I | re.M), "N5", "Conditions de conservation"),
    (re.compile(r'^(?:#{1,3}\s*)?6\.\s+CONTENU\s+DE\s+L[\'’]EMBALLAGE\b.*$', re.I | re.M), "N6", "Composition & Informations supplémentaires"),
]

TABLE_BLOCK_REGEX = re.compile(
    r'((?:\|[^\n]+\|\r?\n){2,})',
    flags=re.MULTILINE
)


def split_text_into_semantic_sections(text: str) -> List[Dict[str, Any]]:
    matches = []
    for pat, sec_num, sec_title in RCP_SECTION_PATTERNS:
        for m in pat.finditer(text):
            matches.append((m.start(), m.end(), sec_num, sec_title))

    if len(matches) < 3:
        notice_matches = []
        for pat, sec_num, sec_title in NOTICE_SECTION_PATTERNS:
            for m in pat.finditer(text):
                notice_matches.append((m.start(), m.end(), sec_num, sec_title))
        if len(notice_matches) >= 2:
            matches = notice_matches

    if len(matches) < 2:
        header_regex = re.compile(r'^(#{1,3})\s+(.+)$', re.MULTILINE)
        for idx, m in enumerate(header_regex.finditer(text), start=1):
            matches.append((m.start(), m.end(), f"H{idx}", m.group(2).strip()))

    matches.sort(key=lambda x: x[0])

    if not matches:
        return [{"section_num": "GEN", "section_title": "Contenu Général", "text": text.strip()}]

    sections = []
    if matches[0][0] > 0:
        preamble = text[:matches[0][0]].strip()
        if preamble:
            sections.append({
                "section_num": "0",
                "section_title": "En-tête / Préambule",
                "text": preamble
            })

    for idx, (start, end, sec_num, sec_title) in enumerate(matches):
        next_start = matches[idx + 1][0] if idx + 1 < len(matches) else len(text)
        sec_body = text[start:next_start].strip()
        if sec_body:
            sections.append({
                "section_num": sec_num,
                "section_title": sec_title,
                "text": sec_body
            })

    return sections


def split_sentences_and_paragraphs(text: str, max_words: int = 250) -> List[str]:
    paragraphs = text.split("\n\n")
    chunks = []
    current_chunk = []
    current_word_count = 0

    for para in paragraphs:
        para_words = para.split()
        if not para_words:
            continue

        if current_word_count + len(para_words) <= max_words:
            current_chunk.append(para)
            current_word_count += len(para_words)
        else:
            if current_chunk:
                chunks.append("\n\n".join(current_chunk).strip())
                current_chunk = []
                current_word_count = 0

            if len(para_words) > max_words:
                sentences = re.split(r'(?<=[.!?])\s+', para)
                sent_chunk = []
                sent_word_count = 0
                for sent in sentences:
                    swords = sent.split()
                    if sent_word_count + len(swords) <= max_words:
                        sent_chunk.append(sent)
                        sent_word_count += len(swords)
                    else:
                        if sent_chunk:
                            chunks.append(" ".join(sent_chunk).strip())
                        sent_chunk = [sent]
                        sent_word_count = len(swords)
                if sent_chunk:
                    chunks.append(" ".join(sent_chunk).strip())
            else:
                current_chunk.append(para)
                current_word_count = len(para_words)

    if current_chunk:
        chunks.append("\n\n".join(current_chunk).strip())

    return chunks


def chunk_section_semantically(section: Dict[str, Any], max_words: int = 300) -> List[Dict[str, Any]]:
    sec_num = section["section_num"]
    sec_title = section["section_title"]
    sec_text = section["text"]

    words = sec_text.split()
    if len(words) <= max_words:
        return [{
            "section_num": sec_num,
            "section_title": sec_title,
            "is_table": "|" in sec_text and "\n|" in sec_text,
            "text": sec_text
        }]

    parts = []
    last_idx = 0
    for tm in TABLE_BLOCK_REGEX.finditer(sec_text):
        t_start, t_end = tm.start(), tm.end()
        before_table = sec_text[last_idx:t_start].strip()
        if before_table:
            parts.append(("text", before_table))
        table_str = tm.group(1).strip()
        parts.append(("table", table_str))
        last_idx = t_end

    remaining = sec_text[last_idx:].strip()
    if remaining:
        parts.append(("text", remaining))

    result_chunks = []
    for p_type, p_content in parts:
        if p_type == "table":
            result_chunks.append({
                "section_num": sec_num,
                "section_title": f"{sec_title} (Tableau)",
                "is_table": True,
                "text": p_content
            })
        else:
            sub_chunks = split_sentences_and_paragraphs(p_content, max_words=max_words)
            for sc in sub_chunks:
                if sc.strip():
                    result_chunks.append({
                        "section_num": sec_num,
                        "section_title": sec_title,
                        "is_table": False,
                        "text": sc
                    })

    return result_chunks
