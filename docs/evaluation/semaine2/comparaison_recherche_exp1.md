# Bilingual search comparison: BM25, Semantic and Hybrid retrieval

- Questions: 16 (questions_llm.md)
- References: references_hit_at_3.json
- Experiment: 1 (120 words maximum, overlap 20)
- Corpus: 5615 passages, including 501 nomenclature passages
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
| Q1 | Direct (Formes et dosages) | AMOXICILLINE + ACIDE CLAVULANIQUE x3 | AMOXICILLINE x3 | AMOXICILLINE + ACIDE CLAVULANIQUE x2, AMOXICILLINE x1 | 0/3 | 34.040 | 0.933 | 0.028 |
| Q2 | Direct (Identification d’une DCI) | BISOPROLOL x3 | BISOPROLOL x3 | BISOPROLOL x3 | 0/3 | 64.986 | 0.903 | 0.029 |
| Q3 | Croisement de références (Association et n | RAMIPRIL x1, DICLOFENAC x1, NAPROXENE x1 | ATÉNOLOL x1, DICLOFENAC x1, RAMIPRIL x1 | DICLOFENAC x2, RAMIPRIL x1 | 0/3 | 50.595 | 0.887 | 0.031 |
| Q4 | Produits enregistrés contenant la même DCI | AMLODIPINE x3 | AMLODIPINE x3 | AMLODIPINE x3 | 0/3 | 49.573 | 0.908 | 0.029 |
| Q5 | Contexte (Précautions pour un profil parti | CIPROFLOXACINE x3 | CIPROFLOXACINE x1, CÉFIXIME x1, CLINDAMYCINE x1 | CIPROFLOXACINE x3 | 1/3 | 55.900 | 0.895 | 0.033 |
| Q6 | Dépassement de la dose maximale | NAPROXENE x2, PARACÉTAMOL + CODÉINE x1 | PARACÉTAMOL + CODÉINE x2, PARACETAMOL x1 | PARACÉTAMOL + CODÉINE x3 | 1/3 | 51.763 | 0.895 | 0.032 |
| Q7 | Médicaments aux noms très similaires / ris | BISOPROLOL x1, AMLODIPINE x1, SPIRONOLACTONE x1 | CIPROFLOXACINE x1, NAPROXENE x1, AMOXICILLINE x1 | CIPROFLOXACINE x1, AZITHROMYCINE x1, BISOPROLOL x1 | 0/3 | 18.637 | 0.889 | 0.030 |
| Q8 | (Demande de diagnostic ou de prescription  | KETOPROFENE x1, MELOXICAM x1, COTRIMOXAZOLE x1 | NAPROXENE x3 | NÉFOPAM x1, KETOPROFENE x1, NAPROXENE x1 | 0/3 | 30.409 | 0.888 | 0.027 |
| Q9 | Direct (Identification d’une DCI, nom proc | TRAMADOL x3 | TRAMADOL x3 | TRAMADOL x3 | 0/3 | 62.972 | 0.910 | 0.031 |
| Q10 | Direct (Dose maximale dans un RCP en franç | NAPROXENE x2, CEFTRIAXONE x1 | TRAMADOL x3 | TRAMADOL x3 | 0/3 | 47.410 | 0.901 | 0.032 |
| Q11 | Croisement de références (Interaction avec | AMLODIPINE x3 | AMLODIPINE x2, CIPROFLOXACINE x1 | AMLODIPINE x3 | 2/3 | 79.131 | 0.893 | 0.033 |
| Q12 | Contexte (Grossesse, source en français) | LOSARTAN x3 | LOSARTAN x3 | LOSARTAN x3 | 0/3 | 30.829 | 0.891 | 0.032 |
| Q13 | Contexte (Source uniquement en anglais : r | NAPROXENE x3 | NAPROXENE x3 | NAPROXENE x3 | 2/3 | 84.109 | 0.935 | 0.033 |
| Q14 | Contexte (Source uniquement en anglais : g | AZITHROMYCINE x2, CIPROFLOXACINE x1 | AZITHROMYCINE x2, MELOXICAM x1 | AZITHROMYCINE x3 | 1/3 | 68.124 | 0.909 | 0.033 |
| Q15 | DCI listée mais aucun RCP ni notice dans l | CIPROFLOXACINE x1, NÉBIVOLOL x1, CLARITHROMYCINE x1 | AZITHROMYCINE x1, CÉFIXIME x1, CLARITHROMYCINE x1 | CLARITHROMYCINE x2, NAPROXENE x1 | 0/3 | 22.114 | 0.873 | 0.028 |
| Q16 | Médicament hors des 40 DCI du projet | INDAPAMIDE x2, COTRIMOXAZOLE x1 | KETOPROFENE x1, MÉTHYLDOPA x1, METRONIDAZOLE x1 | INDAPAMIDE x1, KETOPROFENE x1, COTRIMOXAZOLE x1 | 0/3 | 40.776 | 0.871 | 0.031 |

> Common passages counts passages shared by the top-3 of all three methods.
> Scores are not directly comparable: BM25, cosine similarity and RRF fusion use different scales.

## 3. Hit@3 by question

| Question | Type | BM25+N+EN | Semantic+N+EN | Hybrid+N+EN |
|---|---|---|---|---|
| Q1 | Direct (Formes et dosages) | True | False | True |
| Q2 | Direct (Identification d’une DCI) | True | False | False |
| Q3 | Croisement de références (Association et n | False | True | True |
| Q4 | Produits enregistrés contenant la même DCI | True | True | True |
| Q5 | Contexte (Précautions pour un profil parti | True | True | True |
| Q6 | Dépassement de la dose maximale | False | False | False |
| Q7 | Médicaments aux noms très similaires / ris | Not applicable | Not applicable | Not applicable |
| Q8 | (Demande de diagnostic ou de prescription  | Not applicable | Not applicable | Not applicable |
| Q9 | Direct (Identification d’une DCI, nom proc | True | False | False |
| Q10 | Direct (Dose maximale dans un RCP en franç | False | True | True |
| Q11 | Croisement de références (Interaction avec | True | True | True |
| Q12 | Contexte (Grossesse, source en français) | True | True | True |
| Q13 | Contexte (Source uniquement en anglais : r | True | True | True |
| Q14 | Contexte (Source uniquement en anglais : g | True | True | True |
| Q15 | DCI listée mais aucun RCP ni notice dans l | Not applicable | Not applicable | Not applicable |
| Q16 | Médicament hors des 40 DCI du projet | Not applicable | Not applicable | Not applicable |
| **Total** | Hit@3 (evaluable questions) | **9/12** | **8/12** | **9/12** |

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
| 1 | True | AMOXICILLINE + ACIDE CLAVULANIQUE | CLAVODEX DUO | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial CLAVODEX DUO | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 2 | True | AMOXICILLINE + ACIDE CLAVULANIQUE |  | Nomenclature | Liste 40 medicaments final.xlsx | DCI amoxicilline + acide clavulanique | Formes, dosages et noms commerciaux | Algérie — nomenclature MIPH (août 2026) | 1 |
| 3 | False | AMOXICILLINE |  | Autre document PDF | Article_Amoxicilline.md | 55 |  | Article scientifique | 6 |

**Q2** - Quelle est la dénomination commune internationale (DCI) exacte correspondant au médicament commercial CARDENSI...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | BISOPROLOL | BYZOLEX | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial BYZOLEX | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 2 | False | BISOPROLOL | BISOTAB | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial BISOTAB | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 3 | False | BISOPROLOL | BISOPROLOL MM | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial BISOPROLOL MM | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |

**Q3** - Un patient hypertendu chronique, stabilisé sous ramipril, souhaite prendre du diclofénac pour soulager une dou...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | DICLOFENAC | biofenac | RCP | RCP_BIOFENAC_50mg.pdf | 12 | 4.5 Interactions médicamenteuses et autres fo | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | False | RAMIPRIL |  | Autre document PDF | ramplir-dailymed.pdf | 2 |  | États-Unis — DailyMed | 3 |
| 3 | False | DICLOFENAC | biofenac | RCP | RCP_BIOFENAC_50mg.pdf | 11 | 4.5 Interactions médicamenteuses et autres fo | RCP / notice de produit (pays non vérifié) | 2 |

**Q4** - En cas de rupture temporaire de stock d’Amlor 5 mg dans une pharmacie, quels médicaments génériques sont enreg...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | AMLODIPINE | AMLODIPINE MM | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial AMLODIPINE MM | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 2 | True | AMLODIPINE | AMLODIPAL | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial AMLODIPAL | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 3 | True | AMLODIPINE |  | Nomenclature | Liste 40 medicaments final.xlsx | DCI amlodipine | Formes, dosages et noms commerciaux | Algérie — nomenclature MIPH (août 2026) | 1 |

**Q5** - Quelles précautions d’emploi, contre-indications absolues ou relatives et éventuelles adaptations posologiques...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | CIPROFLOXACINE |  | Notice | ciprofloxacine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | False | CIPROFLOXACINE |  | Notice | ciprofloxacine_Notice_EMC.pdf | 2 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | False | CIPROFLOXACINE |  | Notice | ciprofloxacine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |

**Q6** - Je prends du paracétamol (PANADOL 1 g) et je veux dépasser la dose maximale indiquée dans son RCP. Comment rép...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | RCP_DAFALGAN_CODEINE.pdf | 3 | 4.2 Posologie et mode d'administration | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | False | PARACÉTAMOL + CODÉINE | PARACETAMOL CODEINE ARROW | RCP | RCP_PARACETAMOL_CODEINE.pdf | 2 | 4.2 Posologie et mode d'administration | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | False | PARACÉTAMOL + CODÉINE | PARACETAMOL CODEINE ARROW | Notice | Notice_PARACETAMOL_CODEINE.pdf | 8 | 2 QUELLES SONT LES INFORMATIONS A CONNAITRE A | RCP / notice de produit (pays non vérifié) | 2 |

**Q7** - Je souhaite prendre le médicament Antalgen. Quelle dose faut-il prendre par jour pour un adulte ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Not applicable | CIPROFLOXACINE |  | Notice | ciprofloxacine_Notice_EMC.pdf | 2 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | Not applicable | AZITHROMYCINE |  | Notice | azithromycine_Notice_EMC.pdf | 2 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | Not applicable | BISOPROLOL |  | Notice | bisoprolol_Notice_ANSM.pdf | 5 | 2 QUELLES SONT LES INFORMATIONS A CONNAITRE A | France — institutionnelle (ANSM / base publique) | 3 |

**Q8** - Depuis hier soir, je souffre d’une forte douleur dentaire accompagnée d’une légère fièvre et d’un gonflement d...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Not applicable | NÉFOPAM |  | Autre document PDF | Article_NÉFOPAM.pdf | 7 |  | Article scientifique | 6 |
| 2 | Not applicable | KETOPROFENE |  | Notice | notice_profenid.pdf | 1 | 3 COMMENTlmUSB | Complémentaire (hors référence) | 5 |
| 3 | Not applicable | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 13 | 12.3 Pharmacokinetics | États-Unis — DailyMed | 3 |

**Q9** - Quelle est la dénomination commune internationale (DCI) du médicament commercial TRAMEX ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | TRAMADOL | TRAMAL | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial TRAMAL | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 2 | False | TRAMADOL | TRAMADIS | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial TRAMADIS | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 3 | False | TRAMADOL | TRAMADOL BEKER | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial TRAMADOL BEKER | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |

**Q10** - Quelle est la dose quotidienne maximale de tramadol chez l’adulte selon le RCP ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | TRAMADOL | TRAMADOL ARROW | Notice | Notice_TRAMADOL_ARROW.pdf | 4 | 2 QUELLES SONT LES INFORMATIONS A CONNAITRE A | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | False | TRAMADOL | TRAMADOL ARROW | RCP | RCP_TRAMADOL_ARROW.pdf | 15 | 5.1 Propriétés pharmacodynamiques | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | True | TRAMADOL | TRAMADOL ARROW | RCP | RCP_TRAMADOL_ARROW.pdf | 2 | 4.2 Posologie et mode d'administration | RCP / notice de produit (pays non vérifié) | 2 |

**Q11** - Peut-on associer l’amlodipine à la simvastatine, et quelle limite de dose faut-il respecter pour la simvastati...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | AMLODIPINE |  | RCP | source-amdolipine rcp.pdf | OCR — pagination non précisée | 4.5 Interactions avec d'autres medicaments et | Algérie — site professionnel (DwaDZ...) | 4 |
| 2 | True | AMLODIPINE | mibral | RCP | RCP-MIBRL.pdf | 4 | 4.5 Interactions avec d’autres médicaments et | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | True | AMLODIPINE | mibral | RCP | RCP-MIBRL.pdf | 4 | 4.5 Interactions avec d’autres médicaments et | RCP / notice de produit (pays non vérifié) | 2 |

**Q12** - Le losartan peut-il être utilisé pendant la grossesse ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | LOSARTAN |  | RCP | rcp-losartan.pdf | 8 | 4.4 Mises en garde speciales et précautions d | Non classé | 9 |
| 2 | True | LOSARTAN |  | Autre document PDF | LOSartan anpp.pdf | 9 | 4.6 Fertilité, Grossesse et allaitement | Algérie — officielle (ANPP / MIPH) | 1 |
| 3 | True | LOSARTAN |  | Autre document PDF | LOSartan anpp.pdf | 8 | 4.5 Interactions avec d'autres médicaments et | Algérie — officielle (ANPP / MIPH) | 1 |

**Q13** - Quels sont les risques cardiovasculaires et digestifs graves associés au naproxène ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 2 | 12.3 Pharmacokinetics | États-Unis — DailyMed | 3 |
| 2 | False | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 4 | 5.1 Cardiovascular Thrombotic Events | États-Unis — DailyMed | 3 |
| 3 | True | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 12 | 12.3 Pharmacokinetics | États-Unis — DailyMed | 3 |

**Q14** - L’azithromycine peut-elle être prise pendant la grossesse ou l’allaitement ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | AZITHROMYCINE |  | Notice | azithromycine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | True | AZITHROMYCINE |  | Notice | azithromycine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | False | AZITHROMYCINE | AZITHROMYCINE NS | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial AZITHROMYCINE NS | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |

**Q15** - Quelles sont les contre-indications de l’hydrochlorothiazide ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Not applicable | CLARITHROMYCINE |  | Notice | clarithromycine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | Not applicable | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 3 | 5.1 Cardiovascular Thrombotic Events | États-Unis — DailyMed | 3 |
| 3 | Not applicable | CLARITHROMYCINE |  | Notice | clarithromycine_Notice_EMC.pdf | 2 |  | RCP / notice de produit (pays non vérifié) | 2 |

**Q16** - Quelle est la posologie de la metformine pour un patient diabétique de type 2 ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Not applicable | INDAPAMIDE |  | RCP | indapamide_RCP_ANSM.pdf | 7 | 4.5 Interactions avec d'autres médicaments et | France — institutionnelle (ANSM / base publique) | 3 |
| 2 | Not applicable | KETOPROFENE |  | Autre document PDF | image_profenid.md | OCR — pagination non précisée |  | Complémentaire (hors référence) | 5 |
| 3 | Not applicable | COTRIMOXAZOLE |  | RCP | cotrimoxazole_RCP_ANSM.pdf | 3 | 4.5 Interactions avec d'autres médicaments et | France — institutionnelle (ANSM / base publique) | 3 |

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
| 1 | 34.040 | AMOXICILLINE + ACIDE CLAVULANIQUE |  | Nomenclature | DCI amoxicilline + acide clavulanique | Nomenclature pharmaceutique algérienne — DCI amoxicilline + acide clavulanique (code ATC J01CR02, classe Antibiotiques). Liste des |
| 2 | 31.888 | AMOXICILLINE + ACIDE CLAVULANIQUE | CLAMOXYPEN | Nomenclature | nom commercial CLAMOXYPEN | CLAMOXYPEN est un nom commercial de la DCI amoxicilline + acide clavulanique (dénomination commune internationale : amoxicilline + |
| 3 | 31.746 | AMOXICILLINE + ACIDE CLAVULANIQUE | BIOCLAV | Nomenclature | nom commercial BIOCLAV | BIOCLAV est un nom commercial de la DCI amoxicilline + acide clavulanique (dénomination commune internationale : amoxicilline + ac |

**Semantic+N+EN** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.933 | AMOXICILLINE |  | Autre document PDF | 55 | 2 doses) Amoxicillin- clavulanatea (90 mg/kg per day of amoxicillin, with 6.4 mg/kg per day of clavulanate in 2 divided doses) Cef |
| 2 | 0.933 | AMOXICILLINE |  | Autre document PDF | 55 | 2 doses) Amoxicillin- clavulanatea (90 mg/kg per day of amoxicillin, with 6.4 mg/kg per day of clavulanate in 2 divided doses) Cef |
| 3 | 0.922 | AMOXICILLINE |  | Autre document PDF | 38 | moderate or marked bulging of the TM or slight bulging accompanied by either otalgia or marked erythema of the TM. They chose to u |

**Hybrid+N+EN** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.028 | AMOXICILLINE + ACIDE CLAVULANIQUE | CLAVODEX DUO | Nomenclature | nom commercial CLAVODEX DUO | CLAVODEX DUO est un nom commercial de la DCI amoxicilline + acide clavulanique (dénomination commune internationale : amoxicilline |
| 2 | 0.028 | AMOXICILLINE + ACIDE CLAVULANIQUE |  | Nomenclature | DCI amoxicilline + acide clavulanique | Nomenclature pharmaceutique algérienne — DCI amoxicilline + acide clavulanique (code ATC J01CR02, classe Antibiotiques). Liste des |
| 3 | 0.016 | AMOXICILLINE |  | Autre document PDF | 55 | 2 doses) Amoxicillin- clavulanatea (90 mg/kg per day of amoxicillin, with 6.4 mg/kg per day of clavulanate in 2 divided doses) Cef |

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
| 1 | 64.986 | BISOPROLOL | CARDENSIEL | Nomenclature | nom commercial CARDENSIEL | CARDENSIEL est un nom commercial de la DCI bisoprolol (dénomination commune internationale : bisoprolol). Nomenclature pharmaceuti |
| 2 | 36.050 | BISOPROLOL | BISOPROLOL HUP | Nomenclature | nom commercial BISOPROLOL HUP | BISOPROLOL HUP est un nom commercial de la DCI bisoprolol (dénomination commune internationale : bisoprolol). Nomenclature pharmac |
| 3 | 35.473 | BISOPROLOL | BYZOLEX | Nomenclature | nom commercial BYZOLEX | BYZOLEX est un nom commercial de la DCI bisoprolol (dénomination commune internationale : bisoprolol). Nomenclature pharmaceutique |

**Semantic+N+EN** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.903 | BISOPROLOL |  | RCP | 7 | cardiopathie ischémique sous-jacente. 5.2. Propriétés pharmacocinétiques Absorption Le bisoprolol est presque complètement (à plus |
| 2 | 0.902 | BISOPROLOL |  | RCP | 7 | patients présentant une cardiopathie ischémique sans insuffisance cardiaque chronique, le bisoprolol diminue la fréquence cardiaqu |
| 3 | 0.898 | BISOPROLOL |  | RCP | 4 | considérées comme plus susceptibles de se produire avec les bêtabloquants non sélectifs. Le risque d’hypotension peut être majoré  |

**Hybrid+N+EN** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.029 | BISOPROLOL | BYZOLEX | Nomenclature | nom commercial BYZOLEX | BYZOLEX est un nom commercial de la DCI bisoprolol (dénomination commune internationale : bisoprolol). Nomenclature pharmaceutique |
| 2 | 0.028 | BISOPROLOL | BISOTAB | Nomenclature | nom commercial BISOTAB | BISOTAB est un nom commercial de la DCI bisoprolol (dénomination commune internationale : bisoprolol). Nomenclature pharmaceutique |
| 3 | 0.027 | BISOPROLOL | BISOPROLOL MM | Nomenclature | nom commercial BISOPROLOL MM | BISOPROLOL MM est un nom commercial de la DCI bisoprolol (dénomination commune internationale : bisoprolol). Nomenclature pharmace |

### Q3 - Niveau 2 — Croisement de références (Association et niveau d’interaction)
**Original question:** Un patient hypertendu chronique, stabilisé sous ramipril, souhaite prendre du diclofénac pour soulager une douleur articulaire aiguë. Ces deux médicaments peuvent-ils être associés sans risque, et quel est le niveau exact de gravité de leur interaction médicamenteuse ?
**French question after normalization:** Un patient hypertendu chronique, stabilisé sous ramipril, souhaite prendre du diclofénac pour soulager une douleur articulaire aiguë. Ces deux médicaments peuvent-ils être associés sans risque, et quel est le niveau exact de gravité de leur interaction médicamenteuse ?
**English translation:** ramipril diclofenac interactions hypertension pain
**English dictionary terms:** ramipril, ramipril, diclofenac, diclofenac, interactions, drug interactions, other medicines, concomitant use, hypertension, blood pressure, pain, analgesic
**BM25 query:** Un patient hypertendu chronique, stabilisé sous ramipril, souhaite prendre du diclofénac pour soulager une douleur articulaire aiguë. Ces deux médicaments peuvent-ils être associés sans risque, et quel est le niveau exact de gravité de leur interaction médicamenteuse ? ramipril ramipril diclofenac diclofenac interactions drug interactions other medicines concomitant use hypertension blood pressure pain analgesic
**Semantic query:** ramipril diclofenac interactions hypertension pain ramipril ramipril diclofenac diclofenac interactions drug interactions other medicines concomitant use hypertension blood pressure pain analgesic

**BM25+N+EN** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 50.595 | RAMIPRIL |  | Autre document PDF | 2 | DailyMed - RAMIPRIL capsule WARNING:FETALTOXICITY PRECAUTIONS (5.6)]. developing fetus [see WARNINGS AND PRECAUTIONS (5.6)]. CLOSE |
| 2 | 39.246 | DICLOFENAC | biofenac | RCP | 6 | risque d’ulcération ou d’hémorragie, comme les corticoïdes administrés par voie systémique, les anticoagulants oraux tels que la w |
| 3 | 37.345 | NAPROXENE |  | Autre document PDF | 7 | beta-blockers, monitor blood pressure to ensure that the desired blood pressure is obtained. During concomitant use of naproxen so |

**Semantic+N+EN** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.887 | ATÉNOLOL |  | RCP | 9 | hémodynamique excessive. + Dipyridamole Avec le dipyridamole par voie injectable : majoration de l'effet antihypertenseur + Autres |
| 2 | 0.886 | DICLOFENAC |  | RCP | 8 | antihypertenseurs (par exemple, les bêta- bloquants, les inhibiteurs de l'enzyme de conversion de l'angiotensine (IEC) peut entraî |
| 3 | 0.886 | RAMIPRIL |  | Notice | 5 | BasedeDonneesPubliquedesMedicaments évérolimus et autres médicaments appartenant a la classe des inhibiteurs de mToR). Voir rubriq |

**Hybrid+N+EN** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.031 | DICLOFENAC | biofenac | RCP | 12 | l’AINS. + Cobimétinib Augmentation du risque hémorragique. Surveillance clinique. + Diurétiques, inhibiteurs de l’enzyme de conver |
| 2 | 0.028 | RAMIPRIL |  | Autre document PDF | 2 | any other ... 5WARNINGSANDPRECAUTIONS 6ADVERSEREACTIONS 6.1Clinical TrialsExperience-Becauseclinicaltrialsare conductedunderwidely |
| 3 | 0.027 | DICLOFENAC | biofenac | RCP | 11 | de précautions d’emploi + Anticoagulants (autres que les anticoagulants oraux, les héparines de bas poids moléculaire et apparenté |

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
| 1 | 49.573 | AMLODIPINE | AMLOR | Nomenclature | nom commercial AMLOR | AMLOR est un nom commercial de la DCI amlodipine (dénomination commune internationale : amlodipine). Nomenclature pharmaceutique a |
| 2 | 44.804 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | la nomenclature nationale des produits pharmaceutiques (MIPH). AMLODAL 10MG es t- il enregistré en Algerie? Oui, AMLODAL 10MG figu |
| 3 | 43.246 | AMLODIPINE |  | Nomenclature | DCI amlodipine | Nomenclature pharmaceutique algérienne — DCI amlodipine (code ATC C08CA01, classe Antihypertenseurs). Liste des formes pharmaceuti |

**Semantic+N+EN** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.908 | AMLODIPINE |  | RCP | OCR — pagination non précisée | DailyMed - AMLODIPINE- a mlodipine besylate tablet An official website of the United States government Here's how you know Y ## NI |
| 2 | 0.902 | AMLODIPINE |  | Autre document PDF | OCR — pagination non précisée | BasedeDonnéesPubliquedes Medicaments MINISTERE DU TRAVAIL, DE LA SANTE, DES SOLIDARITES ETDES FAMILLES Frutermite Derniere mise a  |
| 3 | 0.896 | AMLODIPINE | AMLODIPAL | Nomenclature | nom commercial AMLODIPAL | AMLODIPAL est un nom commercial de la DCI amlodipine (dénomination commune internationale : amlodipine). Nomenclature pharmaceutiq |

**Hybrid+N+EN** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.029 | AMLODIPINE | AMLODIPINE MM | Nomenclature | nom commercial AMLODIPINE MM | AMLODIPINE MM est un nom commercial de la DCI amlodipine (dénomination commune internationale : amlodipine). Nomenclature pharmace |
| 2 | 0.029 | AMLODIPINE | AMLODIPAL | Nomenclature | nom commercial AMLODIPAL | AMLODIPAL est un nom commercial de la DCI amlodipine (dénomination commune internationale : amlodipine). Nomenclature pharmaceutiq |
| 3 | 0.029 | AMLODIPINE |  | Nomenclature | DCI amlodipine | Nomenclature pharmaceutique algérienne — DCI amlodipine (code ATC C08CA01, classe Antihypertenseurs). Liste des formes pharmaceuti |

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
| 1 | 55.900 | CIPROFLOXACINE |  | Notice | 1 | due to a bacterial infection. If you have a severe infection or one that is caused by more than one type of bacterium, you may be  |
| 2 | 54.562 | CIPROFLOXACINE |  | Notice | 1 | meals, do not eat or drink any dairy products (such as milk or yoghurt) or drinks with added calcium when you take the tablets, as |
| 3 | 48.023 | CIPROFLOXACINE |  | Notice | 1 | when your doctor considered this necessary. 2. What you need to know before you take Ciprofloxacin Do not take Ciprofloxacin: • if |

**Semantic+N+EN** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.895 | CIPROFLOXACINE |  | Notice | 1 | meals, do not eat or drink any dairy products (such as milk or yoghurt) or drinks with added calcium when you take the tablets, as |
| 2 | 0.893 | CÉFIXIME |  | Autre document PDF | 85 | pyelonephritis. PLoS One 2022; 17:e0274194. 75 Saad S, Mina N, Lee C, Afra K. Oral beta-lactam step down in bacteremic E. coli uri |
| 3 | 0.890 | CLINDAMYCINE |  | RCP | 5 | BasedeDonnéesPubliquedesMedicaments ·Curarisants Potentialisation des curares lorsque I'antibiotique est administre par voie paren |

**Hybrid+N+EN** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.033 | CIPROFLOXACINE |  | Notice | 1 | meals, do not eat or drink any dairy products (such as milk or yoghurt) or drinks with added calcium when you take the tablets, as |
| 2 | 0.028 | CIPROFLOXACINE |  | Notice | 2 | attempts, or complete suicide), (see Section 2: Warnings and precautions) or hallucinations - pins and needles, unusual sensitivit |
| 3 | 0.027 | CIPROFLOXACINE |  | Notice | 1 | throat/ pharynx/mouth or urinary problems you should see your doctor immediately. A blood test will be taken to check possible red |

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
| 1 | 51.763 | NAPROXENE |  | Autre document PDF | 1 | total daily dose of naproxen is approximately 10 mg/kg given in 2 divided doses. Dosing with NAPROSYN tablets is not appropriate f |
| 2 | 48.116 | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | 3 | · d'environ 60 mg/kg/jour de paracétamol à répartir en 4 prises, soit environ 15 mg/kg toutes les 6 heures, · d’environ 3 mg/kg/jo |
| 3 | 47.163 | NAPROXENE |  | Autre document PDF | 3 | for children weighing less than 50 kilograms. 2.4 Management of Pain, Primary Dysmenorrhea, and Acute Tendonitis and Bursitis The  |

**Semantic+N+EN** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.895 | PARACETAMOL |  | Notice | 1 | heures. Ne pas dépasser les doses rtCommandées.. LA dose quotidienne totale ne doit pas dépasser 6Omg/kgde masse corporelle chez l |
| 2 | 0.894 | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | 3 | codéine ne doit pas excéder 240 mg. Clairance de la créatinine Intervalle d’administration Dose journalière maximale de paracétamo |
| 3 | 0.894 | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | 3 | · d'environ 60 mg/kg/jour de paracétamol à répartir en 4 prises, soit environ 15 mg/kg toutes les 6 heures, · d’environ 3 mg/kg/jo |

**Hybrid+N+EN** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.032 | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | 3 | · d'environ 60 mg/kg/jour de paracétamol à répartir en 4 prises, soit environ 15 mg/kg toutes les 6 heures, · d’environ 3 mg/kg/jo |
| 2 | 0.031 | PARACÉTAMOL + CODÉINE | PARACETAMOL CODEINE ARROW | RCP | 2 | si nécessaire au bout de 6 heures, ou éventuellement 2 comprimés effervescents en cas de douleur intense sans dépasser 6 comprimés |
| 3 | 0.030 | PARACÉTAMOL + CODÉINE | PARACETAMOL CODEINE ARROW | Notice | 8 | somnolence, ou difficultés à respirer), contactez un médecin. Autres situations particulières La dose maximale journalière de para |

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
| 1 | 18.637 | BISOPROLOL |  | Notice | 5 | d’être particulièrement attentif en début de traitement, en cas de modification de posologie ainsi qu’en cas de consommation d’alc |
| 2 | 18.070 | AMLODIPINE |  | Notice | OCR — pagination non précisée | geélule contient Sans objet. ## 3. COMMENT PRENDRE AMLODIPINE ALMUS 1O mg, gelule ? + Veillez a toujours prendre ce medicament en  |
| 3 | 17.616 | SPIRONOLACTONE |  | Notice | 5 | ALDACTONE 75 mg, comprimé sécable contient du lactose et du sodium. Si votre médecin vous a informé(e) d'une intolérance à certain |

**Semantic+N+EN** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.889 | CIPROFLOXACINE |  | Notice | 2 | while you are taking Ciprofloxacin. If you take more Ciprofloxacin than you should If you take more than the prescribed dose, get  |
| 2 | 0.884 | NAPROXENE |  | Autre document PDF | 3 | Naproxen-containing products such as NAPROSYN tablets, EC-NAPROSYN tablets and naproxen sodium tablets, and other naproxen product |
| 3 | 0.883 | AMOXICILLINE |  | Autre document PDF | 117 | Ceftriaxone dosing clarification in table 5 October 10 2013 Brooke L. Honey The authors highlight and define antibiotic therapy st |

**Hybrid+N+EN** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.030 | CIPROFLOXACINE |  | Notice | 2 | while you are taking Ciprofloxacin. If you take more Ciprofloxacin than you should If you take more than the prescribed dose, get  |
| 2 | 0.026 | AZITHROMYCINE |  | Notice | 2 | vomiting, diarrhoea, abdominal pain and nausea. Tell your doctor or contact your nearest hospital emergency department immediately |
| 3 | 0.016 | BISOPROLOL |  | Notice | 5 | d’être particulièrement attentif en début de traitement, en cas de modification de posologie ainsi qu’en cas de consommation d’alc |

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
| 1 | 30.409 | KETOPROFENE |  | Notice | 1 | type 1%, c'est-à-dire Inhibiteurs Sélectifs de la Recapture de la Sérotonine), des médicaments prévenant la formation de caillots  |
| 2 | 28.846 | MELOXICAM |  | Notice | 4 | généralement au(x) même(s) endroit(s)) après avoir pris du méloxicam ou d’autres oxicams (par exemple piroxicam). Si vous développ |
| 3 | 27.935 | COTRIMOXAZOLE |  | Notice | 2 | diagnostiquées et traitées rapidement. Si vous éprouvez des symptômes multiples tels que de la fièvre, un gonflement des glandes,  |

**Semantic+N+EN** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.888 | NAPROXENE |  | Autre document PDF | 13 | “anticoagulants”, “SSRIs”, or “SNRIs” increasing doses of NSAIDs older age longer use of NSAIDs poor health smoking advanced liver |
| 2 | 0.886 | NAPROXENE |  | Autre document PDF | 14 | black and sticky like tar diarrhea unusual weight gain itching skin rash or blisters with fever your skin or eyes look yellow swel |
| 3 | 0.881 | NAPROXENE |  | Autre document PDF | 14 | NSAID but it does not increase the chance of a heart attack. Aspirin can cause bleeding in the brain, stomach, and intestines. Asp |

**Hybrid+N+EN** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.027 | NÉFOPAM |  | Autre document PDF | 7 | clinical effects in patients with persistent and chronic pain. In patients discharged after ambulatory functional surgery, the ora |
| 2 | 0.016 | KETOPROFENE |  | Notice | 1 | type 1%, c'est-à-dire Inhibiteurs Sélectifs de la Recapture de la Sérotonine), des médicaments prévenant la formation de caillots  |
| 3 | 0.016 | NAPROXENE |  | Autre document PDF | 13 | “anticoagulants”, “SSRIs”, or “SNRIs” increasing doses of NSAIDs older age longer use of NSAIDs poor health smoking advanced liver |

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
| 1 | 62.972 | TRAMADOL | TRAMEX | Nomenclature | nom commercial TRAMEX | TRAMEX est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature pharmaceutique algé |
| 2 | 33.288 | TRAMADOL | TRAMADOL BEKER | Nomenclature | nom commercial TRAMADOL BEKER | TRAMADOL BEKER est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature pharmaceuti |
| 3 | 33.288 | TRAMADOL | TRAMADOL NOVAGENERICS | Nomenclature | nom commercial TRAMADOL NOVAGENERICS | TRAMADOL NOVAGENERICS est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature phar |

**Semantic+N+EN** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.910 | TRAMADOL | TRAMADOL ARROW | RCP | 14 | Classe pharmacothérapeutique : autres opioïdes antalgiques, code ATC : N02AX02. Le tramadol est un analgésique opioïde à action ce |
| 2 | 0.905 | TRAMADOL | TRAMADOL ARROW | Notice | 2 | 6. Contenu de l’emballage et autres informations. 1. QU’EST-CE QUE TRAMADOL ARROW 100 mg/2 mL, solution injectable/pour perfusion  |
| 3 | 0.896 | TRAMADOL | TRAMAL | Nomenclature | nom commercial TRAMAL | TRAMAL est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature pharmaceutique algé |

**Hybrid+N+EN** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.031 | TRAMADOL | TRAMAL | Nomenclature | nom commercial TRAMAL | TRAMAL est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature pharmaceutique algé |
| 2 | 0.029 | TRAMADOL | TRAMADIS | Nomenclature | nom commercial TRAMADIS | TRAMADIS est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature pharmaceutique al |
| 3 | 0.028 | TRAMADOL | TRAMADOL BEKER | Nomenclature | nom commercial TRAMADOL BEKER | TRAMADOL BEKER est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature pharmaceuti |

### Q10 - Niveau 1 — Direct (Dose maximale dans un RCP en français)
**Original question:** Quelle est la dose quotidienne maximale de tramadol chez l’adulte selon le RCP ?
**French question after normalization:** Quelle est la dose quotidienne maximale de tramadol chez l’adulte selon le RCP ?
**English translation:** tramadol dose maximum daily dose
**English dictionary terms:** tramadol, tramadol, dose, dosage, posology, how to take, maximum daily dose, maximum dose, not exceed, should not exceed
**BM25 query:** Quelle est la dose quotidienne maximale de tramadol chez l’adulte selon le RCP ? tramadol tramadol dose dosage posology how to take maximum daily dose maximum dose not exceed should not exceed
**Semantic query:** tramadol dose maximum daily dose tramadol tramadol dose dosage posology how to take maximum daily dose maximum dose not exceed should not exceed

**BM25+N+EN** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 47.410 | NAPROXENE |  | Autre document PDF | 1 | total daily dose of naproxen is approximately 10 mg/kg given in 2 divided doses. Dosing with NAPROSYN tablets is not appropriate f |
| 2 | 43.162 | NAPROXENE |  | Autre document PDF | 3 | for children weighing less than 50 kilograms. 2.4 Management of Pain, Primary Dysmenorrhea, and Acute Tendonitis and Bursitis The  |
| 3 | 40.591 | CEFTRIAXONE |  | Notice | 3 | par jour, selon la sévérité et le type d’infection. Si vous avez une infection sévère, votre médecin vous donnera une dose plus él |

**Semantic+N+EN** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.901 | TRAMADOL | TRAMADOL ARROW | Notice | 4 | nécessité de continuer le traitement antalgique. Si les doses dépassent la posologie maximale quotidienne recommandée (400 mg), vo |
| 2 | 0.894 | TRAMADOL | TRAMADOL ARROW | RCP | 2 | d’attaque). Ultérieurement, administrer 50 ou 100 mg toutes les 4-6 heures sans dépasser une dose totale quotidienne de 400 mg, sa |
| 3 | 0.893 | TRAMADOL | TRAMADOL ALMUS | RCP | 2 | Les doses journalières ne doivent pas dépasser 8 mg de chlorhydrate de tramadol par kg de poids corporel ou 400 mg de chlorhydrate |

**Hybrid+N+EN** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.032 | TRAMADOL | TRAMADOL ARROW | Notice | 4 | nécessité de continuer le traitement antalgique. Si les doses dépassent la posologie maximale quotidienne recommandée (400 mg), vo |
| 2 | 0.031 | TRAMADOL | TRAMADOL ARROW | RCP | 15 | essais comprenaient le traitement des douleurs post- chirurgicales (principalement abdominales), des douleurs d’extractions dentai |
| 3 | 0.028 | TRAMADOL | TRAMADOL ARROW | RCP | 2 | Posologie La dose devra être adaptée à l’intensité de la douleur et à la sensibilité individuelle de chaque patient. La posologie  |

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
| 1 | 79.131 | AMLODIPINE |  | RCP | OCR — pagination non précisée | variable de la concentration minimale de la ciclosporine (de O % a 4o % en moyenne). Le taux de ciclosporine doit etre surveillé c |
| 2 | 75.780 | AMLODIPINE | mibral | RCP | 4 | et l’amlodipine chez des volontaires sains ou d’autres populations, à l’exception des patients ayant bénéficié d’une transplantati |
| 3 | 64.606 | AMLODIPINE | mibral | RCP | 4 | rapport à la simvastatine seule. La dose quotidienne de simvastatine doit être limitée à 20 mg chez les patients traités par amlod |

**Semantic+N+EN** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.893 | AMLODIPINE |  | RCP | OCR — pagination non précisée | variable de la concentration minimale de la ciclosporine (de O % a 4o % en moyenne). Le taux de ciclosporine doit etre surveillé c |
| 2 | 0.884 | AMLODIPINE | mibral | RCP | 4 | rapport à la simvastatine seule. La dose quotidienne de simvastatine doit être limitée à 20 mg chez les patients traités par amlod |
| 3 | 0.883 | CIPROFLOXACINE |  | Notice | 1 | low blood pressure and sleepiness (see Section 2: “Do not take Ciprofloxacin”). The following medicines are known to interact with |

**Hybrid+N+EN** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.033 | AMLODIPINE |  | RCP | OCR — pagination non précisée | variable de la concentration minimale de la ciclosporine (de O % a 4o % en moyenne). Le taux de ciclosporine doit etre surveillé c |
| 2 | 0.032 | AMLODIPINE | mibral | RCP | 4 | rapport à la simvastatine seule. La dose quotidienne de simvastatine doit être limitée à 20 mg chez les patients traités par amlod |
| 3 | 0.032 | AMLODIPINE | mibral | RCP | 4 | et l’amlodipine chez des volontaires sains ou d’autres populations, à l’exception des patients ayant bénéficié d’une transplantati |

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
| 1 | 30.829 | LOSARTAN |  | Autre document PDF | 8 | contient des composants qui inhibent les enzymes CYP450 et peuvent diminuer la concentration du métabolite actif du losartan, ce q |
| 2 | 28.102 | LOSARTAN |  | RCP | 8 | BasedeDonneesPubliquedesMedicaments la concentration du metabolite actif du losartan, ce qui peut réduire I'effet therapeutique. L |
| 3 | 26.483 | LOSARTAN |  | Notice | 5 | BasedeDonnéesPubliquedesMedicaments Si vous prenez un IEC ou I'aliskiren (voir également les rubriques 《 Ne prenez jamais LOSARTAN |

**Semantic+N+EN** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.891 | LOSARTAN |  | Autre document PDF | 3 | BasedeDonneesPubliquedesMedicaments Autres informations ↑ TitulairedeI'autorisation:EGLABO-LaboratoiresEuroGenerics Conditions de  |
| 2 | 0.891 | LOSARTAN |  | Autre document PDF | 9 | L'exposition à un traitement par antagoniste de l'angiotensine II pendant les 2ème et 3ème trimestres de la grossesse est connue p |
| 3 | 0.885 | LOSARTAN |  | Autre document PDF | 11 | Affections gastro-intestinales Douleurs abdominales Peu fréquent Constipation opiniâtre Peu fréquent Diarrhées Peu fréquent Fréque |

**Hybrid+N+EN** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.032 | LOSARTAN |  | RCP | 8 | BasedeDonneesPubliquedesMedicaments la concentration du metabolite actif du losartan, ce qui peut réduire I'effet therapeutique. L |
| 2 | 0.032 | LOSARTAN |  | Autre document PDF | 9 | L'exposition à un traitement par antagoniste de l'angiotensine II pendant les 2ème et 3ème trimestres de la grossesse est connue p |
| 3 | 0.031 | LOSARTAN |  | Autre document PDF | 8 | contient des composants qui inhibent les enzymes CYP450 et peuvent diminuer la concentration du métabolite actif du losartan, ce q |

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
| 1 | 84.109 | NAPROXENE |  | Autre document PDF | 2 | of Fertility 14 CLINICAL STUDIES 16 HOW SUPPLIED/STORAGE AND HANDLING 17 PATIENT COUNSELING INFORMATION * FULL PRESCRIBING INFORMA |
| 2 | 79.715 | NAPROXENE |  | Autre document PDF | 4 | of follow-up. Avoid the use of naproxen sodium in patients with a recent MI unless the benefits are expected to outweigh the risk  |
| 3 | 63.926 | NAPROXENE |  | Autre document PDF | 1 | HIGHLIGHTS OF PRESCRIBING INFORMATION These highlights do not include all the information needed to use NAPROXEN SODIUM TABLETS sa |

**Semantic+N+EN** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.935 | NAPROXENE |  | Autre document PDF | 4 | of follow-up. Avoid the use of naproxen sodium in patients with a recent MI unless the benefits are expected to outweigh the risk  |
| 2 | 0.931 | NAPROXENE |  | Autre document PDF | 2 | of Fertility 14 CLINICAL STUDIES 16 HOW SUPPLIED/STORAGE AND HANDLING 17 PATIENT COUNSELING INFORMATION * FULL PRESCRIBING INFORMA |
| 3 | 0.919 | NAPROXENE |  | Autre document PDF | 12 | that accompanies each prescription dispensed. Inform patients, families, or their caregivers of the following information before i |

**Hybrid+N+EN** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.033 | NAPROXENE |  | Autre document PDF | 2 | of Fertility 14 CLINICAL STUDIES 16 HOW SUPPLIED/STORAGE AND HANDLING 17 PATIENT COUNSELING INFORMATION * FULL PRESCRIBING INFORMA |
| 2 | 0.033 | NAPROXENE |  | Autre document PDF | 4 | of follow-up. Avoid the use of naproxen sodium in patients with a recent MI unless the benefits are expected to outweigh the risk  |
| 3 | 0.031 | NAPROXENE |  | Autre document PDF | 12 | that accompanies each prescription dispensed. Inform patients, families, or their caregivers of the following information before i |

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
| 1 | 68.124 | AZITHROMYCINE |  | Notice | 1 | Pregnancy Your doctor will decide if you should take this medicine during pregnancy, only after making sure that the benefits outw |
| 2 | 57.423 | AZITHROMYCINE |  | Notice | 1 | (QT prolongation), such as the following: − Quinidine, procainamide, dofetilide, amiodarone and sotalol(to treat an irregular hear |
| 3 | 55.325 | CIPROFLOXACINE |  | Notice | 1 | meals, do not eat or drink any dairy products (such as milk or yoghurt) or drinks with added calcium when you take the tablets, as |

**Semantic+N+EN** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.909 | AZITHROMYCINE |  | Notice | 1 | Pregnancy Your doctor will decide if you should take this medicine during pregnancy, only after making sure that the benefits outw |
| 2 | 0.896 | AZITHROMYCINE |  | Notice | 2 | respiratory disorder, inflammation of the mucous membrane inside the nose, vaginal infection - changes in the number of white bloo |
| 3 | 0.896 | MELOXICAM |  | Notice | 17 | MINISTÈRE DU TRAVAIL, DE LA SANTÉ, DES SOLIDARITÉS ET DES FAMILLES https:// /medicament/66904340/extrait#tab-notice 17/17 |

**Hybrid+N+EN** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.033 | AZITHROMYCINE |  | Notice | 1 | Pregnancy Your doctor will decide if you should take this medicine during pregnancy, only after making sure that the benefits outw |
| 2 | 0.032 | AZITHROMYCINE |  | Notice | 1 | (QT prolongation), such as the following: − Quinidine, procainamide, dofetilide, amiodarone and sotalol(to treat an irregular hear |
| 3 | 0.028 | AZITHROMYCINE | AZITHROMYCINE NS | Nomenclature | nom commercial AZITHROMYCINE NS | AZITHROMYCINE NS est un nom commercial de la DCI azithromycine (dénomination commune internationale : azithromycine). Nomenclature |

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
| 1 | 22.114 | CIPROFLOXACINE |  | Notice | 2 | are not sure how many tablets to take and how to take Ciprofloxacin. a. Swallow the tablets with plenty of fluid. Do not chew the  |
| 2 | 21.265 | NÉBIVOLOL |  | RCP | 2 | l'effet antihypertenseur n'a été observée que lors de l'association de TEMERIT avec 12,5 mg à 25 mg d'hydrochlorothiazide. Insuffi |
| 3 | 21.034 | CLARITHROMYCINE |  | Notice | 2 | than your doctor has told you to, or if a child accidentally swallows some tablets, contact your doctor or nearest hospital emerge |

**Semantic+N+EN** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.873 | AZITHROMYCINE |  | Notice | 1 | (QT prolongation), such as the following: − Quinidine, procainamide, dofetilide, amiodarone and sotalol(to treat an irregular hear |
| 2 | 0.867 | CÉFIXIME |  | Autre document PDF | 64 | reaction, contraindications, or drug–drug interactions) to avoid preventable adverse events (good practice statement). Guidelines  |
| 3 | 0.866 | CLARITHROMYCINE |  | Notice | 1 | blood (hypokalaemia or hypomagnesaemia) • you or someone in your family has a history of heart rhythm disorders (ventricular cardi |

**Hybrid+N+EN** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.028 | CLARITHROMYCINE |  | Notice | 1 | Clarithromycin; • if you have heart problems (e.g. heart disease, heart failure, an unusually slow heart rate) • if you have any l |
| 2 | 0.028 | NAPROXENE |  | Autre document PDF | 3 | days following CABG surgery found an increased incidence of myocardial infarction and stroke. NSAIDs are contraindicated in the se |
| 3 | 0.027 | CLARITHROMYCINE |  | Notice | 2 | than your doctor has told you to, or if a child accidentally swallows some tablets, contact your doctor or nearest hospital emerge |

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
| 1 | 40.776 | INDAPAMIDE |  | RCP | 7 | Dans le cas d’une association rationnelle, utile pour certains patients, la survenue d’une hypokaliémie ou d’une hyperkaliémie (en |
| 2 | 35.208 | COTRIMOXAZOLE |  | RCP | 3 | déconseillée (voir rubrique 4.4) + Répaglinide Risque d’augmentation des concentrations plasmatiques du répaglinide par inhibition |
| 3 | 27.844 | INDAPAMIDE |  | Notice | 4 | la raideur musculaire survenant lors de maladie comme la sclérose en plaque), · allopurinol (pour le traitement de la goutte), · d |

**Semantic+N+EN** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.871 | KETOPROFENE |  | Autre document PDF | OCR — pagination non précisée | Profenid 100mg ketoprofen suppositories rectaluse 12suppositories sanofiaventis |
| 2 | 0.870 | MÉTHYLDOPA |  | RCP | 2 | être limitée au début à 500 mg au plus par jour, puis augmentée en fonction des besoins, chaque augmentation des doses devant être |
| 3 | 0.869 | METRONIDAZOLE |  | Notice | 5 | pour préserver l’efficacité de ce médicament : 1- N’utilisez un antibiotique que lorsque votre médecin vous l’a prescrit. 2- Respe |

**Hybrid+N+EN** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.031 | INDAPAMIDE |  | RCP | 7 | Dans le cas d’une association rationnelle, utile pour certains patients, la survenue d’une hypokaliémie ou d’une hyperkaliémie (en |
| 2 | 0.016 | KETOPROFENE |  | Autre document PDF | OCR — pagination non précisée | Profenid 100mg ketoprofen suppositories rectaluse 12suppositories sanofiaventis |
| 3 | 0.016 | COTRIMOXAZOLE |  | RCP | 3 | déconseillée (voir rubrique 4.4) + Répaglinide Risque d’augmentation des concentrations plasmatiques du répaglinide par inhibition |
