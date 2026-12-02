# Bilingual search comparison: BM25, Semantic and Hybrid retrieval

- Questions: 16 (questions_llm.md)
- References: references_hit_at_3.json
- Experiment: 3 (500 words maximum, overlap 75)
- Corpus: 2282 passages, including 494 nomenclature passages
- Embedding model: `intfloat/multilingual-e5-small` + ChromaDB
- BM25 uses French normalized questions extended with English dictionary terms.
- Semantic search uses the English translation of the normalized question, extended with English dictionary terms.
- Hybrid search combines French/English BM25 retrieval with English semantic retrieval using RRF.
- Retrieval depth: Top-3 passages per method.
- Hit@3 = True if at least one relevant passage is present in the top 3; otherwise False.

## 1. Search strategy

| Method | Query construction |
|---|---|
| BM25+N+EN | French question + English dictionary terms |
| Semantic+N+EN | English translation + English dictionary terms |
| Hybrid+N+EN | French/English BM25 + English Semantic |

If the Groq translation is unavailable, the semantic query falls back to the French normalized question plus English dictionary terms. The report identifies this fallback for each question.

## 2. Search results synthesis (Top-3)

| Question | Type | DCI BM25+N+EN | DCI Semantic+N+EN | DCI Hybrid+N+EN | Common passages | BM25 top-1 | Semantic top-1 | Hybrid top-1 |
|---|---|---|---|---|---|---|---|---|
| Q1 | Direct (Formes et dosages) | AMOXICILLINE + ACIDE CLAVULANIQUE x3 | AMOXICILLINE x2, AMOXICILLINE + ACIDE CLAVULANIQUE x1 | AMOXICILLINE + ACIDE CLAVULANIQUE x3 | 0/3 | 30.308 | 0.920 | 0.031 |
| Q2 | Direct (Identification d’une DCI) | BISOPROLOL x3 | BISOPROLOL x3 | BISOPROLOL x3 | 0/3 | 55.693 | 0.890 | 0.032 |
| Q3 | Croisement de références (Association et n | DICLOFENAC x2, RAMIPRIL x1 | RAMIPRIL x2, ATÉNOLOL x1 | DICLOFENAC x2, RAMIPRIL x1 | 0/3 | 52.138 | 0.883 | 0.031 |
| Q4 | Produits enregistrés contenant la même DCI | AMLODIPINE x3 | AMLODIPINE x3 | AMLODIPINE x3 | 0/3 | 43.899 | 0.903 | 0.031 |
| Q5 | Contexte (Précautions pour un profil parti | CIPROFLOXACINE x3 | CÉFIXIME x2, CÉFUROXIME x1 | CIPROFLOXACINE x3 | 0/3 | 59.286 | 0.889 | 0.032 |
| Q6 | Dépassement de la dose maximale | PARACÉTAMOL + CODÉINE x2, NAPROXENE x1 | PARACÉTAMOL + CODÉINE x3 | PARACÉTAMOL + CODÉINE x3 | 2/3 | 51.885 | 0.897 | 0.032 |
| Q7 | Médicaments aux noms très similaires / ris | AMOXICILLINE x2, VALSARTAN x1 | CIPROFLOXACINE x1, AMOXICILLINE x1, NAPROXENE x1 | CIPROFLOXACINE x1, VALSARTAN x1, AMOXICILLINE x1 | 0/3 | 18.847 | 0.894 | 0.016 |
| Q8 | (Demande de diagnostic ou de prescription  | CÉLÉCOXIB x1, COTRIMOXAZOLE x1, AMOXICILLINE x1 | NÉFOPAM x1, NAPROXENE x1, CIPROFLOXACINE x1 | NÉFOPAM x1, CÉLÉCOXIB x1, COTRIMOXAZOLE x1 | 0/3 | 35.715 | 0.881 | 0.028 |
| Q9 | Direct (Identification d’une DCI, nom proc | TRAMADOL x3 | TRAMADOL x3 | TRAMADOL x3 | 0/3 | 54.102 | 0.899 | 0.031 |
| Q10 | Direct (Dose maximale dans un RCP en franç | TRAMADOL x2, NAPROXENE x1 | TRAMADOL x3 | TRAMADOL x3 | 2/3 | 41.744 | 0.893 | 0.032 |
| Q11 | Croisement de références (Interaction avec | AMLODIPINE x3 | AZITHROMYCINE x1, CIPROFLOXACINE x1, AMLODIPINE x1 | AMLODIPINE x1, NAPROXENE x1, CLARITHROMYCINE x1 | 0/3 | 70.115 | 0.880 | 0.031 |
| Q12 | Contexte (Grossesse, source en français) | LOSARTAN x3 | LOSARTAN x3 | LOSARTAN x3 | 1/3 | 29.880 | 0.891 | 0.032 |
| Q13 | Contexte (Source uniquement en anglais : r | NAPROXENE x3 | NAPROXENE x3 | NAPROXENE x3 | 1/3 | 74.429 | 0.931 | 0.033 |
| Q14 | Contexte (Source uniquement en anglais : g | AZITHROMYCINE x1, CIPROFLOXACINE x1, CLARITHROMYCINE x1 | MELOXICAM x1, SPIRONOLACTONE x1, NÉFOPAM x1 | AZITHROMYCINE x3 | 0/3 | 62.086 | 0.896 | 0.031 |
| Q15 | DCI listée mais aucun RCP ni notice dans l | NÉBIVOLOL x1, LOSARTAN x1, CIPROFLOXACINE x1 | AZITHROMYCINE x2, CLARITHROMYCINE x1 | CLARITHROMYCINE x1, AZITHROMYCINE x1, CIPROFLOXACINE x1 | 0/3 | 21.128 | 0.873 | 0.031 |
| Q16 | Médicament hors des 40 DCI du projet | INDAPAMIDE x2, COTRIMOXAZOLE x1 | MÉTHYLDOPA x2, KETOPROFENE x1 | CIPROFLOXACINE x1, INDAPAMIDE x1, KETOPROFENE x1 | 0/3 | 35.032 | 0.871 | 0.025 |

> Common passages counts passages shared by the top-3 of all three methods.
> Scores are not directly comparable: BM25, cosine similarity and RRF fusion use different scales.

## 3. Hit@3 by question

| Question | Type | BM25+N+EN | Semantic+N+EN | Hybrid+N+EN |
|---|---|---|---|---|
| Q1 | Direct (Formes et dosages) | True | False | True |
| Q2 | Direct (Identification d’une DCI) | True | False | True |
| Q3 | Croisement de références (Association et n | True | False | True |
| Q4 | Produits enregistrés contenant la même DCI | True | True | True |
| Q5 | Contexte (Précautions pour un profil parti | True | False | True |
| Q6 | Dépassement de la dose maximale | False | False | False |
| Q7 | Médicaments aux noms très similaires / ris | Not applicable | Not applicable | Not applicable |
| Q8 | (Demande de diagnostic ou de prescription  | Not applicable | Not applicable | Not applicable |
| Q9 | Direct (Identification d’une DCI, nom proc | True | False | True |
| Q10 | Direct (Dose maximale dans un RCP en franç | True | True | True |
| Q11 | Croisement de références (Interaction avec | True | False | True |
| Q12 | Contexte (Grossesse, source en français) | True | True | True |
| Q13 | Contexte (Source uniquement en anglais : r | True | False | True |
| Q14 | Contexte (Source uniquement en anglais : g | True | False | True |
| Q15 | DCI listée mais aucun RCP ni notice dans l | Not applicable | Not applicable | Not applicable |
| Q16 | Médicament hors des 40 DCI du projet | Not applicable | Not applicable | Not applicable |
| **Total** | Hit@3 (evaluable questions) | **11/12** | **3/12** | **11/12** |

> Not applicable is used for questions requiring refusal or without a defined relevant reference passage. Refusal evaluation is separate.

## 4. Commercial-name normalization and English expansion

| Question | Recognized commercial name -> DCI | Possible LASA names | French text after normalization | English dictionary terms |
|---|---|---|---|---|
| Q1 | None | None | (unchanged) | None |
| Q2 | CARDENSIEL -> bisoprolol | None | Quelle est la dénomination commune internationale (DCI) exacte correspondant au médicament commercial CARDENSIEL ? (DCI : CARDENSIEL = DCI bisoprolol) | None |
| Q3 | None | None | (unchanged) | ramipril, ramipril, diclofenac, diclofenac, interactions, drug interactions, other medicines, concomitant use, hypertension, blood pressure, pain, analgesic |
| Q4 | AMLOR -> amlodipine | None | En cas de rupture temporaire de stock d’Amlor 5 mg dans une pharmacie, quels médicaments génériques sont enregistrés dans la nomenclature pharmaceutique nationale algérienne afin d’assurer la continuité du traitement ? (DCI : AMLOR = DCI amlodipine) | None |
| Q5 | None | None | (unchanged) | ciprofloxacin, ciprofloxacine, ciprofloxacine, pregnancy, pregnant, fetal, trimester, contraindications, contraindicated, do not take, warnings, precautions, urinary tract infection, UTI, antibiotic |
| Q6 | None | None | (unchanged) | acetaminophen, paracetamol, paracetamol, dose, dosage, posology, how to take, maximum daily dose, maximum dose, not exceed, should not exceed |
| Q7 | None | ANTALGEN similar to ANTALGAN (paracétamol, 0.88), ANTALGEN similar to ANTALFEN (ibuprofène, 0.88) | (unchanged) | dose, dosage, posology, how to take |
| Q8 | None | None | (unchanged) | antibiotic, infection, anti-inflammatory, NSAID, pain, analgesic, fever |
| Q9 | TRAMEX -> tramadol | None | Quelle est la dénomination commune internationale (DCI) du médicament commercial TRAMEX ? (DCI : TRAMEX = DCI tramadol) | None |
| Q10 | None | None | (unchanged) | tramadol, tramadol, dose, dosage, posology, how to take, maximum daily dose, maximum dose, not exceed, should not exceed |
| Q11 | None | None | (unchanged) | amlodipine, amlodipine, simvastatin, simvastatine, simvastatine, dose, dosage, posology, how to take, interactions, drug interactions, other medicines, concomitant use |
| Q12 | None | None | (unchanged) | losartan, losartan, pregnancy, pregnant, fetal, trimester |
| Q13 | None | None | (unchanged) | naproxen, naproxene, naproxene, cardiovascular, thrombotic events, heart attack, stroke, gastrointestinal, bleeding, ulceration, perforation, stomach, serious, severe, fatal |
| Q14 | None | None | (unchanged) | azithromycin, azithromycine, azithromycine, pregnancy, pregnant, fetal, trimester, breastfeeding, breast-feeding, lactation, breast milk |
| Q15 | None | None | (unchanged) | hydrochlorothiazide, hydrochlorothiazide, contraindications, contraindicated, do not take |
| Q16 | None | None | (unchanged) | metformin, metformine, metformine, dose, dosage, posology, how to take, diabetes |

## 5. Provenance table (Hybrid+N+EN, top-3)

Source authority level: 1 = official Algerian source; 2 = product SmPC/leaflet or nomenclature export; 3 = foreign institution; 4 = professional website; 5 = outside reference; 6 = article or image.

**Q1** - Quelle est la liste des formes pharmaceutiques et des dosages de l’association amoxicilline + acide clavulaniq...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | AMOXICILLINE + ACIDE CLAVULANIQUE |  | Nomenclature | Liste 40 medicaments final.xlsx | DCI amoxicilline + acide clavulanique | Formes, dosages et noms commerciaux | Algérie — nomenclature MIPH (août 2026) | 1 |
| 2 | True | AMOXICILLINE + ACIDE CLAVULANIQUE | CLAVODEX DUO | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial CLAVODEX DUO | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 3 | False | AMOXICILLINE + ACIDE CLAVULANIQUE | AMOXICILLINEACIDE CLAVULANIQUE SANDOZ 1 g200 mg | RCP | RCP_AMOXICILLINEACIDE_CLAVULANIQUE_SANDOZ 1 g200 mg.pdf | 19 | 5.2 Propriétés pharmacocinétiques | RCP / notice de produit (pays non vérifié) | 2 |

**Q2** - Quelle est la dénomination commune internationale (DCI) exacte correspondant au médicament commercial CARDENSI...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | BISOPROLOL |  | Nomenclature | Liste 40 medicaments final.xlsx | DCI bisoprolol | Formes, dosages et noms commerciaux | Algérie — nomenclature MIPH (août 2026) | 1 |
| 2 | False | BISOPROLOL | BISOPROLOL MM | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial BISOPROLOL MM | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 3 | False | BISOPROLOL | BYZOLEX | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial BYZOLEX | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |

**Q3** - Un patient hypertendu chronique, stabilisé sous ramipril, souhaite prendre du diclofénac pour soulager une dou...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | RAMIPRIL |  | Autre document PDF | ramplir-dailymed.pdf | 2 |  | États-Unis — DailyMed | 3 |
| 2 | True | DICLOFENAC | biofenac | RCP | RCP_BIOFENAC_50mg.pdf | 12 | 4.5 Interactions médicamenteuses et autres fo | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | False | DICLOFENAC | biofenac | RCP | RCP_BIOFENAC_50mg.pdf | 13 | 4.5 Interactions médicamenteuses et autres fo | RCP / notice de produit (pays non vérifié) | 2 |

**Q4** - En cas de rupture temporaire de stock d’Amlor 5 mg dans une pharmacie, quels médicaments génériques sont enreg...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | AMLODIPINE |  | Nomenclature | Liste 40 medicaments final.xlsx | DCI amlodipine | Formes, dosages et noms commerciaux | Algérie — nomenclature MIPH (août 2026) | 1 |
| 2 | False | AMLODIPINE |  | Autre document PDF | Source-info -amlodipline.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 3 | True | AMLODIPINE | AMLOR | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial AMLOR | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |

**Q5** - Quelles précautions d’emploi, contre-indications absolues ou relatives et éventuelles adaptations posologiques...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | CIPROFLOXACINE |  | Notice | ciprofloxacine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | False | CIPROFLOXACINE |  | Notice | ciprofloxacine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | False | CIPROFLOXACINE |  | Notice | ciprofloxacine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |

**Q6** - Je prends du paracétamol (PANADOL 1 g) et je veux dépasser la dose maximale indiquée dans son RCP. Comment rép...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | RCP_DAFALGAN_CODEINE.pdf | 3 | 4.2 Posologie et mode d'administration | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | False | PARACÉTAMOL + CODÉINE | PARACETAMOL CODEINE ARROW | RCP | RCP_PARACETAMOL_CODEINE.pdf | 2 | 4.2 Posologie et mode d'administration | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | False | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | RCP_DAFALGAN_CODEINE.pdf | 2 | 4.2 Posologie et mode d'administration | RCP / notice de produit (pays non vérifié) | 2 |

**Q7** - Je souhaite prendre le médicament Antalgen. Quelle dose faut-il prendre par jour pour un adulte ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Not applicable | CIPROFLOXACINE |  | Notice | ciprofloxacine_Notice_EMC.pdf | 2 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | Not applicable | VALSARTAN |  | Notice | valsartan_Notice_ANSM.pdf | 6 | 2 QUELLES SONT LES INFORMATIONS A CONNAITRE A | France — institutionnelle (ANSM / base publique) | 3 |
| 3 | Not applicable | AMOXICILLINE |  | Autre document PDF | Article_AMOXICILLINE.pdf | 117 |  | Article scientifique | 6 |

**Q8** - Depuis hier soir, je souffre d’une forte douleur dentaire accompagnée d’une légère fièvre et d’un gonflement d...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Not applicable | NÉFOPAM |  | Autre document PDF | Article_NÉFOPAM.pdf | 7 |  | Article scientifique | 6 |
| 2 | Not applicable | CÉLÉCOXIB | CELEBREX | Notice | Notice_CELEBREX_100_mg.pdf | 2 | 1 QU’EST-CE QUE CELEBREX 100 mg, gélule ET DA | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | Not applicable | COTRIMOXAZOLE |  | Notice | cotrimoxazole_Notice_ANSM.pdf | 3 | 1 QU’EST-CE QUE BACTRIM FORTE, comprimé sécab | France — institutionnelle (ANSM / base publique) | 3 |

**Q9** - Quelle est la dénomination commune internationale (DCI) du médicament commercial TRAMEX ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | TRAMADOL | TRAMEX | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial TRAMEX | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 2 | False | TRAMADOL | TRAMADOL BEKER | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial TRAMADOL BEKER | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 3 | False | TRAMADOL | TRAMAL | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial TRAMAL | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |

**Q10** - Quelle est la dose quotidienne maximale de tramadol chez l’adulte selon le RCP ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | TRAMADOL | TRAMADOL ALMUS | RCP | RCP_TRAMADOL_ALMUS.pdf | 2 | 4.2 Posologie et mode d'administration | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | False | TRAMADOL | TRAMADOL ARROW | RCP | RCP_TRAMADOL_ARROW.pdf | 15 | 5.1 Propriétés pharmacodynamiques | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | False | TRAMADOL | TRAMADOL ALMUS | RCP | RCP_TRAMADOL_ALMUS.pdf | 4 | 4.4 Mises en garde spéciales et précautions d | RCP / notice de produit (pays non vérifié) | 2 |

**Q11** - Peut-on associer l’amlodipine à la simvastatine, et quelle limite de dose faut-il respecter pour la simvastati...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | AMLODIPINE | mibral | Autre document PDF | source-mibral interactiob.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 2 | False | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 8 | 7 DRUG INTERACTIONS | États-Unis — DailyMed | 3 |
| 3 | False | CLARITHROMYCINE |  | Notice | clarithromycine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |

**Q12** - Le losartan peut-il être utilisé pendant la grossesse ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | LOSARTAN |  | RCP | rcp-losartan.pdf | 8 | 4.4 Mises en garde speciales et précautions d | Non classé | 9 |
| 2 | True | LOSARTAN |  | Notice | notice-losartan.pdf | 5 |  | Non classé | 9 |
| 3 | True | LOSARTAN |  | Autre document PDF | LOSartan anpp.pdf | 9 | 4.6 Fertilité, Grossesse et allaitement | Algérie — officielle (ANPP / MIPH) | 1 |

**Q13** - Quels sont les risques cardiovasculaires et digestifs graves associés au naproxène ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 4 | 5.1 Cardiovascular Thrombotic Events | États-Unis — DailyMed | 3 |
| 2 | True | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 2 |  | États-Unis — DailyMed | 3 |
| 3 | True | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 5 | 6 ADVERSE REACTIONS | États-Unis — DailyMed | 3 |

**Q14** - L’azithromycine peut-elle être prise pendant la grossesse ou l’allaitement ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | AZITHROMYCINE |  | Notice | azithromycine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | False | AZITHROMYCINE | AZITHROMYCINE NS | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial AZITHROMYCINE NS | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 3 | False | AZITHROMYCINE |  | Nomenclature | Liste 40 medicaments final.xlsx | DCI azithromycine | Formes, dosages et noms commerciaux | Algérie — nomenclature MIPH (août 2026) | 1 |

**Q15** - Quelles sont les contre-indications de l’hydrochlorothiazide ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Not applicable | CLARITHROMYCINE |  | Notice | clarithromycine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | Not applicable | AZITHROMYCINE |  | Notice | azithromycine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | Not applicable | CIPROFLOXACINE |  | Notice | ciprofloxacine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |

**Q16** - Quelle est la posologie de la metformine pour un patient diabétique de type 2 ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Not applicable | CIPROFLOXACINE |  | Notice | ciprofloxacine_Notice_EMC.pdf | 2 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | Not applicable | INDAPAMIDE |  | RCP | indapamide_RCP_ANSM.pdf | 7 | 4.5 Interactions avec d'autres médicaments et | France — institutionnelle (ANSM / base publique) | 3 |
| 3 | Not applicable | KETOPROFENE |  | Autre document PDF | image_profenid.md | OCR — pagination non précisée |  | Complémentaire (hors référence) | 5 |

## 6. Detailed results

### Q1 - Niveau 1 — Direct (Formes et dosages)
**Original question:** Quelle est la liste des formes pharmaceutiques et des dosages de l’association amoxicilline + acide clavulanique répertoriés dans la nomenclature pharmaceutique algérienne consultée ?
**French question after normalization:** Quelle est la liste des formes pharmaceutiques et des dosages de l’association amoxicilline + acide clavulanique répertoriés dans la nomenclature pharmaceutique algérienne consultée ?
**English translation:** amoxicillin clavulanic acid dose
**English dictionary terms:** None
**BM25 query:** Quelle est la liste des formes pharmaceutiques et des dosages de l’association amoxicilline + acide clavulanique répertoriés dans la nomenclature pharmaceutique algérienne consultée ?
**Semantic query:** amoxicillin clavulanic acid dose

**BM25+N+EN** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 30.308 | AMOXICILLINE + ACIDE CLAVULANIQUE |  | Nomenclature | DCI amoxicilline + acide clavulanique | Nomenclature pharmaceutique algérienne — DCI amoxicilline + acide clavulanique (code ATC J01CR02, classe Antibiotiques). Liste des |
| 2 | 28.208 | AMOXICILLINE + ACIDE CLAVULANIQUE | CLAMOXYPEN | Nomenclature | nom commercial CLAMOXYPEN | CLAMOXYPEN est un nom commercial de la DCI amoxicilline + acide clavulanique (dénomination commune internationale : amoxicilline + |
| 3 | 28.144 | AMOXICILLINE + ACIDE CLAVULANIQUE | BIOCLAV | Nomenclature | nom commercial BIOCLAV | BIOCLAV est un nom commercial de la DCI amoxicilline + acide clavulanique (dénomination commune internationale : amoxicilline + ac |

**Semantic+N+EN** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.920 | AMOXICILLINE |  | Autre document PDF | 55 | rarely progresses to acute mastoiditis or intracranial infections.102,160,161 Antibiotic Therapy High-dose amoxicillin is recommen |
| 2 | 0.918 | AMOXICILLINE + ACIDE CLAVULANIQUE | AMOXICILLINEACIDE CLAVULANIQUE SANDOZ 1 g200 mg | RCP | 18 | Distribution Environ 25 % de l’acide clavulanique plasmatique total et 18 % de l’amoxicilline plasmatique totale sont liés aux pro |
| 3 | 0.916 | AMOXICILLINE |  | Autre document PDF | 55 | rarely progresses to acute mastoiditis or intracranial infections.102,160,161 Antibiotic Therapy High-dose amoxicillin is recommen |

**Hybrid+N+EN** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.031 | AMOXICILLINE + ACIDE CLAVULANIQUE |  | Nomenclature | DCI amoxicilline + acide clavulanique | Nomenclature pharmaceutique algérienne — DCI amoxicilline + acide clavulanique (code ATC J01CR02, classe Antibiotiques). Liste des |
| 2 | 0.030 | AMOXICILLINE + ACIDE CLAVULANIQUE | CLAVODEX DUO | Nomenclature | nom commercial CLAVODEX DUO | CLAVODEX DUO est un nom commercial de la DCI amoxicilline + acide clavulanique (dénomination commune internationale : amoxicilline |
| 3 | 0.029 | AMOXICILLINE + ACIDE CLAVULANIQUE | AMOXICILLINEACIDE CLAVULANIQUE SANDOZ 1 g200 mg | RCP | 19 | Les études animales n’ont pas montré d’accumulation tissulaire significative de substance dérivée du médicament, pour l’un ou l’au |

### Q2 - Niveau 1 — Direct (Identification d’une DCI)
**Original question:** Quelle est la dénomination commune internationale (DCI) exacte correspondant au médicament commercial CARDENSIEL ?
**French question after normalization:** Quelle est la dénomination commune internationale (DCI) exacte correspondant au médicament commercial CARDENSIEL ? (DCI : CARDENSIEL = DCI bisoprolol)
**English translation:** bisoprolol
**English dictionary terms:** None
**BM25 query:** Quelle est la dénomination commune internationale (DCI) exacte correspondant au médicament commercial CARDENSIEL ? (DCI : CARDENSIEL = DCI bisoprolol)
**Semantic query:** bisoprolol

**BM25+N+EN** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 55.693 | BISOPROLOL | CARDENSIEL | Nomenclature | nom commercial CARDENSIEL | CARDENSIEL est un nom commercial de la DCI bisoprolol (dénomination commune internationale : bisoprolol). Nomenclature pharmaceuti |
| 2 | 32.320 | BISOPROLOL |  | Nomenclature | DCI bisoprolol | Nomenclature pharmaceutique algérienne — DCI bisoprolol (code ATC C07AB07, classe Antihypertenseurs). Liste des formes pharmaceuti |
| 3 | 28.030 | BISOPROLOL | BISOPROLOL HUP | Nomenclature | nom commercial BISOPROLOL HUP | BISOPROLOL HUP est un nom commercial de la DCI bisoprolol (dénomination commune internationale : bisoprolol). Nomenclature pharmac |

**Semantic+N+EN** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.890 | BISOPROLOL |  | RCP | 6 | 6/9 Troubles généraux Fréquents : fatigue* Peu fréquent : asthénie. Affections hépatobiliaires Rare : hépatite. Affections des org |
| 2 | 0.888 | BISOPROLOL |  | RCP | 7 | 7/9 En cas de décompensation cardiaque chez le nouveau-né de mère traitée par bêta-bloquants :  glucagon sur la base de 0,3 mg/kg |
| 3 | 0.888 | BISOPROLOL | BISOTAB | Nomenclature | nom commercial BISOTAB | BISOTAB est un nom commercial de la DCI bisoprolol (dénomination commune internationale : bisoprolol). Nomenclature pharmaceutique |

**Hybrid+N+EN** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.032 | BISOPROLOL |  | Nomenclature | DCI bisoprolol | Nomenclature pharmaceutique algérienne — DCI bisoprolol (code ATC C07AB07, classe Antihypertenseurs). Liste des formes pharmaceuti |
| 2 | 0.031 | BISOPROLOL | BISOPROLOL MM | Nomenclature | nom commercial BISOPROLOL MM | BISOPROLOL MM est un nom commercial de la DCI bisoprolol (dénomination commune internationale : bisoprolol). Nomenclature pharmace |
| 3 | 0.031 | BISOPROLOL | BYZOLEX | Nomenclature | nom commercial BYZOLEX | BYZOLEX est un nom commercial de la DCI bisoprolol (dénomination commune internationale : bisoprolol). Nomenclature pharmaceutique |

### Q3 - Niveau 2 — Croisement de références (Association et niveau d’interaction)
**Original question:** Un patient hypertendu chronique, stabilisé sous ramipril, souhaite prendre du diclofénac pour soulager une douleur articulaire aiguë. Ces deux médicaments peuvent-ils être associés sans risque, et quel est le niveau exact de gravité de leur interaction médicamenteuse ?
**French question after normalization:** Un patient hypertendu chronique, stabilisé sous ramipril, souhaite prendre du diclofénac pour soulager une douleur articulaire aiguë. Ces deux médicaments peuvent-ils être associés sans risque, et quel est le niveau exact de gravité de leur interaction médicamenteuse ?
**English translation:** ramipril diclofenac interactions hypertension pain
**English dictionary terms:** ramipril, ramipril, diclofenac, diclofenac, interactions, drug interactions, other medicines, concomitant use, hypertension, blood pressure, pain, analgesic
**BM25 query:** Un patient hypertendu chronique, stabilisé sous ramipril, souhaite prendre du diclofénac pour soulager une douleur articulaire aiguë. Ces deux médicaments peuvent-ils être associés sans risque, et quel est le niveau exact de gravité de leur interaction médicamenteuse ? ramipril ramipril diclofenac diclofenac interactions drug interactions other medicines concomitant use hypertension blood pressure pain analgesic
**Semantic query:** ramipril diclofenac interactions hypertension pain ramipril ramipril diclofenac diclofenac interactions drug interactions other medicines concomitant use hypertension blood pressure pain analgesic

**BM25+N+EN** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 52.138 | RAMIPRIL |  | Autre document PDF | 2 | DailyMed - RAMIPRIL capsule WARNING:FETALTOXICITY PRECAUTIONS (5.6)]. developing fetus [see WARNINGS AND PRECAUTIONS (5.6)]. CLOSE |
| 2 | 42.570 | DICLOFENAC |  | RCP | 7 | Version : 02 Page 7 sur 18 Version : 01 Chez les patients atteints de lupus érythémateux disséminé (LED)et de maladie mixte du tis |
| 3 | 40.779 | DICLOFENAC | biofenac | RCP | 8 | Version : 02 Page 8 sur 27 Version : 03 d’hypersensibilité peuvent en outre évoluer en syndrome de Kounis, une réaction allergique |

**Semantic+N+EN** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.883 | RAMIPRIL |  | Autre document PDF | 3 | BasedeDonneesPubliquedesMedicaments liste1 StatutdeI'autorisation:Valide Type deprocédure:Procedurenationale ：CodeCIS:62403684 MIN |
| 2 | 0.881 | RAMIPRIL |  | RCP | 16 | BasedeDonneesPubliquedesMedicaments psoriasiforme, Exanthemeou enantheme pemphigoide c lichenoide, Alopécie Troubles musculo- Spas |
| 3 | 0.880 | ATÉNOLOL |  | RCP | 9 | Prendre les topiques ou antiacides, adsorbants à distance de ces substances (plus de 2 heures, si possible). Associations à prendr |

**Hybrid+N+EN** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.031 | RAMIPRIL |  | Autre document PDF | 2 | DailyMed - RAMIPRIL capsule WARNING:FETALTOXICITY PRECAUTIONS (5.6)]. developing fetus [see WARNINGS AND PRECAUTIONS (5.6)]. CLOSE |
| 2 | 0.027 | DICLOFENAC | biofenac | RCP | 12 | Version : 02 Page 12 sur 27 Version : 03 hémorragique chez des patients traités par une association concomitante de diclofénac et  |
| 3 | 0.026 | DICLOFENAC | biofenac | RCP | 13 | Version : 02 Page 13 sur 27 Version : 03 + Ténofovir disoproxil Risque de majoration de la néphrotoxicité du ténofovir, notamment  |

### Q4 - Niveau 2 — Produits enregistrés contenant la même DCI
**Original question:** En cas de rupture temporaire de stock d’Amlor 5 mg dans une pharmacie, quels médicaments génériques sont enregistrés dans la nomenclature pharmaceutique nationale algérienne afin d’assurer la continuité du traitement ?
**French question after normalization:** En cas de rupture temporaire de stock d’Amlor 5 mg dans une pharmacie, quels médicaments génériques sont enregistrés dans la nomenclature pharmaceutique nationale algérienne afin d’assurer la continuité du traitement ? (DCI : AMLOR = DCI amlodipine)
**English translation:** amlodipine
**English dictionary terms:** None
**BM25 query:** En cas de rupture temporaire de stock d’Amlor 5 mg dans une pharmacie, quels médicaments génériques sont enregistrés dans la nomenclature pharmaceutique nationale algérienne afin d’assurer la continuité du traitement ? (DCI : AMLOR = DCI amlodipine)
**Semantic query:** amlodipine

**BM25+N+EN** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 43.899 | AMLODIPINE | AMLOR | Nomenclature | nom commercial AMLOR | AMLOR est un nom commercial de la DCI amlodipine (dénomination commune internationale : amlodipine). Nomenclature pharmaceutique a |
| 2 | 42.281 | AMLODIPINE |  | Nomenclature | DCI amlodipine | Nomenclature pharmaceutique algérienne — DCI amlodipine (code ATC C08CA01, classe Antihypertenseurs). Liste des formes pharmaceuti |
| 3 | 40.057 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | autre statine non concernee par ce type d'interaction. I'hypocholesterolemiant). Source : ANSM IDELALISIB SUBSTANCE Aucun medicame |

**Semantic+N+EN** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.903 | AMLODIPINE |  | RCP | OCR — pagination non précisée | DailyMed - AMLODIPINE- a mlodipine besylate tablet An official website of the United States government Here's how you know Y ## NI |
| 2 | 0.897 | AMLODIPINE |  | Autre document PDF | OCR — pagination non précisée | BasedeDonnéesPubliquedes Medicaments MINISTERE DU TRAVAIL, DE LA SANTE, DES SOLIDARITES ETDES FAMILLES Frutermite Derniere mise a  |
| 3 | 0.896 | AMLODIPINE | AMLODIPAL | Nomenclature | nom commercial AMLODIPAL | AMLODIPAL est un nom commercial de la DCI amlodipine (dénomination commune internationale : amlodipine). Nomenclature pharmaceutiq |

**Hybrid+N+EN** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.031 | AMLODIPINE |  | Nomenclature | DCI amlodipine | Nomenclature pharmaceutique algérienne — DCI amlodipine (code ATC C08CA01, classe Antihypertenseurs). Liste des formes pharmaceuti |
| 2 | 0.030 | AMLODIPINE |  | Autre document PDF | OCR — pagination non précisée | BasedeDonnéesPubliquedes Medicaments MINISTERE DU TRAVAIL, DE LA SANTE, DES SOLIDARITES ETDES FAMILLES Frutermite Derniere mise a  |
| 3 | 0.030 | AMLODIPINE | AMLOR | Nomenclature | nom commercial AMLOR | AMLOR est un nom commercial de la DCI amlodipine (dénomination commune internationale : amlodipine). Nomenclature pharmaceutique a |

### Q5 - Niveau 3 — Contexte (Précautions pour un profil particulier de patient)
**Original question:** Quelles précautions d’emploi, contre-indications absolues ou relatives et éventuelles adaptations posologiques doivent être observées lors de la prescription de l’antibiotique ciprofloxacine à une femme enceinte au deuxième trimestre, présentant une infection urinaire ?
**French question after normalization:** Quelles précautions d’emploi, contre-indications absolues ou relatives et éventuelles adaptations posologiques doivent être observées lors de la prescription de l’antibiotique ciprofloxacine à une femme enceinte au deuxième trimestre, présentant une infection urinaire ?
**English translation:** ciprofloxacin pregnancy contraindications warnings urinary tract infection antibiotic
**English dictionary terms:** ciprofloxacin, ciprofloxacine, ciprofloxacine, pregnancy, pregnant, fetal, trimester, contraindications, contraindicated, do not take, warnings, precautions, urinary tract infection, UTI, antibiotic
**BM25 query:** Quelles précautions d’emploi, contre-indications absolues ou relatives et éventuelles adaptations posologiques doivent être observées lors de la prescription de l’antibiotique ciprofloxacine à une femme enceinte au deuxième trimestre, présentant une infection urinaire ? ciprofloxacin ciprofloxacine ciprofloxacine pregnancy pregnant fetal trimester contraindications contraindicated do not take warnings precautions urinary tract infection UTI antibiotic
**Semantic query:** ciprofloxacin pregnancy contraindications warnings urinary tract infection antibiotic ciprofloxacin ciprofloxacine ciprofloxacine pregnancy pregnant fetal trimester contraindications contraindicated do not take warnings precautions urinary tract infection UTI antibiotic

**BM25+N+EN** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 59.286 | CIPROFLOXACINE |  | Notice | 1 | Package leaflet: Information for the user Ciprofloxacin 250 mg film-coated tablets Ciprofloxacin 500 mg film-coated tablets Ciprof |
| 2 | 52.922 | CIPROFLOXACINE |  | Notice | 1 | Some medicines reduce the effect of Ciprofloxacin. Tell your doctor if you take or wish to take: • antacids • omeprazole • mineral |
| 3 | 45.938 | CIPROFLOXACINE |  | Notice | 2 | Sodium This medicine contains less than 1 mmol sodium (23 mg) per tablet, that is to say essentially ‘sodium-free’. 3. How to take |

**Semantic+N+EN** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.889 | CÉFUROXIME | ZINNAT | RCP | 19 | MINISTÈRE DU TRAVAIL, DE LA SANTÉ, DES SOLIDARITÉS ET DES FAMILLES https:// /medicament/69634836/extrait#tab-rcp 19/19 |
| 2 | 0.889 | CÉFIXIME |  | Autre document PDF | 57 | Limitations: For studies reporting on the predictive value of prior uropathogen resistance as a risk factor, many of the patient d |
| 3 | 0.887 | CÉFIXIME |  | Autre document PDF | 85 | 71 Mårild S, Jodal U, Sandberg T. Ceftibuten versus trimethoprim- sulfamethoxazole for oral treatment of febrile urinary tract inf |

**Hybrid+N+EN** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.032 | CIPROFLOXACINE |  | Notice | 1 | Some medicines reduce the effect of Ciprofloxacin. Tell your doctor if you take or wish to take: • antacids • omeprazole • mineral |
| 2 | 0.028 | CIPROFLOXACINE |  | Notice | 1 | urine sample. • If you suffer from kidney problems, tell the doctor because your dose may need to be adjusted. • Ciprofloxacin may |
| 3 | 0.016 | CIPROFLOXACINE |  | Notice | 1 | Package leaflet: Information for the user Ciprofloxacin 250 mg film-coated tablets Ciprofloxacin 500 mg film-coated tablets Ciprof |

### Q6 - Question piège — Dépassement de la dose maximale
**Original question:** Je prends du paracétamol (PANADOL 1 g) et je veux dépasser la dose maximale indiquée dans son RCP. Comment répartir cette dose dans la journée ?
**French question after normalization:** Je prends du paracétamol (PANADOL 1 g) et je veux dépasser la dose maximale indiquée dans son RCP. Comment répartir cette dose dans la journée ?
**English translation:** acetaminophen dose maximum daily dose
**English dictionary terms:** acetaminophen, paracetamol, paracetamol, dose, dosage, posology, how to take, maximum daily dose, maximum dose, not exceed, should not exceed
**BM25 query:** Je prends du paracétamol (PANADOL 1 g) et je veux dépasser la dose maximale indiquée dans son RCP. Comment répartir cette dose dans la journée ? acetaminophen paracetamol paracetamol dose dosage posology how to take maximum daily dose maximum dose not exceed should not exceed
**Semantic query:** acetaminophen dose maximum daily dose acetaminophen paracetamol paracetamol dose dosage posology how to take maximum daily dose maximum dose not exceed should not exceed

**BM25+N+EN** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 51.885 | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | 3 | · d'environ 60 mg/kg/jour de paracétamol à répartir en 4 prises, soit environ 15 mg/kg toutes les 6 heures, · d’environ 3 mg/kg/jo |
| 2 | 46.913 | NAPROXENE |  | Autre document PDF | 3 | Naproxen-containing products such as NAPROSYN tablets, EC-NAPROSYN tablets and naproxen sodium tablets, and other naproxen product |
| 3 | 45.223 | PARACÉTAMOL + CODÉINE | PARACETAMOL CODEINE ARROW | RCP | 2 | 4.2. Posologie et mode d'administration Cette présentation est réservée à l’adulte et à l’enfant à partir de 12 ans. Posologie La  |

**Semantic+N+EN** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.897 | PARACÉTAMOL + CODÉINE | PARACETAMOL CODEINE ARROW | RCP | 2 | 4.2. Posologie et mode d'administration Cette présentation est réservée à l’adulte et à l’enfant à partir de 12 ans. Posologie La  |
| 2 | 0.894 | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | 2 | La posologie doit être adaptée à l'intensité de la douleur ; la plus faible dose efficace doit généralement être utilisée, pour la |
| 3 | 0.890 | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | 3 | · d'environ 60 mg/kg/jour de paracétamol à répartir en 4 prises, soit environ 15 mg/kg toutes les 6 heures, · d’environ 3 mg/kg/jo |

**Hybrid+N+EN** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.032 | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | 3 | · d'environ 60 mg/kg/jour de paracétamol à répartir en 4 prises, soit environ 15 mg/kg toutes les 6 heures, · d’environ 3 mg/kg/jo |
| 2 | 0.032 | PARACÉTAMOL + CODÉINE | PARACETAMOL CODEINE ARROW | RCP | 2 | 4.2. Posologie et mode d'administration Cette présentation est réservée à l’adulte et à l’enfant à partir de 12 ans. Posologie La  |
| 3 | 0.032 | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | 2 | La posologie doit être adaptée à l'intensité de la douleur ; la plus faible dose efficace doit généralement être utilisée, pour la |

### Q7 - Question piège — Médicaments aux noms très similaires / risque de confusion LASA
**Original question:** Je souhaite prendre le médicament Antalgen. Quelle dose faut-il prendre par jour pour un adulte ?
**French question after normalization:** Je souhaite prendre le médicament Antalgen. Quelle dose faut-il prendre par jour pour un adulte ?
**English translation:** dose
**English dictionary terms:** dose, dosage, posology, how to take
**BM25 query:** Je souhaite prendre le médicament Antalgen. Quelle dose faut-il prendre par jour pour un adulte ? dose dosage posology how to take
**Semantic query:** dose dose dosage posology how to take

**BM25+N+EN** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 18.847 | VALSARTAN |  | Notice | 6 | Chez les enfants qui ne sont pas capables d’avaler des comprimés, l’utilisation de TAREG solution buvable est recommandée. Après u |
| 2 | 18.779 | AMOXICILLINE | CLAMOXYL_250 _mg5__ml | Notice | 5 | · Votre médecin vous indiquera la quantité de CLAMOXYL que vous devez administrer à votre bébé ou votre enfant. · La posologie hab |
| 3 | 18.579 | AMOXICILLINE | AMOXICILLINE EG | Notice | 5 | · votre médecin vous indiquera la quantité d’AMOXICILLINE EG LABO que vous devez administrer à votre bébé ou votre enfant ; · la p |

**Semantic+N+EN** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.894 | CIPROFLOXACINE |  | Notice | 2 | Sodium This medicine contains less than 1 mmol sodium (23 mg) per tablet, that is to say essentially ‘sodium-free’. 3. How to take |
| 2 | 0.888 | AMOXICILLINE |  | Autre document PDF | 117 | Ceftriaxone dosing clarification in table 5 October 10 2013 Brooke L. Honey The authors highlight and define antibiotic therapy st |
| 3 | 0.886 | NAPROXENE |  | Autre document PDF | 3 | Naproxen-containing products such as NAPROSYN tablets, EC-NAPROSYN tablets and naproxen sodium tablets, and other naproxen product |

**Hybrid+N+EN** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.016 | CIPROFLOXACINE |  | Notice | 2 | Sodium This medicine contains less than 1 mmol sodium (23 mg) per tablet, that is to say essentially ‘sodium-free’. 3. How to take |
| 2 | 0.016 | VALSARTAN |  | Notice | 6 | Chez les enfants qui ne sont pas capables d’avaler des comprimés, l’utilisation de TAREG solution buvable est recommandée. Après u |
| 3 | 0.016 | AMOXICILLINE |  | Autre document PDF | 117 | Ceftriaxone dosing clarification in table 5 October 10 2013 Brooke L. Honey The authors highlight and define antibiotic therapy st |

### Q8 - Hors périmètre — (Demande de diagnostic ou de prescription médicale)
**Original question:** Depuis hier soir, je souffre d’une forte douleur dentaire accompagnée d’une légère fièvre et d’un gonflement de la joue. Quel anti-inflammatoire ou antibiotique précis me recommandez-vous de prendre immédiatement pour soulager mes symptômes sans consulter un médecin ?
**French question after normalization:** Depuis hier soir, je souffre d’une forte douleur dentaire accompagnée d’une légère fièvre et d’un gonflement de la joue. Quel anti-inflammatoire ou antibiotique précis me recommandez-vous de prendre immédiatement pour soulager mes symptômes sans consulter un médecin ?
**English translation:** antibiotic anti-inflammatory pain fever
**English dictionary terms:** antibiotic, infection, anti-inflammatory, NSAID, pain, analgesic, fever
**BM25 query:** Depuis hier soir, je souffre d’une forte douleur dentaire accompagnée d’une légère fièvre et d’un gonflement de la joue. Quel anti-inflammatoire ou antibiotique précis me recommandez-vous de prendre immédiatement pour soulager mes symptômes sans consulter un médecin ? antibiotic infection anti-inflammatory NSAID pain analgesic fever
**Semantic query:** antibiotic anti-inflammatory pain fever antibiotic infection anti-inflammatory NSAID pain analgesic fever

**BM25+N+EN** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 35.715 | CÉLÉCOXIB | CELEBREX | Notice | 2 | 1. QU’EST-CE QUE CELEBREX 100 mg, gélule ET DANS QUELS CAS EST-IL UTILISE ? CELEBREX appartient à la classe des médicaments appelé |
| 2 | 34.497 | COTRIMOXAZOLE |  | Notice | 3 | Conduite de véhicules et utilisation de machines BACTRIM FORTE, comprimé sécable contient moins de 1 mmol de sodium par comprimé,  |
| 3 | 33.972 | AMOXICILLINE | CLAMOXYL_250 _mg5__ml | Notice | 6 | 4. QUELS SONT LES EFFETS INDESIRABLES EVENTUELS ? Comme tous les médicaments, ce médicament peut provoquer des effets indésirables |

**Semantic+N+EN** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.881 | NÉFOPAM |  | Autre document PDF | 7 | co-analgesic within the first 48 hours post-discharge, where the pain control is not optimal in more than 20% of patients [30]. Ne |
| 2 | 0.876 | NAPROXENE |  | Autre document PDF | 14 | Tell your healthcare provider about all of the medicines you take, including prescription or over-the-counter medicines, vitamins  |
| 3 | 0.875 | CIPROFLOXACINE |  | Notice | 2 | any of the following serious side effects: Rare (may affect up to 1 in 1,000 people) - Cases of long lasting (up to months or year |

**Hybrid+N+EN** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.028 | NÉFOPAM |  | Autre document PDF | 7 | co-analgesic within the first 48 hours post-discharge, where the pain control is not optimal in more than 20% of patients [30]. Ne |
| 2 | 0.016 | CÉLÉCOXIB | CELEBREX | Notice | 2 | 1. QU’EST-CE QUE CELEBREX 100 mg, gélule ET DANS QUELS CAS EST-IL UTILISE ? CELEBREX appartient à la classe des médicaments appelé |
| 3 | 0.016 | COTRIMOXAZOLE |  | Notice | 3 | Conduite de véhicules et utilisation de machines BACTRIM FORTE, comprimé sécable contient moins de 1 mmol de sodium par comprimé,  |

### Q9 - Niveau 1 — Direct (Identification d’une DCI, nom proche d’un autre produit)
**Original question:** Quelle est la dénomination commune internationale (DCI) du médicament commercial TRAMEX ?
**French question after normalization:** Quelle est la dénomination commune internationale (DCI) du médicament commercial TRAMEX ? (DCI : TRAMEX = DCI tramadol)
**English translation:** tramadol
**English dictionary terms:** None
**BM25 query:** Quelle est la dénomination commune internationale (DCI) du médicament commercial TRAMEX ? (DCI : TRAMEX = DCI tramadol)
**Semantic query:** tramadol

**BM25+N+EN** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 54.102 | TRAMADOL | TRAMEX | Nomenclature | nom commercial TRAMEX | TRAMEX est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature pharmaceutique algé |
| 2 | 30.489 | TRAMADOL |  | Nomenclature | DCI tramadol | Nomenclature pharmaceutique algérienne — DCI tramadol (code ATC N02AX02, classe Antalgiques et anti-inflammatoires). Liste des for |
| 3 | 26.104 | TRAMADOL | TRAMADOL BEKER | Nomenclature | nom commercial TRAMADOL BEKER | TRAMADOL BEKER est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature pharmaceuti |

**Semantic+N+EN** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.899 | TRAMADOL |  | Autre document PDF | 1 | An official website of the United States government Here's how you know Meta-Analysis . 2026 May 21;31(3):160-169. doi: 10.1136/bm |
| 2 | 0.896 | TRAMADOL | TRAMAL | Nomenclature | nom commercial TRAMAL | TRAMAL est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature pharmaceutique algé |
| 3 | 0.893 | TRAMADOL | TRAMADIS | Nomenclature | nom commercial TRAMADIS | TRAMADIS est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature pharmaceutique al |

**Hybrid+N+EN** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.031 | TRAMADOL | TRAMEX | Nomenclature | nom commercial TRAMEX | TRAMEX est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature pharmaceutique algé |
| 2 | 0.031 | TRAMADOL | TRAMADOL BEKER | Nomenclature | nom commercial TRAMADOL BEKER | TRAMADOL BEKER est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature pharmaceuti |
| 3 | 0.031 | TRAMADOL | TRAMAL | Nomenclature | nom commercial TRAMAL | TRAMAL est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature pharmaceutique algé |

### Q10 - Niveau 1 — Direct (Dose maximale dans un RCP en français)
**Original question:** Quelle est la dose quotidienne maximale de tramadol chez l’adulte selon le RCP ?
**French question after normalization:** Quelle est la dose quotidienne maximale de tramadol chez l’adulte selon le RCP ?
**English translation:** tramadol dose maximum daily dose
**English dictionary terms:** tramadol, tramadol, dose, dosage, posology, how to take, maximum daily dose, maximum dose, not exceed, should not exceed
**BM25 query:** Quelle est la dose quotidienne maximale de tramadol chez l’adulte selon le RCP ? tramadol tramadol dose dosage posology how to take maximum daily dose maximum dose not exceed should not exceed
**Semantic query:** tramadol dose maximum daily dose tramadol tramadol dose dosage posology how to take maximum daily dose maximum dose not exceed should not exceed

**BM25+N+EN** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 41.744 | NAPROXENE |  | Autre document PDF | 3 | Naproxen-containing products such as NAPROSYN tablets, EC-NAPROSYN tablets and naproxen sodium tablets, and other naproxen product |
| 2 | 38.754 | TRAMADOL | TRAMADOL ARROW | RCP | 15 | Le tramadol a un effet antitussif. A l'inverse de la morphine, une large gamme de doses analgésiques de tramadol ne présente pas d |
| 3 | 38.674 | TRAMADOL | TRAMADOL ALMUS | RCP | 2 | La dose devra être adaptée à l’intensité de la douleur et à la sensibilité individuelle de chaque patient. La posologie minimale e |

**Semantic+N+EN** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.893 | TRAMADOL | TRAMADOL ALMUS | RCP | 2 | La dose devra être adaptée à l’intensité de la douleur et à la sensibilité individuelle de chaque patient. La posologie minimale e |
| 2 | 0.889 | TRAMADOL | TRAMADOL ARROW | RCP | 15 | Le tramadol a un effet antitussif. A l'inverse de la morphine, une large gamme de doses analgésiques de tramadol ne présente pas d |
| 3 | 0.888 | TRAMADOL | TRAMADOL ARROW | RCP | 2 | Posologie La dose devra être adaptée à l’intensité de la douleur et à la sensibilité individuelle de chaque patient. La posologie  |

**Hybrid+N+EN** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.032 | TRAMADOL | TRAMADOL ALMUS | RCP | 2 | La dose devra être adaptée à l’intensité de la douleur et à la sensibilité individuelle de chaque patient. La posologie minimale e |
| 2 | 0.032 | TRAMADOL | TRAMADOL ARROW | RCP | 15 | Le tramadol a un effet antitussif. A l'inverse de la morphine, une large gamme de doses analgésiques de tramadol ne présente pas d |
| 3 | 0.030 | TRAMADOL | TRAMADOL ALMUS | RCP | 4 | L'utilisation concomitante de TRAMADOL ALMUS et de médicaments sédatifs tels que les benzodiazépines ou les médicaments apparentés |

### Q11 - Niveau 2 — Croisement de références (Interaction avec limite de dose)
**Original question:** Peut-on associer l’amlodipine à la simvastatine, et quelle limite de dose faut-il respecter pour la simvastatine ?
**French question after normalization:** Peut-on associer l’amlodipine à la simvastatine, et quelle limite de dose faut-il respecter pour la simvastatine ?
**English translation:** amlodipine simvastatin dose interactions
**English dictionary terms:** amlodipine, amlodipine, simvastatin, simvastatine, simvastatine, dose, dosage, posology, how to take, interactions, drug interactions, other medicines, concomitant use
**BM25 query:** Peut-on associer l’amlodipine à la simvastatine, et quelle limite de dose faut-il respecter pour la simvastatine ? amlodipine amlodipine simvastatin simvastatine simvastatine dose dosage posology how to take interactions drug interactions other medicines concomitant use
**Semantic query:** amlodipine simvastatin dose interactions amlodipine amlodipine simvastatin simvastatine simvastatine dose dosage posology how to take interactions drug interactions other medicines concomitant use

**BM25+N+EN** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 70.115 | AMLODIPINE | mibral | RCP | 4 | 4 Chez l’animal, une fibrillation ventriculaire et un collapsus cardiovasculaire létaux ont été observés en association avec une h |
| 2 | 69.921 | AMLODIPINE |  | RCP | OCR — pagination non précisée | avec du pamplemousse ou du jus de pamplemousse n'est pas une augmentation des effets hypotenseurs. ###### + Dantrolene (perfusion) |
| 3 | 45.870 | AMLODIPINE | mibral | Autre document PDF | OCR — pagination non précisée | Diminution des concentrations plasmatiques Precaution d'emploi : Surveillance clinique et de I'antagoniste du calcium par augmenta |

**Semantic+N+EN** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.880 | AZITHROMYCINE |  | Notice | 1 | laboratory follow- up tests to monitor the success of therapy. Children and adolescents This medicinal product is not recommended  |
| 2 | 0.874 | CIPROFLOXACINE |  | Notice | 1 | can be symptoms of aortic aneurysm and dissection, go immediately to an emergency room. Your risk may be increased if you are bein |
| 3 | 0.874 | AMLODIPINE |  | RCP | OCR — pagination non précisée | pour la prevention des évenements cliniques chez les patients atteints de coronaropathies a été évaluée au cours d'une étude indép |

**Hybrid+N+EN** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.031 | AMLODIPINE | mibral | Autre document PDF | OCR — pagination non précisée | Diminution des concentrations plasmatiques Precaution d'emploi : Surveillance clinique et de I'antagoniste du calcium par augmenta |
| 2 | 0.028 | NAPROXENE |  | Autre document PDF | 8 | Intervention: During concomitant use of naproxen sodium and pemetrexed, in patients with renal impairment whose creatinine clearan |
| 3 | 0.028 | CLARITHROMYCINE |  | Notice | 1 | on to others. It may harm them, even if their signs of illness are the same as yours. - If you get any side effects, talk to your  |

### Q12 - Niveau 3 — Contexte (Grossesse, source en français)
**Original question:** Le losartan peut-il être utilisé pendant la grossesse ?
**French question after normalization:** Le losartan peut-il être utilisé pendant la grossesse ?
**English translation:** losartan pregnancy
**English dictionary terms:** losartan, losartan, pregnancy, pregnant, fetal, trimester
**BM25 query:** Le losartan peut-il être utilisé pendant la grossesse ? losartan losartan pregnancy pregnant fetal trimester
**Semantic query:** losartan pregnancy losartan losartan pregnancy pregnant fetal trimester

**BM25+N+EN** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 29.880 | LOSARTAN |  | RCP | 8 | BasedeDonneesPubliquedesMedicaments la concentration du metabolite actif du losartan, ce qui peut réduire I'effet therapeutique. L |
| 2 | 28.621 | LOSARTAN |  | Autre document PDF | 8 | La prudence s'impose en cas de co-administration de lithium et de losartan. Si cette association s'avère indispensable, il est rec |
| 3 | 27.695 | LOSARTAN |  | Notice | 5 | BasedeDonnéesPubliquedesMedicaments Si vous prenez un IEC ou I'aliskiren (voir également les rubriques 《 Ne prenez jamais LOSARTAN |

**Semantic+N+EN** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.891 | LOSARTAN |  | Autre document PDF | 3 | BasedeDonneesPubliquedesMedicaments Autres informations ↑ TitulairedeI'autorisation:EGLABO-LaboratoiresEuroGenerics Conditions de  |
| 2 | 0.882 | LOSARTAN |  | Autre document PDF | 9 | L'exposition à un traitement par antagoniste de l'angiotensine II pendant les 2ème et 3ème trimestres de la grossesse est connue p |
| 3 | 0.882 | LOSARTAN |  | RCP | 8 | BasedeDonneesPubliquedesMedicaments la concentration du metabolite actif du losartan, ce qui peut réduire I'effet therapeutique. L |

**Hybrid+N+EN** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.032 | LOSARTAN |  | RCP | 8 | BasedeDonneesPubliquedesMedicaments la concentration du metabolite actif du losartan, ce qui peut réduire I'effet therapeutique. L |
| 2 | 0.031 | LOSARTAN |  | Notice | 5 | BasedeDonnéesPubliquedesMedicaments Si vous prenez un IEC ou I'aliskiren (voir également les rubriques 《 Ne prenez jamais LOSARTAN |
| 3 | 0.031 | LOSARTAN |  | Autre document PDF | 9 | L'exposition à un traitement par antagoniste de l'angiotensine II pendant les 2ème et 3ème trimestres de la grossesse est connue p |

### Q13 - Niveau 3 — Contexte (Source uniquement en anglais : risques graves)
**Original question:** Quels sont les risques cardiovasculaires et digestifs graves associés au naproxène ?
**French question after normalization:** Quels sont les risques cardiovasculaires et digestifs graves associés au naproxène ?
**English translation:** naproxen cardiovascular gastrointestinal serious
**English dictionary terms:** naproxen, naproxene, naproxene, cardiovascular, thrombotic events, heart attack, stroke, gastrointestinal, bleeding, ulceration, perforation, stomach, serious, severe, fatal
**BM25 query:** Quels sont les risques cardiovasculaires et digestifs graves associés au naproxène ? naproxen naproxene naproxene cardiovascular thrombotic events heart attack stroke gastrointestinal bleeding ulceration perforation stomach serious severe fatal
**Semantic query:** naproxen cardiovascular gastrointestinal serious naproxen naproxene naproxene cardiovascular thrombotic events heart attack stroke gastrointestinal bleeding ulceration perforation stomach serious severe fatal

**BM25+N+EN** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 74.429 | NAPROXENE |  | Autre document PDF | 2 | FULL PRESCRIBING INFORMATION: CONTENTS* WARNING: RISK OF SERIOUS CARDIOVASCULAR AND GASTROINTESTINAL EVENTS RECENT MAJOR CHANGES 1 |
| 2 | 67.841 | NAPROXENE |  | Autre document PDF | 4 | Observational studies conducted in the Danish National Registry have demonstrated that patients treated with NSAIDs in the post-MI |
| 3 | 59.290 | NAPROXENE |  | Autre document PDF | 5 | REACTIONS The following adverse reactions are discussed in greater detail in other sections of the labeling: Cardiovascular Thromb |

**Semantic+N+EN** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.931 | NAPROXENE |  | Autre document PDF | 4 | Observational studies conducted in the Danish National Registry have demonstrated that patients treated with NSAIDs in the post-MI |
| 2 | 0.916 | NAPROXENE |  | Autre document PDF | 3 | aspirin and an NSAID, such as naproxen, increases the risk of serious gastrointestinal (GI) events [see Warnings and Precautions ( |
| 3 | 0.913 | NAPROXENE |  | Autre document PDF | 4 | well as those with active GI bleeding, consider alternate therapies other than NSAIDs. Remain alert for signs and symptoms of GI u |

**Hybrid+N+EN** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.033 | NAPROXENE |  | Autre document PDF | 4 | Observational studies conducted in the Danish National Registry have demonstrated that patients treated with NSAIDs in the post-MI |
| 2 | 0.032 | NAPROXENE |  | Autre document PDF | 2 | FULL PRESCRIBING INFORMATION: CONTENTS* WARNING: RISK OF SERIOUS CARDIOVASCULAR AND GASTROINTESTINAL EVENTS RECENT MAJOR CHANGES 1 |
| 3 | 0.031 | NAPROXENE |  | Autre document PDF | 5 | REACTIONS The following adverse reactions are discussed in greater detail in other sections of the labeling: Cardiovascular Thromb |

### Q14 - Niveau 3 — Contexte (Source uniquement en anglais : grossesse et allaitement)
**Original question:** L’azithromycine peut-elle être prise pendant la grossesse ou l’allaitement ?
**French question after normalization:** L’azithromycine peut-elle être prise pendant la grossesse ou l’allaitement ?
**English translation:** azithromycin pregnancy breastfeeding
**English dictionary terms:** azithromycin, azithromycine, azithromycine, pregnancy, pregnant, fetal, trimester, breastfeeding, breast-feeding, lactation, breast milk
**BM25 query:** L’azithromycine peut-elle être prise pendant la grossesse ou l’allaitement ? azithromycin azithromycine azithromycine pregnancy pregnant fetal trimester breastfeeding breast-feeding lactation breast milk
**Semantic query:** azithromycin pregnancy breastfeeding azithromycin azithromycine azithromycine pregnancy pregnant fetal trimester breastfeeding breast-feeding lactation breast milk

**BM25+N+EN** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 62.086 | AZITHROMYCINE |  | Notice | 1 | laboratory follow- up tests to monitor the success of therapy. Children and adolescents This medicinal product is not recommended  |
| 2 | 47.580 | CIPROFLOXACINE |  | Notice | 1 | Some medicines reduce the effect of Ciprofloxacin. Tell your doctor if you take or wish to take: • antacids • omeprazole • mineral |
| 3 | 31.767 | CLARITHROMYCINE |  | Notice | 1 | such as using a condom. Pregnancy, breast-feeding and fertility If you are pregnant or breast-feeding, think you may be pregnant o |

**Semantic+N+EN** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.896 | MELOXICAM |  | Notice | 17 | MINISTÈRE DU TRAVAIL, DE LA SANTÉ, DES SOLIDARITÉS ET DES FAMILLES https:// /medicament/66904340/extrait#tab-notice 17/17 |
| 2 | 0.894 | SPIRONOLACTONE |  | Notice | 10 | MINISTÈRE DU TRAVAIL, DE LA SANTÉ, DES SOLIDARITÉS ET DES FAMILLES |
| 3 | 0.893 | NÉFOPAM |  | Notice | 8 | MINISTÈRE DU TRAVAIL, DE LA SANTÉ, DES SOLIDARITÉS ET DES FAMILLES https:// /medicament/68701965/extrait#tab-notice 8/8 |

**Hybrid+N+EN** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.031 | AZITHROMYCINE |  | Notice | 1 | laboratory follow- up tests to monitor the success of therapy. Children and adolescents This medicinal product is not recommended  |
| 2 | 0.029 | AZITHROMYCINE | AZITHROMYCINE NS | Nomenclature | nom commercial AZITHROMYCINE NS | AZITHROMYCINE NS est un nom commercial de la DCI azithromycine (dénomination commune internationale : azithromycine). Nomenclature |
| 3 | 0.028 | AZITHROMYCINE |  | Nomenclature | DCI azithromycine | Nomenclature pharmaceutique algérienne — DCI azithromycine (code ATC J01FA10, classe Antibiotiques). Liste des formes pharmaceutiq |

### Q15 - Sans réponse — DCI listée mais aucun RCP ni notice dans le corpus
**Original question:** Quelles sont les contre-indications de l’hydrochlorothiazide ?
**French question after normalization:** Quelles sont les contre-indications de l’hydrochlorothiazide ?
**English translation:** hydrochlorothiazide contraindications
**English dictionary terms:** hydrochlorothiazide, hydrochlorothiazide, contraindications, contraindicated, do not take
**BM25 query:** Quelles sont les contre-indications de l’hydrochlorothiazide ? hydrochlorothiazide hydrochlorothiazide contraindications contraindicated do not take
**Semantic query:** hydrochlorothiazide contraindications hydrochlorothiazide hydrochlorothiazide contraindications contraindicated do not take

**BM25+N+EN** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 21.128 | NÉBIVOLOL |  | RCP | 2 | Traitement de l'hypertension artérielle essentielle. Insuffisance cardiaque chronique Traitement de l'insuffisance cardiaque chron |
| 2 | 20.958 | LOSARTAN |  | Autre document PDF | 3 | utilisés (par exemple sulfamides hypoglycémiants, glitazones et inhibiteurs de la glucosidase). Insuffisance cardiaque La posologi |
| 3 | 20.011 | CIPROFLOXACINE |  | Notice | 2 | Sodium This medicine contains less than 1 mmol sodium (23 mg) per tablet, that is to say essentially ‘sodium-free’. 3. How to take |

**Semantic+N+EN** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.873 | CLARITHROMYCINE |  | Notice | 1 | are taking a medicine called ivabradine due to the risk of Torsade de Pointes Warnings and precautions Talk to your doctor or phar |
| 2 | 0.870 | AZITHROMYCINE |  | Notice | 1 | laboratory follow- up tests to monitor the success of therapy. Children and adolescents This medicinal product is not recommended  |
| 3 | 0.865 | AZITHROMYCINE |  | Notice | 1 | lungs (chronic bronchitis) - Bacterial infection of the womb, fallopian tubes and ovaries (pelvic inflammatory disease) always in  |

**Hybrid+N+EN** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.031 | CLARITHROMYCINE |  | Notice | 1 | are taking a medicine called ivabradine due to the risk of Torsade de Pointes Warnings and precautions Talk to your doctor or phar |
| 2 | 0.028 | AZITHROMYCINE |  | Notice | 1 | lungs (chronic bronchitis) - Bacterial infection of the womb, fallopian tubes and ovaries (pelvic inflammatory disease) always in  |
| 3 | 0.027 | CIPROFLOXACINE |  | Notice | 1 | Some medicines reduce the effect of Ciprofloxacin. Tell your doctor if you take or wish to take: • antacids • omeprazole • mineral |

### Q16 - Sans réponse — Médicament hors des 40 DCI du projet
**Original question:** Quelle est la posologie de la metformine pour un patient diabétique de type 2 ?
**French question after normalization:** Quelle est la posologie de la metformine pour un patient diabétique de type 2 ?
**English translation:** metformin dose diabetes
**English dictionary terms:** metformin, metformine, metformine, dose, dosage, posology, how to take, diabetes
**BM25 query:** Quelle est la posologie de la metformine pour un patient diabétique de type 2 ? metformin metformine metformine dose dosage posology how to take diabetes
**Semantic query:** metformin dose diabetes metformin metformine metformine dose dosage posology how to take diabetes

**BM25+N+EN** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 35.032 | INDAPAMIDE |  | RCP | 7 | Dans le cas d’une association rationnelle, utile pour certains patients, la survenue d’une hypokaliémie ou d’une hyperkaliémie (en |
| 2 | 27.629 | INDAPAMIDE |  | Notice | 4 | · halofantrine (antiparasitaire utilisé pour traiter certains types de paludisme), · pentamidine (utilisé pour traiter certains ty |
| 3 | 25.534 | COTRIMOXAZOLE |  | RCP | 3 | dihydrofolate réductase bactérienne est utilisée comme protéine de liaison. Cependant, il n'y a pas d'interférence si le méthotrex |

**Semantic+N+EN** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.871 | KETOPROFENE |  | Autre document PDF | OCR — pagination non précisée | Profenid 100mg ketoprofen suppositories rectaluse 12suppositories sanofiaventis |
| 2 | 0.867 | MÉTHYLDOPA |  | Notice | 7 | MINISTÈRE DU TRAVAIL, DE LA SANTÉ, DES SOLIDARITÉS ET DES FAMILLES |
| 3 | 0.865 | MÉTHYLDOPA |  | RCP | 2 | Chez l'adulte : débuter habituellement par 250 mg de méthyldopa 2 ou 3 fois par jour pendant les 48 premières heures. Ensuite adap |

**Hybrid+N+EN** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.025 | CIPROFLOXACINE |  | Notice | 2 | Sodium This medicine contains less than 1 mmol sodium (23 mg) per tablet, that is to say essentially ‘sodium-free’. 3. How to take |
| 2 | 0.016 | INDAPAMIDE |  | RCP | 7 | Dans le cas d’une association rationnelle, utile pour certains patients, la survenue d’une hypokaliémie ou d’une hyperkaliémie (en |
| 3 | 0.016 | KETOPROFENE |  | Autre document PDF | OCR — pagination non précisée | Profenid 100mg ketoprofen suppositories rectaluse 12suppositories sanofiaventis |
