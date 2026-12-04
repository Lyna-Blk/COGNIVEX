from src.medical_preprocessor import (
    clean_medical_text, 
    classify_source_from_content, 
    extract_atc_codes, 
    split_text_into_semantic_sections,
    chunk_section_semantically
)

# Test 1: Aspirine Cardio
with open('data/processed_corpus/acide-acetylsalicylique/aspirine-cardio/RCP_ASPIRINE-Cardio_100mg.md', 'r', encoding='utf-8') as f:
    asp_raw = f.read()

asp_clean = clean_medical_text(asp_raw)
asp_meta = classify_source_from_content(asp_clean, 'acide-acetylsalicylique/aspirine-cardio/RCP_ASPIRINE-Cardio_100mg.pdf')
asp_atc = extract_atc_codes(asp_clean)
asp_sections = split_text_into_semantic_sections(asp_clean)

print('=== TEST 1: ASPIRINE CARDIO ===')
print('Authority meta:', asp_meta)
print('ATC codes found in text:', asp_atc)
print('Sections detected:', len(asp_sections))
for s in asp_sections[:6]:
    num = s['section_num']
    title = s['section_title']
    wc = len(s['text'].split())
    print(f"  Section {num}: {title} ({wc} words)")

# Test 2: Amlodipine source-amdolipine rcp.md
with open('data/processed_corpus/amlodipine/source-amdolipine rcp.md', 'r', encoding='utf-8') as f:
    amlo_raw = f.read()

amlo_clean = clean_medical_text(amlo_raw)
amlo_meta = classify_source_from_content(amlo_clean, 'amlodipine/source-amdolipine rcp.pdf')
amlo_atc = extract_atc_codes(amlo_clean)
amlo_sections = split_text_into_semantic_sections(amlo_clean)

print('\n=== TEST 2: AMLODIPINE SOURCE-AMDOLIPINE RCP ===')
print('Authority meta:', amlo_meta)
print('ATC codes found in text:', amlo_atc)
print('Sections detected:', len(amlo_sections))
for s in amlo_sections[:6]:
    num = s['section_num']
    title = s['section_title']
    wc = len(s['text'].split())
    print(f"  Section {num}: {title} ({wc} words)")
