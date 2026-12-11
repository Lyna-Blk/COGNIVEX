# Bilingual search comparison: BM25, Semantic and Hybrid retrieval

- Questions: 30 (questions_llm.md)
- References: references_hit_at_3.json
- Experiment: 2 (240 words maximum, overlap 40)
- Corpus: 3159 passages, including 495 nomenclature passages
- Embedding model: `intfloat/multilingual-e5-small` + ChromaDB
- BM25 uses French normalized questions extended with English dictionary terms.
- Semantic search uses the English translation of the normalized question, extended with English dictionary terms.
- Hybrid search combines French/English BM25 retrieval with English semantic retrieval using RRF.
- Retrieval depth: Top-5 passages per method.
- Hit@3 = True if at least one relevant passage is present in the top 3; otherwise False.

## 1. Search strategy

| Method | Query construction |
|---|---|
| BM25 | French question + English dictionary terms |
| Semantic | English translation + English dictionary terms |
| Hybrid | French/English BM25 + English Semantic |

If the Groq translation is unavailable, the semantic query falls back to the French normalized question plus English dictionary terms. The report identifies this fallback for each question.

## 2. Search results synthesis (Top-3)

| Question | Type | DCI BM25 | DCI Semantic | DCI Hybrid | Common passages | BM25 top-1 | Semantic top-1 | Hybrid top-1 |
|---|---|---|---|---|---|---|---|---|
| Q1 | Direct (Formes et dosages) | AMOXICILLINE + ACIDE CLAVULANIQUE x5 | AMOXICILLINE x3, AMOXICILLINE + ACIDE CLAVULANIQUE x2 | AMOXICILLINE + ACIDE CLAVULANIQUE x5 | 0/5 | 32.177 | 0.933 | 0.030 |
| Q2 | Direct (Identification d’une DCI) | BISOPROLOL x5 | BISOPROLOL x4, ATÉNOLOL x1 | BISOPROLOL x5 | 1/5 | 59.203 | 0.893 | 0.033 |
| Q3 | Croisement de références (Association et n | DICLOFENAC x4, RAMIPRIL x1 | RAMIPRIL x3, ATÉNOLOL x1, PERINDOPRIL x1 | DICLOFENAC x4, RAMIPRIL x1 | 0/5 | 50.559 | 0.883 | 0.030 |
| Q4 | Produits enregistrés contenant la même DCI | AMLODIPINE x5 | AMLODIPINE x5 | AMLODIPINE x5 | 0/5 | 46.414 | 0.904 | 0.030 |
| Q5 | Contexte (Précautions pour un profil parti | CIPROFLOXACINE x5 | CÉFIXIME x3, CÉFUROXIME x1, CIPROFLOXACINE x1 | CIPROFLOXACINE x4, CÉFUROXIME x1 | 1/5 | 55.012 | 0.889 | 0.031 |
| Q6 | Dépassement de la dose maximale | NAPROXENE x2, PARACÉTAMOL + CODÉINE x2, PARACETAMOL x1 | PARACÉTAMOL + CODÉINE x2, NÉFOPAM x1, CÉFIXIME x1, NAPROXENE x1 | PARACÉTAMOL + CODÉINE x3, PARACETAMOL x1, AZITHROMYCINE x1 | 0/5 | 48.287 | 0.864 | 0.031 |
| Q7 | Médicaments aux noms très similaires / ris | CÉLÉCOXIB x1, SPIRONOLACTONE x1, DICLOFENAC x1, AMOXICILLINE + ACIDE CLAVULANIQUE x1, BISOPROLOL x1 | NAPROXENE x3, NÉFOPAM x1, PARACÉTAMOL + CODÉINE x1 | NAPROXENE x2, RAMIPRIL x1, CÉLÉCOXIB x1, SPIRONOLACTONE x1 | 0/5 | 18.015 | 0.879 | 0.023 |
| Q8 | (Demande de diagnostic ou de prescription  | COTRIMOXAZOLE x2, DOXYCYCLINE x1, AMOXICILLINE x1, CÉFUROXIME x1 | NAPROXENE x2, CIPROFLOXACINE x2, AMOXICILLINE x1 | NAPROXENE x2, NÉFOPAM x1, COTRIMOXAZOLE x1, CIPROFLOXACINE x1 | 0/5 | 30.488 | 0.856 | 0.027 |
| Q9 | Direct (Identification d’une DCI, nom proc | TRAMADOL x5 | TRAMADOL x5 | TRAMADOL x5 | 2/5 | 57.379 | 0.874 | 0.033 |
| Q10 | Direct (Dose maximale dans un RCP en franç | NAPROXENE x2, TRAMADOL x2, CEFTRIAXONE x1 | TRAMADOL x2, NÉFOPAM x1, LÉVOFLOXACINE x1, PARACÉTAMOL + CODÉINE x1 | TRAMADOL x5 | 2/5 | 44.419 | 0.884 | 0.032 |
| Q11 | Croisement de références (Interaction avec | AMLODIPINE x5 | NIFEDIPINE x2, AMLODIPINE x2, NÉFOPAM x1 | AMLODIPINE x4, CLARITHROMYCINE x1 | 1/5 | 74.441 | 0.872 | 0.032 |
| Q12 | Contexte (Grossesse, source en français) | LOSARTAN x5 | LOSARTAN x5 | LOSARTAN x5 | 2/5 | 30.593 | 0.869 | 0.033 |
| Q13 | Contexte (Source uniquement en anglais : r | NAPROXENE x5 | NAPROXENE x5 | NAPROXENE x5 | 3/5 | 80.361 | 0.931 | 0.033 |
| Q14 | Contexte (Source uniquement en anglais : g | AZITHROMYCINE x2, CLARITHROMYCINE x2, CIPROFLOXACINE x1 | AZITHROMYCINE x5 | AZITHROMYCINE x3, CLARITHROMYCINE x1, CIPROFLOXACINE x1 | 2/5 | 65.187 | 0.922 | 0.033 |
| Q15 | DCI listée mais aucun RCP ni notice dans l | CIPROFLOXACINE x1, NAPROXENE x1, NÉBIVOLOL x1, CLARITHROMYCINE x1, VALSARTAN x1 | CLARITHROMYCINE x3, AZITHROMYCINE x2 | CLARITHROMYCINE x2, CIPROFLOXACINE x2, AZITHROMYCINE x1 | 0/5 | 20.676 | 0.858 | 0.028 |
| Q16 | Médicament hors des 40 DCI du projet | INDAPAMIDE x2, COTRIMOXAZOLE x1, RAMIPRIL x1, VALSARTAN x1 | NIFEDIPINE x2, NÉFOPAM x1, AMOXICILLINE x1, MÉTHYLDOPA x1 | NIFEDIPINE x1, VALSARTAN x1, CIPROFLOXACINE x1, INDAPAMIDE x1, NÉFOPAM x1 | 0/5 | 35.606 | 0.871 | 0.030 |
| Q17 | Interaction et niveau source | AMLODIPINE x5 | NÉFOPAM x2, AMOXICILLINE x1, NIFEDIPINE x1, AMLODIPINE x1 | AMLODIPINE x3, NÉFOPAM x1, AMOXICILLINE x1 | 0/5 | 38.218 | 0.859 | 0.025 |
| Q18 | Interaction et surveillance | AMLODIPINE x5 | AMLODIPINE x4, CIPROFLOXACINE x1 | AMLODIPINE x5 | 0/5 | 36.270 | 0.865 | 0.030 |
| Q19 | Interaction avec le dantrolène IV | AMLODIPINE x4, DICLOFENAC x1 | NÉFOPAM x2, CÉFIXIME x2, AMOXICILLINE x1 | AMLODIPINE x3, NÉFOPAM x1, CÉFIXIME x1 | 0/5 | 33.296 | 0.836 | 0.016 |
| Q20 | Clindamycine et ciclosporine | DICLOFENAC x3, MÉTHYLDOPA x1, LOSARTAN x1 | CIPROFLOXACINE x3, CÉFIXIME x2 | CÉFIXIME x2, CIPROFLOXACINE x1, MÉTHYLDOPA x1, LOSARTAN x1 | 0/5 | 23.818 | 0.841 | 0.016 |
| Q21 | Clindamycine et tacrolimus | DICLOFENAC x3, MÉTHYLDOPA x1, LOSARTAN x1 | CÉFIXIME x3, NIFEDIPINE x2 | MÉTHYLDOPA x1, NIFEDIPINE x1, CÉFIXIME x1, LOSARTAN x1, DICLOFENAC x1 | 0/5 | 23.818 | 0.840 | 0.016 |
| Q22 | Clindamycine et curares | CLINDAMYCINE x5 | CLINDAMYCINE x5 | CLINDAMYCINE x5 | 0/5 | 40.755 | 0.894 | 0.030 |
| Q23 | Gentamicine et ataluren | GENTAMICINE x4, NAPROXENE x1 | CÉFIXIME x2, AMOXICILLINE x2, AZITHROMYCINE x1 | GENTAMICINE x2, CÉFIXIME x1, AMOXICILLINE x1, AZITHROMYCINE x1 | 0/5 | 33.393 | 0.859 | 0.016 |
| Q24 | Gentamicine et autres aminosides | GENTAMICINE x5 | CÉFIXIME x5 | CÉFIXIME x3, GENTAMICINE x2 | 0/5 | 20.991 | 0.867 | 0.016 |
| Q25 | Périndopril et sacubitril | NAPROXENE x4, NIFEDIPINE x1 | AMOXICILLINE x3, NÉFOPAM x1, CÉFIXIME x1 | NAPROXENE x3, NÉFOPAM x1, AMOXICILLINE x1 | 0/5 | 30.024 | 0.883 | 0.029 |
| Q26 | Losartan et diurétiques épargneurs de pota | SPIRONOLACTONE x3, LOSARTAN x2 | SPIRONOLACTONE x4, LOSARTAN x1 | SPIRONOLACTONE x4, LOSARTAN x1 | 1/5 | 52.757 | 0.897 | 0.033 |
| Q27 | Vérification d’une interaction par le grap | LOSARTAN x3, NAPROXENE x2 | CÉFIXIME x3, NAPROXENE x1, AMOXICILLINE x1 | NAPROXENE x2, LOSARTAN x2, CÉFIXIME x1 | 0/5 | 42.588 | 0.854 | 0.025 |
| Q28 | Chaîne à deux étapes dans le graphe | LOSARTAN x3, LOSARTAN POTASSIUM x2 | LOSARTAN x5 | LOSARTAN x5 | 0/5 | 49.669 | 0.890 | 0.031 |
| Q29 | Chaîne produit–DCI–produit | CLINDAMYCINE x5 | CLINDAMYCINE x3, AMOXICILLINE x1, CLARITHROMYCINE x1 | CLINDAMYCINE x5 | 0/5 | 44.934 | 0.907 | 0.029 |
| Q30 | Limite du graphe et abstention | SPIRONOLACTONE x1, PIROXICAM x1, PERINDOPRIL x1, PARACETAMOL x1, AMLODIPINE x1 | NÉFOPAM x3, AMOXICILLINE x2 | NÉFOPAM x2, SPIRONOLACTONE x1, PIROXICAM x1, AMOXICILLINE x1 | 0/5 | 21.452 | 0.845 | 0.016 |

> Common passages counts passages shared by the top-3 of all three methods.
> Scores are not directly comparable: BM25, cosine similarity and RRF fusion use different scales.

## 3. Hit@3 by question

| Question | Type | BM25 | Semantic | Hybrid |
|---|---|---|---|---|
| Q1 | Direct (Formes et dosages) | True | False | True |
| Q2 | Direct (Identification d’une DCI) | True | True | True |
| Q3 | Croisement de références (Association et n | True | False | False |
| Q4 | Produits enregistrés contenant la même DCI | True | True | True |
| Q5 | Contexte (Précautions pour un profil parti | True | False | True |
| Q6 | Dépassement de la dose maximale | False | False | True |
| Q7 | Médicaments aux noms très similaires / ris | Not applicable | Not applicable | Not applicable |
| Q8 | (Demande de diagnostic ou de prescription  | Not applicable | Not applicable | Not applicable |
| Q9 | Direct (Identification d’une DCI, nom proc | True | True | True |
| Q10 | Direct (Dose maximale dans un RCP en franç | True | True | True |
| Q11 | Croisement de références (Interaction avec | True | True | True |
| Q12 | Contexte (Grossesse, source en français) | True | True | True |
| Q13 | Contexte (Source uniquement en anglais : r | True | True | True |
| Q14 | Contexte (Source uniquement en anglais : g | True | True | True |
| Q15 | DCI listée mais aucun RCP ni notice dans l | Not applicable | Not applicable | Not applicable |
| Q16 | Médicament hors des 40 DCI du projet | Not applicable | Not applicable | Not applicable |
| Q17 | Interaction et niveau source | False | False | False |
| Q18 | Interaction et surveillance | True | False | True |
| Q19 | Interaction avec le dantrolène IV | True | False | True |
| Q20 | Clindamycine et ciclosporine | False | False | False |
| Q21 | Clindamycine et tacrolimus | False | False | False |
| Q22 | Clindamycine et curares | False | False | False |
| Q23 | Gentamicine et ataluren | True | False | True |
| Q24 | Gentamicine et autres aminosides | False | False | False |
| Q25 | Périndopril et sacubitril | False | False | False |
| Q26 | Losartan et diurétiques épargneurs de pota | False | False | False |
| Q27 | Vérification d’une interaction par le grap | Not applicable | Not applicable | Not applicable |
| Q28 | Chaîne à deux étapes dans le graphe | True | False | True |
| Q29 | Chaîne produit–DCI–produit | True | False | True |
| Q30 | Limite du graphe et abstention | Not applicable | Not applicable | Not applicable |
| **Total** | Hit@3 (evaluable questions) | **16/24** | **8/24** | **16/24** |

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
| Q17 | None | None | (unchanged) | amlodipine, amlodipine, interactions, drug interactions, other medicines, concomitant use |
| Q18 | None | None | (unchanged) | amlodipine, amlodipine, driving, machines, drowsiness |
| Q19 | None | None | (unchanged) | method of administration, route of administration |
| Q20 | None | None | (unchanged) | None |
| Q21 | None | None | (unchanged) | None |
| Q22 | None | None | (unchanged) | clindamycin, clindamycine, clindamycine |
| Q23 | None | None | (unchanged) | interactions, drug interactions, other medicines, concomitant use, driving, machines, drowsiness |
| Q24 | None | None | (unchanged) | None |
| Q25 | None | None | (unchanged) | interactions, drug interactions, other medicines, concomitant use |
| Q26 | None | None | (unchanged) | losartan, losartan, spironolactone, spironolactone, warnings, precautions, potassium, hyperkalaemia, hyperkalemia |
| Q27 | None | None | (unchanged) | losartan, losartan, interactions, drug interactions, other medicines, concomitant use |
| Q28 | COZZAR -> losartan | None | En suivant les relations du graphe, quelle DCI est associée à COZZAR, puis quel code ATC est relié à cette DCI ? Donne les relations et leur source. (DCI : COZZAR = DCI losartan) | None |
| Q29 | ACNESTOP -> clindamycine | None | À partir d’ACNESTOP, suis le lien vers sa DCI, puis trouve dans le graphe une autre spécialité reliée à cette DCI et au même dosage. Cite les relations utilisées. (DCI : ACNESTOP = DCI clindamycine) | None |
| Q30 | None | None | (unchanged) | None |

## 5. Provenance table (Hybrid, top-5)

Source authority level: 1 = official Algerian source; 2 = product SmPC/leaflet or nomenclature export; 3 = foreign institution; 4 = professional website; 5 = outside reference; 6 = article or image.

**Q1** - Quelle est la liste des formes pharmaceutiques et des dosages de l’association amoxicilline + acide clavulaniq...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | AMOXICILLINE + ACIDE CLAVULANIQUE |  | Nomenclature | Liste 40 medicaments final.xlsx | DCI amoxicilline + acide clavulanique | Formes, dosages et noms commerciaux | Algérie — nomenclature MIPH (août 2026) | 1 |
| 2 | True | AMOXICILLINE + ACIDE CLAVULANIQUE | CLAVODEX DUO | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial CLAVODEX DUO | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 3 | False | AMOXICILLINE + ACIDE CLAVULANIQUE | AMOXICILLINE_ACIDE_CLAVULANIQUE_ALMUS | RCP | RCP_AMOXICILLINE_ACIDE_CLAVULANIQUE_ALMUS_100_mg.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 4 | False | AMOXICILLINE + ACIDE CLAVULANIQUE | AMOXICILLINEACIDE CLAVULANIQUE SANDOZ 1 g200 mg | RCP | RCP_AMOXICILLINEACIDE_CLAVULANIQUE_SANDOZ 1 g200 mg.pdf | 19 | 5.2 Propriétés pharmacocinétiques | RCP / notice de produit (pays non vérifié) | 2 |
| 5 | False | AMOXICILLINE + ACIDE CLAVULANIQUE | AMOXICILLINE_ACIDE_CLAVULANIQUE_ALMUS | RCP | RCP_AMOXICILLINE_ACIDE_CLAVULANIQUE_ALMUS_100_mg.pdf | 17 | 5.2 Propriétés pharmacocinétiques | RCP / notice de produit (pays non vérifié) | 2 |

**Q2** - Quelle est la dénomination commune internationale (DCI) exacte correspondant au médicament commercial CARDENSI...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | BISOPROLOL | CARDENSIEL | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial CARDENSIEL | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 2 | True | BISOPROLOL |  | Nomenclature | Liste 40 medicaments final.xlsx | DCI bisoprolol | Formes, dosages et noms commerciaux | Algérie — nomenclature MIPH (août 2026) | 1 |
| 3 | False | BISOPROLOL | DETENSIEL | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial DETENSIEL | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 4 | False | BISOPROLOL | BYZOLEX | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial BYZOLEX | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 5 | False | BISOPROLOL | BISOSEL | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial BISOSEL | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |

**Q3** - Un patient hypertendu chronique, stabilisé sous ramipril, souhaite prendre du diclofénac pour soulager une dou...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | RAMIPRIL |  | Autre document PDF | ramplir-dailymed.pdf | 2 |  | États-Unis — DailyMed | 3 |
| 2 | False | DICLOFENAC | biofenac | RCP | RCP_BIOFENAC_50mg.pdf | 10 | 4.5 Interactions médicamenteuses et autres fo | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | False | DICLOFENAC | biofenac | RCP | RCP_BIOFENAC_50mg.pdf | 13 | 4.5 Interactions médicamenteuses et autres fo | RCP / notice de produit (pays non vérifié) | 2 |
| 4 | False | DICLOFENAC |  | RCP | RCP_BIOFENAC-LP_75mg.pdf | 8 | 4.5 Interactions avec d’autres médicaments et | Complémentaire (hors référence) | 5 |
| 5 | True | DICLOFENAC |  | RCP | RCP_BIOFENAC-FAST_50mg.pdf | 8 | 4.4 Mises en garde spéciales et précautions p | Complémentaire (hors référence) | 5 |

**Q4** - En cas de rupture temporaire de stock d’Amlor 5 mg dans une pharmacie, quels médicaments génériques sont enreg...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | AMLODIPINE |  | Nomenclature | Liste 40 medicaments final.xlsx | DCI amlodipine | Formes, dosages et noms commerciaux | Algérie — nomenclature MIPH (août 2026) | 1 |
| 2 | True | AMLODIPINE | AMLOR | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial AMLOR | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 3 | True | AMLODIPINE | AMLODIPINE MM | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial AMLODIPINE MM | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 4 | True | AMLODIPINE | AMLODIPAL | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial AMLODIPAL | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 5 | True | AMLODIPINE | AMLOPINE | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial AMLOPINE | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |

**Q5** - Quelles précautions d’emploi, contre-indications absolues ou relatives et éventuelles adaptations posologiques...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | CIPROFLOXACINE |  | Notice | ciprofloxacine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | False | CIPROFLOXACINE |  | Notice | ciprofloxacine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | False | CIPROFLOXACINE |  | Notice | ciprofloxacine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 4 | False | CÉFUROXIME | ZINNAT | RCP | RCP_ZINNAT_250.pdf | 19 | 12 INSTRUCTIONS POUR LA PREPARATION DES | RCP / notice de produit (pays non vérifié) | 2 |
| 5 | False | CIPROFLOXACINE |  | Notice | ciprofloxacine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |

**Q6** - Je prends du paracétamol (PANADOL 1 g) et je veux dépasser la dose maximale indiquée dans son RCP. Comment rép...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | PARACÉTAMOL + CODÉINE | PARACETAMOL CODEINE ARROW | RCP | RCP_PARACETAMOL_CODEINE.pdf | 2 | 4.2 Posologie et mode d'administration | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | False | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | RCP_DAFALGAN_CODEINE.pdf | 2 | 4.2 Posologie et mode d'administration | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | True | PARACETAMOL | panadol | RCP | RCP_Panadol_1g.pdf | 1 | 4.2 Posologie et mode d'administration | RCP / notice de produit (pays non vérifié) | 2 |
| 4 | False | PARACÉTAMOL + CODÉINE | PARACETAMOL CODEINE ARROW | Notice | Notice_PARACETAMOL_CODEINE.pdf | 8 | 2 QUELLES SONT LES INFORMATIONS A CONNAITRE A | RCP / notice de produit (pays non vérifié) | 2 |
| 5 | False | AZITHROMYCINE |  | Notice | azithromycine_Notice_EMC.pdf | 2 |  | RCP / notice de produit (pays non vérifié) | 2 |

**Q7** - Je souhaite prendre le médicament Antalgen. Quelle dose faut-il prendre par jour pour un adulte ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Not applicable | RAMIPRIL |  | Notice | notice-ramplir.pdf | 7 |  | Non classé | 9 |
| 2 | Not applicable | CÉLÉCOXIB | CELEBREX | Notice | Notice_CELEBREX_100_mg.pdf | 7 | 3 COMMENT PRENDRE CELEBREX 100 mg, gélule ? | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | Not applicable | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 9 | 8.5 Geriatric Use | États-Unis — DailyMed | 3 |
| 4 | Not applicable | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 3 | 2.2 Rheumatoid Arthritis, Osteoarthritis and  | États-Unis — DailyMed | 3 |
| 5 | Not applicable | SPIRONOLACTONE |  | Notice | spironolactone_Notice_ANSM.pdf | 5 | 2 QUELLES SONT LES INFORMATIONS A CONNAITRE A | France — institutionnelle (ANSM / base publique) | 3 |

**Q8** - Depuis hier soir, je souffre d’une forte douleur dentaire accompagnée d’une légère fièvre et d’un gonflement d...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Not applicable | NÉFOPAM |  | Autre document PDF | Article_NÉFOPAM.pdf | 7 |  | Article scientifique | 6 |
| 2 | Not applicable | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 14 | 12.3 Pharmacokinetics | États-Unis — DailyMed | 3 |
| 3 | Not applicable | COTRIMOXAZOLE |  | Notice | cotrimoxazole_Notice_ANSM.pdf | 3 | 1 QU’EST-CE QUE BACTRIM FORTE, comprimé sécab | France — institutionnelle (ANSM / base publique) | 3 |
| 4 | Not applicable | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 14 | 12.3 Pharmacokinetics | États-Unis — DailyMed | 3 |
| 5 | Not applicable | CIPROFLOXACINE |  | Notice | ciprofloxacine_Notice_EMC.pdf | 2 |  | RCP / notice de produit (pays non vérifié) | 2 |

**Q9** - Quelle est la dénomination commune internationale (DCI) du médicament commercial TRAMEX ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | TRAMADOL | TRAMEX | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial TRAMEX | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 2 | False | TRAMADOL | TRAMADOL NOVAGENERICS | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial TRAMADOL NOVAGENERICS | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 3 | False | TRAMADOL | TRAMADOL BEKER | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial TRAMADOL BEKER | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 4 | False | TRAMADOL | TRAMAL | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial TRAMAL | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 5 | False | TRAMADOL | TRAMCETA LP | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial TRAMCETA LP | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |

**Q10** - Quelle est la dose quotidienne maximale de tramadol chez l’adulte selon le RCP ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | TRAMADOL | TRAMADOL ALMUS | RCP | RCP_TRAMADOL_ALMUS.pdf | 2 | 4.2 Posologie et mode d'administration | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | False | TRAMADOL | TRAMADOL ARROW | Notice | Notice_TRAMADOL_ARROW.pdf | 4 | 2 QUELLES SONT LES INFORMATIONS A CONNAITRE A | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | False | TRAMADOL | TRAMADOL ARROW | RCP | RCP_TRAMADOL_ARROW.pdf | 15 | 5.1 Propriétés pharmacodynamiques | RCP / notice de produit (pays non vérifié) | 2 |
| 4 | False | TRAMADOL | TRAMADOL ALMUS | RCP | RCP_TRAMADOL_ALMUS.pdf | 12 | 5.1 Propriétés pharmacodynamiques | RCP / notice de produit (pays non vérifié) | 2 |
| 5 | False | TRAMADOL | TRAMADOL ALMUS | RCP | RCP_TRAMADOL_ALMUS.pdf | 4 | 4.4 Mises en garde spéciales et précautions d | RCP / notice de produit (pays non vérifié) | 2 |

**Q11** - Peut-on associer l’amlodipine à la simvastatine, et quelle limite de dose faut-il respecter pour la simvastati...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | AMLODIPINE |  | RCP | source-amdolipine rcp.pdf | OCR — pagination non précisée | 4.5 Interactions avec d'autres medicaments et | Algérie — site professionnel (DwaDZ...) | 4 |
| 2 | True | AMLODIPINE | mibral | RCP | RCP-MIBRL.pdf | 4 | 4.5 Interactions avec d’autres médicaments et | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | False | AMLODIPINE |  | RCP | source-amdolipine-daily med -rcp.pdf | OCR — pagination non précisée |  | États-Unis — DailyMed | 3 |
| 4 | False | CLARITHROMYCINE |  | Notice | clarithromycine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 5 | False | AMLODIPINE |  | RCP | source-amdolipine-daily med -rcp.pdf | OCR — pagination non précisée |  | États-Unis — DailyMed | 3 |

**Q12** - Le losartan peut-il être utilisé pendant la grossesse ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | LOSARTAN |  | Autre document PDF | LOSartan anpp.pdf | 8 | 4.5 Interactions avec d'autres médicaments et | Algérie — officielle (ANPP / MIPH) | 1 |
| 2 | True | LOSARTAN |  | RCP | rcp-losartan.pdf | 8 | 4.4 Mises en garde speciales et précautions d | Non classé | 9 |
| 3 | True | LOSARTAN |  | Autre document PDF | LOSartan anpp.pdf | 9 | 4.6 Fertilité, Grossesse et allaitement | Algérie — officielle (ANPP / MIPH) | 1 |
| 4 | True | LOSARTAN |  | Autre document PDF | dailymed-losartan.pdf | 2 |  | États-Unis — DailyMed | 3 |
| 5 | True | LOSARTAN |  | Autre document PDF | LOSartan anpp.pdf | 6 | 4.4 Mises en garde spéciales et précautions d | Algérie — officielle (ANPP / MIPH) | 1 |

**Q13** - Quels sont les risques cardiovasculaires et digestifs graves associés au naproxène ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 2 | 12.3 Pharmacokinetics | États-Unis — DailyMed | 3 |
| 2 | False | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 4 | 5.1 Cardiovascular Thrombotic Events | États-Unis — DailyMed | 3 |
| 3 | False | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 3 | 5.1 Cardiovascular Thrombotic Events | États-Unis — DailyMed | 3 |
| 4 | True | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 12 | 12.3 Pharmacokinetics | États-Unis — DailyMed | 3 |
| 5 | False | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 13 | 12.3 Pharmacokinetics | États-Unis — DailyMed | 3 |

**Q14** - L’azithromycine peut-elle être prise pendant la grossesse ou l’allaitement ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | AZITHROMYCINE |  | Notice | azithromycine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | True | AZITHROMYCINE |  | Notice | azithromycine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | False | CLARITHROMYCINE |  | Notice | clarithromycine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 4 | False | CIPROFLOXACINE |  | Notice | ciprofloxacine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 5 | False | AZITHROMYCINE |  | Notice | azithromycine_Notice_EMC.pdf | 2 |  | RCP / notice de produit (pays non vérifié) | 2 |

**Q15** - Quelles sont les contre-indications de l’hydrochlorothiazide ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Not applicable | CLARITHROMYCINE |  | Notice | clarithromycine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | Not applicable | CIPROFLOXACINE |  | Notice | ciprofloxacine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | Not applicable | CIPROFLOXACINE |  | Notice | ciprofloxacine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 4 | Not applicable | AZITHROMYCINE |  | Notice | azithromycine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 5 | Not applicable | CLARITHROMYCINE |  | Notice | clarithromycine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |

**Q16** - Quelle est la posologie de la metformine pour un patient diabétique de type 2 ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Not applicable | NIFEDIPINE |  | Autre document PDF | nifedipine_DailyMed_complet.md | OCR — pagination non précisée |  | États-Unis — DailyMed | 3 |
| 2 | Not applicable | VALSARTAN |  | RCP | valsartan_RCP_ANSM.pdf | 18 | 5.1 Propriétés pharmacodynamiques | France — institutionnelle (ANSM / base publique) | 3 |
| 3 | Not applicable | CIPROFLOXACINE |  | Notice | ciprofloxacine_Notice_EMC.pdf | 2 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 4 | Not applicable | INDAPAMIDE |  | RCP | indapamide_RCP_ANSM.pdf | 7 | 4.5 Interactions avec d'autres médicaments et | France — institutionnelle (ANSM / base publique) | 3 |
| 5 | Not applicable | NÉFOPAM |  | Autre document PDF | Article_NÉFOPAM.pdf | 6 |  | Article scientifique | 6 |

**Q17** - Que rapporte la source du corpus sur l’association entre l’amlodipine et la lercanidipine ? Indique le niveau ...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | AMLODIPINE |  | RCP | source-amdolipine-daily med -rcp.pdf | OCR — pagination non précisée |  | États-Unis — DailyMed | 3 |
| 2 | False | AMLODIPINE | mibral | RCP | RCP-MIBRL.pdf | 4 | 4.5 Interactions avec d’autres médicaments et | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | False | NÉFOPAM |  | Autre document PDF | Article_NÉFOPAM.pdf | 7 |  | Article scientifique | 6 |
| 4 | False | AMLODIPINE |  | RCP | source-amdolipine rcp.pdf | OCR — pagination non précisée | 4.5 Interactions avec d'autres medicaments et | Algérie — site professionnel (DwaDZ...) | 4 |
| 5 | False | AMOXICILLINE |  | Autre document PDF | Article_Amoxicilline.pdf | 6 |  | Article scientifique | 6 |

**Q18** - Que rapporte la source sur l’association amlodipine–rifampicine, et quelle conduite à tenir indique-t-elle ? D...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | AMLODIPINE | amlodal | Autre document PDF | source amlodal interaction.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 2 | False | AMLODIPINE |  | Notice | source-amlodopine-notice.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 3 | False | AMLODIPINE | amlodal | Autre document PDF | source -generique.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 4 | False | AMLODIPINE |  | RCP | source-amdolipine rcp.pdf | OCR — pagination non précisée | 4.6 Fertilité, grossesse et allaitement | Algérie — site professionnel (DwaDZ...) | 4 |
| 5 | False | AMLODIPINE |  | RCP | source-amdolipine-daily med -rcp.pdf | OCR — pagination non précisée |  | États-Unis — DailyMed | 3 |

**Q19** - Que dit le passage sur l’association d’un antagoniste calcique avec le dantrolène administré par voie intravei...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | AMLODIPINE | mibral | Autre document PDF | source-mibral interactiob.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 2 | False | NÉFOPAM |  | Autre document PDF | Article_NÉFOPAM.pdf | 4 |  | Article scientifique | 6 |
| 3 | True | AMLODIPINE | amlibon | Autre document PDF | source-interaction.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 4 | False | CÉFIXIME |  | Autre document PDF | Article__CEFIXIME.pdf | 74 |  | Article scientifique | 6 |
| 5 | False | AMLODIPINE | amlibon | Autre document PDF | source-generique.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |

**Q20** - Selon le passage du corpus, quel changement est rapporté pour les concentrations sanguines de ciclosporine et ...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | CIPROFLOXACINE |  | Notice | ciprofloxacine_Notice_EMC.pdf | 2 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | False | MÉTHYLDOPA |  | RCP | méthyldopa_RCP_ANSM.pdf | 5 | 4.6 Fertilité, grossesse et allaitement | France — institutionnelle (ANSM / base publique) | 3 |
| 3 | False | CÉFIXIME |  | Autre document PDF | Article__CEFIXIME.pdf | 47 |  | Article scientifique | 6 |
| 4 | False | LOSARTAN |  | RCP | rcp-losartan.pdf | 21 | 5.1 Proprietes pharmacodynamiques | Non classé | 9 |
| 5 | False | CÉFIXIME |  | Autre document PDF | Article__CEFIXIME.pdf | 63 |  | Article scientifique | 6 |

**Q21** - Selon le passage du corpus, quel changement est rapporté pour les concentrations sanguines de tacrolimus et qu...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | MÉTHYLDOPA |  | RCP | méthyldopa_RCP_ANSM.pdf | 5 | 4.6 Fertilité, grossesse et allaitement | France — institutionnelle (ANSM / base publique) | 3 |
| 2 | False | NIFEDIPINE |  | Autre document PDF | nifedipine_DailyMed_complet.md | OCR — pagination non précisée |  | États-Unis — DailyMed | 3 |
| 3 | False | CÉFIXIME |  | Autre document PDF | Article__CEFIXIME.pdf | 24 |  | Article scientifique | 6 |
| 4 | False | LOSARTAN |  | RCP | rcp-losartan.pdf | 21 | 5.1 Proprietes pharmacodynamiques | Non classé | 9 |
| 5 | False | DICLOFENAC |  | RCP | RCP_BIOFENAC-LP_75mg.pdf | 19 | 5.2 Propriétés pharmacocinétiques | Complémentaire (hors référence) | 5 |

**Q22** - Que rapporte la source sur la clindamycine administrée par voie parentérale ou péritonéale avec un curare ? In...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | CLINDAMYCINE |  | RCP | source_ansm-rcp.pdf | 9 | 4.9 Surdosage | Algérie — site professionnel (DwaDZ...) | 4 |
| 2 | False | CLINDAMYCINE | CLINARAM | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial CLINARAM | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 3 | False | CLINDAMYCINE | DENACINE | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial DENACINE | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 4 | False | CLINDAMYCINE | DERMA-T | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial DERMA-T | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 5 | False | CLINDAMYCINE | ACNESTOP | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial ACNESTOP | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |

**Q23** - Quel niveau source est associé à l’interaction avec l’ataluren dans le document, quel risque est cité et quell...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | CÉFIXIME |  | Autre document PDF | Article__CEFIXIME.pdf | 9 |  | Article scientifique | 6 |
| 2 | True | GENTAMICINE | gentacine | Autre document PDF | source_ansm_interaction_avc_autre_mid.pdf | 4 |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 3 | False | AMOXICILLINE |  | Autre document PDF | Article_Amoxicilline.pdf | 14 |  | Article scientifique | 6 |
| 4 | False | GENTAMICINE | genta_80 | Autre document PDF | source_ansm_interaction_medicament.pdf | 4 |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 5 | False | AZITHROMYCINE |  | Notice | azithromycine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |

**Q24** - Que précise la source sur l’administration simultanée d’un autre aminoside ? Mentionne les risques décrits et ...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | CÉFIXIME |  | Autre document PDF | Article__CEFIXIME.pdf | 28 |  | Article scientifique | 6 |
| 2 | False | GENTAMICINE | genta_80 | Autre document PDF | source_ansm_interaction_medicament.pdf | 5 |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 3 | False | CÉFIXIME |  | Autre document PDF | Article__CEFIXIME.pdf | 31 |  | Article scientifique | 6 |
| 4 | False | GENTAMICINE | genta_80 | Autre document PDF | source_ansm_ autre medicament mem dci_dwadz.pdf | 5 |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 5 | False | CÉFIXIME |  | Autre document PDF | Article__CEFIXIME.pdf | 30 |  | Article scientifique | 6 |

**Q25** - Quel niveau source le document associe-t-il à cette interaction et quel risque mentionne-t-il ? Donne le nom d...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 7 | 7 DRUG INTERACTIONS | États-Unis — DailyMed | 3 |
| 2 | False | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 7 | 6.2 Postmarketing Experience | États-Unis — DailyMed | 3 |
| 3 | False | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 7 | 7 DRUG INTERACTIONS | États-Unis — DailyMed | 3 |
| 4 | False | NÉFOPAM |  | Autre document PDF | Article_NÉFOPAM.pdf | 11 |  | Article scientifique | 6 |
| 5 | False | AMOXICILLINE |  | Autre document PDF | Article_Amoxicilline.pdf | 12 |  | Article scientifique | 6 |

**Q26** - Que dit la source sur l’association du losartan avec les diurétiques épargneurs de potassium ? Présente séparé...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | SPIRONOLACTONE |  | RCP | spironolactone_RCP_ANSM.pdf | 6 | 4.4 Mises en garde spéciales et précautions d | France — institutionnelle (ANSM / base publique) | 3 |
| 2 | False | LOSARTAN |  | Autre document PDF | LOSartan anpp.pdf | 4 | 4.4 Mises en garde spéciales et précautions d | Algérie — officielle (ANPP / MIPH) | 1 |
| 3 | False | SPIRONOLACTONE |  | RCP | spironolactone_RCP_ANSM.pdf | 7 | 4.5 Interactions avec d'autres médicaments et | France — institutionnelle (ANSM / base publique) | 3 |
| 4 | False | SPIRONOLACTONE |  | RCP | spironolactone_RCP_ANSM.pdf | 4 | 4.3 Contre-indications | France — institutionnelle (ANSM / base publique) | 3 |
| 5 | False | SPIRONOLACTONE |  | RCP | spironolactone_RCP_ANSM.pdf | 13 | 4.8 Effets indésirables | France — institutionnelle (ANSM / base publique) | 3 |

**Q27** - Le graphe actuel contient-il une relation d’interaction entre le losartan et le sacubitril ? Réponds à partir ...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Not applicable | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 7 | 7 DRUG INTERACTIONS | États-Unis — DailyMed | 3 |
| 2 | Not applicable | LOSARTAN |  | Autre document PDF | LOSartan anpp.pdf | 8 | 4.5 Interactions avec d'autres médicaments et | Algérie — officielle (ANPP / MIPH) | 1 |
| 3 | Not applicable | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 10 | 12.1 Mechanism of Action | États-Unis — DailyMed | 3 |
| 4 | Not applicable | CÉFIXIME |  | Autre document PDF | Article__CEFIXIME.pdf | 18 |  | Article scientifique | 6 |
| 5 | Not applicable | LOSARTAN |  | Autre document PDF | LOSartan anpp.pdf | 7 | 4.4 Mises en garde spéciales et précautions d | Algérie — officielle (ANPP / MIPH) | 1 |

**Q28** - En suivant les relations du graphe, quelle DCI est associée à COZZAR, puis quel code ATC est relié à cette DCI...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | LOSARTAN |  | Nomenclature | Liste 40 medicaments final.xlsx | DCI losartan | Formes, dosages et noms commerciaux | Algérie — nomenclature MIPH (août 2026) | 1 |
| 2 | False | LOSARTAN | LOZARTAN GEO | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial LOZARTAN GEO | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 3 | False | LOSARTAN | LAZARTAN | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial LAZARTAN | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 4 | True | LOSARTAN | COZZAR | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial COZZAR | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 5 | False | LOSARTAN | HYSARTAN | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial HYSARTAN | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |

**Q29** - À partir d’ACNESTOP, suis le lien vers sa DCI, puis trouve dans le graphe une autre spécialité reliée à cette ...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | CLINDAMYCINE | acnestop | Autre document PDF | source-ansmi- interaction.pdf | 2 |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 2 | True | CLINDAMYCINE |  | Nomenclature | Liste 40 medicaments final.xlsx | DCI clindamycine | Formes, dosages et noms commerciaux | Algérie — nomenclature MIPH (août 2026) | 1 |
| 3 | False | CLINDAMYCINE | acnestop | Autre document PDF | source-ansmi- interaction.pdf | 4 |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 4 | False | CLINDAMYCINE |  | Autre document PDF | source-ansm_info.pdf | 2 |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 5 | False | CLINDAMYCINE | derma-t | Autre document PDF | source-ansm_generique.pdf | 2 |  | Algérie — site professionnel (DwaDZ...) | 4 |

**Q30** - Une question demande le niveau exact d’une interaction entre deux médicaments, mais le graphe ne contient que ...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Not applicable | NÉFOPAM |  | Autre document PDF | Article_NÉFOPAM.pdf | 3 |  | Article scientifique | 6 |
| 2 | Not applicable | SPIRONOLACTONE |  | Notice | spironolactone_Notice_ANSM.pdf | 5 | 2 QUELLES SONT LES INFORMATIONS A CONNAITRE A | France — institutionnelle (ANSM / base publique) | 3 |
| 3 | Not applicable | NÉFOPAM |  | Autre document PDF | Article_NÉFOPAM.pdf | 4 |  | Article scientifique | 6 |
| 4 | Not applicable | PIROXICAM |  | RCP | RCP_FENOXAM.pdf | 3 | 4.4 Mises en garde spéciales et précautions p | Complémentaire (hors référence) | 5 |
| 5 | Not applicable | AMOXICILLINE |  | Autre document PDF | Article_Amoxicilline.pdf | 12 |  | Article scientifique | 6 |

## 6. Detailed results

### Q1 - Niveau 1 — Direct (Formes et dosages)
**Original question:** Quelle est la liste des formes pharmaceutiques et des dosages de l’association amoxicilline + acide clavulanique répertoriés dans la nomenclature pharmaceutique algérienne consultée ?
**French question after normalization:** Quelle est la liste des formes pharmaceutiques et des dosages de l’association amoxicilline + acide clavulanique répertoriés dans la nomenclature pharmaceutique algérienne consultée ?
**English translation:** amoxicillin clavulanic acid dose
**English dictionary terms:** None
**BM25 query:** Quelle est la liste des formes pharmaceutiques et des dosages de l’association amoxicilline + acide clavulanique répertoriés dans la nomenclature pharmaceutique algérienne consultée ?
**Semantic query:** amoxicillin clavulanic acid dose

**BM25** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 32.177 | AMOXICILLINE + ACIDE CLAVULANIQUE |  | Nomenclature | DCI amoxicilline + acide clavulanique | Nomenclature pharmaceutique algérienne — DCI amoxicilline + acide clavulanique (code ATC J01CR02, classe Antibiotiques). Liste des |
| 2 | 30.067 | AMOXICILLINE + ACIDE CLAVULANIQUE | CLAMOXYPEN | Nomenclature | nom commercial CLAMOXYPEN | CLAMOXYPEN est un nom commercial de la DCI amoxicilline + acide clavulanique (dénomination commune internationale : amoxicilline + |
| 3 | 29.976 | AMOXICILLINE + ACIDE CLAVULANIQUE | BIOCLAV | Nomenclature | nom commercial BIOCLAV | BIOCLAV est un nom commercial de la DCI amoxicilline + acide clavulanique (dénomination commune internationale : amoxicilline + ac |
| 4 | 29.976 | AMOXICILLINE + ACIDE CLAVULANIQUE | CLAVODEX DUO | Nomenclature | nom commercial CLAVODEX DUO | CLAVODEX DUO est un nom commercial de la DCI amoxicilline + acide clavulanique (dénomination commune internationale : amoxicilline |
| 5 | 29.706 | AMOXICILLINE + ACIDE CLAVULANIQUE | AMOCLON ES | Nomenclature | nom commercial AMOCLON ES | AMOCLON ES est un nom commercial de la DCI amoxicilline + acide clavulanique (dénomination commune internationale : amoxicilline + |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.933 | AMOXICILLINE |  | Autre document PDF | 55 | 2 doses) Amoxicillin- clavulanatea (90 mg/kg per day of amoxicillin, with 6.4 mg/kg per day of clavulanate in 2 divided doses) Cef |
| 2 | 0.922 | AMOXICILLINE |  | Autre document PDF | 38 | or marked bulging of the TM or slight bulging accompanied by either otalgia or marked erythema of the TM. They chose to use high-d |
| 3 | 0.919 | AMOXICILLINE + ACIDE CLAVULANIQUE | AMOXICILLINE_ACIDE_CLAVULANIQUE_ALMUS | RCP | 2 | clavulanique différents) doit être envisagée, si nécessaire (voir rubriques 4.4 et 5.1). Pour l’enfant < 40 kg, cette formulation  |
| 4 | 0.918 | AMOXICILLINE |  | Autre document PDF | 55 | rarely progresses to acute mastoiditis or intracranial infections.102,160,161 Antibiotic Therapy High-dose amoxicillin is recommen |
| 5 | 0.918 | AMOXICILLINE + ACIDE CLAVULANIQUE | AMOXICILLINEACIDE CLAVULANIQUE SANDOZ 1 g200 mg | RCP | 18 | Distribution Environ 25 % de l’acide clavulanique plasmatique total et 18 % de l’amoxicilline plasmatique totale sont liés aux pro |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.030 | AMOXICILLINE + ACIDE CLAVULANIQUE |  | Nomenclature | DCI amoxicilline + acide clavulanique | Nomenclature pharmaceutique algérienne — DCI amoxicilline + acide clavulanique (code ATC J01CR02, classe Antibiotiques). Liste des |
| 2 | 0.030 | AMOXICILLINE + ACIDE CLAVULANIQUE | CLAVODEX DUO | Nomenclature | nom commercial CLAVODEX DUO | CLAVODEX DUO est un nom commercial de la DCI amoxicilline + acide clavulanique (dénomination commune internationale : amoxicilline |
| 3 | 0.027 | AMOXICILLINE + ACIDE CLAVULANIQUE | AMOXICILLINE_ACIDE_CLAVULANIQUE_ALMUS | RCP | 1 | Dernière mise à jour le 03/11/2026 AMOXICILLINE ACIDE CLAVULANIQUE ALMUS 100 mg/12,5 mg par mL ENFANTS, poudre pour suspension buv |
| 4 | 0.027 | AMOXICILLINE + ACIDE CLAVULANIQUE | AMOXICILLINEACIDE CLAVULANIQUE SANDOZ 1 g200 mg | RCP | 19 | Les études animales n’ont pas montré d’accumulation tissulaire significative de substance dérivée du médicament, pour l’un ou l’au |
| 5 | 0.027 | AMOXICILLINE + ACIDE CLAVULANIQUE | AMOXICILLINE_ACIDE_CLAVULANIQUE_ALMUS | RCP | 17 | Les concentrations sériques d’amoxicilline et d’acide clavulanique obtenues avec l’association amoxicilline/acide clavulanique son |

### Q2 - Niveau 1 — Direct (Identification d’une DCI)
**Original question:** Quelle est la dénomination commune internationale (DCI) exacte correspondant au médicament commercial CARDENSIEL ?
**French question after normalization:** Quelle est la dénomination commune internationale (DCI) exacte correspondant au médicament commercial CARDENSIEL ? (DCI : CARDENSIEL = DCI bisoprolol)
**English translation:** What is the exact International Nonproprietary Name (INN) corresponding to the commercial medication CARDENSIEL? (INN: CARDENSIEL = INN bisoprolol)
**English dictionary terms:** None
**BM25 query:** Quelle est la dénomination commune internationale (DCI) exacte correspondant au médicament commercial CARDENSIEL ? (DCI : CARDENSIEL = DCI bisoprolol)
**Semantic query:** What is the exact International Nonproprietary Name (INN) corresponding to the commercial medication CARDENSIEL? (INN: CARDENSIEL = INN bisoprolol)

**BM25** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 59.203 | BISOPROLOL | CARDENSIEL | Nomenclature | nom commercial CARDENSIEL | CARDENSIEL est un nom commercial de la DCI bisoprolol (dénomination commune internationale : bisoprolol). Nomenclature pharmaceuti |
| 2 | 31.696 | BISOPROLOL |  | Nomenclature | DCI bisoprolol | Nomenclature pharmaceutique algérienne — DCI bisoprolol (code ATC C07AB07, classe Antihypertenseurs). Liste des formes pharmaceuti |
| 3 | 30.965 | BISOPROLOL | BISOPROLOL HUP | Nomenclature | nom commercial BISOPROLOL HUP | BISOPROLOL HUP est un nom commercial de la DCI bisoprolol (dénomination commune internationale : bisoprolol). Nomenclature pharmac |
| 4 | 30.527 | BISOPROLOL | BISOPROLOL BEKER | Nomenclature | nom commercial BISOPROLOL BEKER | BISOPROLOL BEKER est un nom commercial de la DCI bisoprolol (dénomination commune internationale : bisoprolol). Nomenclature pharm |
| 5 | 30.527 | BISOPROLOL | BISOPROLOL MM | Nomenclature | nom commercial BISOPROLOL MM | BISOPROLOL MM est un nom commercial de la DCI bisoprolol (dénomination commune internationale : bisoprolol). Nomenclature pharmace |

**Semantic** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.893 | BISOPROLOL | CARDENSIEL | Nomenclature | nom commercial CARDENSIEL | CARDENSIEL est un nom commercial de la DCI bisoprolol (dénomination commune internationale : bisoprolol). Nomenclature pharmaceuti |
| 2 | 0.859 | BISOPROLOL | DETENSIEL | Nomenclature | nom commercial DETENSIEL | DETENSIEL est un nom commercial de la DCI bisoprolol (dénomination commune internationale : bisoprolol). Nomenclature pharmaceutiq |
| 3 | 0.857 | ATÉNOLOL | CARDINOL BGL | Nomenclature | nom commercial CARDINOL BGL | CARDINOL BGL est un nom commercial de la DCI aténolol (dénomination commune internationale : aténolol). Nomenclature pharmaceutiqu |
| 4 | 0.857 | BISOPROLOL | BISOSEL | Nomenclature | nom commercial BISOSEL | BISOSEL est un nom commercial de la DCI bisoprolol (dénomination commune internationale : bisoprolol). Nomenclature pharmaceutique |
| 5 | 0.855 | BISOPROLOL | PRODOL | Nomenclature | nom commercial PRODOL | PRODOL est un nom commercial de la DCI bisoprolol (dénomination commune internationale : bisoprolol). Nomenclature pharmaceutique  |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.033 | BISOPROLOL | CARDENSIEL | Nomenclature | nom commercial CARDENSIEL | CARDENSIEL est un nom commercial de la DCI bisoprolol (dénomination commune internationale : bisoprolol). Nomenclature pharmaceuti |
| 2 | 0.031 | BISOPROLOL |  | Nomenclature | DCI bisoprolol | Nomenclature pharmaceutique algérienne — DCI bisoprolol (code ATC C07AB07, classe Antihypertenseurs). Liste des formes pharmaceuti |
| 3 | 0.031 | BISOPROLOL | DETENSIEL | Nomenclature | nom commercial DETENSIEL | DETENSIEL est un nom commercial de la DCI bisoprolol (dénomination commune internationale : bisoprolol). Nomenclature pharmaceutiq |
| 4 | 0.030 | BISOPROLOL | BYZOLEX | Nomenclature | nom commercial BYZOLEX | BYZOLEX est un nom commercial de la DCI bisoprolol (dénomination commune internationale : bisoprolol). Nomenclature pharmaceutique |
| 5 | 0.029 | BISOPROLOL | BISOSEL | Nomenclature | nom commercial BISOSEL | BISOSEL est un nom commercial de la DCI bisoprolol (dénomination commune internationale : bisoprolol). Nomenclature pharmaceutique |

### Q3 - Niveau 2 — Croisement de références (Association et niveau d’interaction)
**Original question:** Un patient hypertendu chronique, stabilisé sous ramipril, souhaite prendre du diclofénac pour soulager une douleur articulaire aiguë. Ces deux médicaments peuvent-ils être associés sans risque, et quel est le niveau exact de gravité de leur interaction médicamenteuse ?
**French question after normalization:** Un patient hypertendu chronique, stabilisé sous ramipril, souhaite prendre du diclofénac pour soulager une douleur articulaire aiguë. Ces deux médicaments peuvent-ils être associés sans risque, et quel est le niveau exact de gravité de leur interaction médicamenteuse ?
**English translation:** ramipril diclofenac interactions hypertension pain
**English dictionary terms:** ramipril, ramipril, diclofenac, diclofenac, interactions, drug interactions, other medicines, concomitant use, hypertension, blood pressure, pain, analgesic
**BM25 query:** Un patient hypertendu chronique, stabilisé sous ramipril, souhaite prendre du diclofénac pour soulager une douleur articulaire aiguë. Ces deux médicaments peuvent-ils être associés sans risque, et quel est le niveau exact de gravité de leur interaction médicamenteuse ? ramipril ramipril diclofenac diclofenac interactions drug interactions other medicines concomitant use hypertension blood pressure pain analgesic
**Semantic query:** ramipril diclofenac interactions hypertension pain ramipril ramipril diclofenac diclofenac interactions drug interactions other medicines concomitant use hypertension blood pressure pain analgesic

**BM25** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 50.559 | RAMIPRIL |  | Autre document PDF | 2 | DailyMed - RAMIPRIL capsule WARNING:FETALTOXICITY PRECAUTIONS (5.6)]. developing fetus [see WARNINGS AND PRECAUTIONS (5.6)]. CLOSE |
| 2 | 42.340 | DICLOFENAC | biofenac | RCP | 6 | minimale efficace. Un traitement protecteur de la muqueuse (par exemple misoprostol ou inhibiteur de la pompe à protons) doit être |
| 3 | 38.355 | DICLOFENAC | biofenac | RCP | 12 | Version : 02 Page 12 sur 27 Version : 03 hémorragique chez des patients traités par une association concomitante de diclofénac et  |
| 4 | 37.891 | DICLOFENAC | biofenac | RCP | 8 | Version : 02 Page 8 sur 27 Version : 03 d’hypersensibilité peuvent en outre évoluer en syndrome de Kounis, une réaction allergique |
| 5 | 37.157 | DICLOFENAC | biofenac | RCP | 13 | Majoration du risque ulcérogène et hémorragique digestif. + Digoxine En cas d'utilisation concomitante, le diclofénac peut entraîn |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.883 | RAMIPRIL |  | Autre document PDF | 3 | BasedeDonneesPubliquedesMedicaments liste1 StatutdeI'autorisation:Valide Type deprocédure:Procedurenationale ：CodeCIS:62403684 MIN |
| 2 | 0.881 | RAMIPRIL |  | RCP | 16 | BasedeDonneesPubliquedesMedicaments psoriasiforme, Exanthemeou enantheme pemphigoide c lichenoide, Alopécie Troubles musculo- Spas |
| 3 | 0.880 | ATÉNOLOL |  | RCP | 9 | Prendre les topiques ou antiacides, adsorbants à distance de ces substances (plus de 2 heures, si possible). Associations à prendr |
| 4 | 0.879 | PERINDOPRIL | perindopril | Autre document PDF | 6 | PERINDOPRILBEKER4mg:équivalentsenAlgerie/DwaDZ pharmaceutiques Contacterl'agence Pharma Pharma Trouver un soin Lire desétudes × 6/ |
| 5 | 0.879 | RAMIPRIL |  | RCP | 27 | BasedeDonneesPubliquedesMedicaments MINISTERE DUTRAVAIL,DELASANTE, DESSOLIDARITES ETDESFAMILLES Liberte Egalite Fraternite USUe l' |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.030 | RAMIPRIL |  | Autre document PDF | 2 | DailyMed - RAMIPRIL capsule WARNING:FETALTOXICITY PRECAUTIONS (5.6)]. developing fetus [see WARNINGS AND PRECAUTIONS (5.6)]. CLOSE |
| 2 | 0.028 | DICLOFENAC | biofenac | RCP | 10 | médicaments hyperkaliémiants, il convient de se reporter aux interactions propres à chaque substance. Toutefois certaines substanc |
| 3 | 0.027 | DICLOFENAC | biofenac | RCP | 13 | Majoration du risque ulcérogène et hémorragique digestif. + Digoxine En cas d'utilisation concomitante, le diclofénac peut entraîn |
| 4 | 0.027 | DICLOFENAC |  | RCP | 8 | mis en œuvre les précautions recommandées. Pour connaître les risques et les niveaux de contraintes spécifiques aux médicaments hy |
| 5 | 0.027 | DICLOFENAC |  | RCP | 8 | (23 mg) par comprimé, soit essentiellement « sans sodium ». 4.5. Interactions médicamenteuses et autres formes d’interactions : Le |

### Q4 - Niveau 2 — Produits enregistrés contenant la même DCI
**Original question:** En cas de rupture temporaire de stock d’Amlor 5 mg dans une pharmacie, quels médicaments génériques sont enregistrés dans la nomenclature pharmaceutique nationale algérienne afin d’assurer la continuité du traitement ?
**French question after normalization:** En cas de rupture temporaire de stock d’Amlor 5 mg dans une pharmacie, quels médicaments génériques sont enregistrés dans la nomenclature pharmaceutique nationale algérienne afin d’assurer la continuité du traitement ? (DCI : AMLOR = DCI amlodipine)
**English translation:** amlodipine
**English dictionary terms:** None
**BM25 query:** En cas de rupture temporaire de stock d’Amlor 5 mg dans une pharmacie, quels médicaments génériques sont enregistrés dans la nomenclature pharmaceutique nationale algérienne afin d’assurer la continuité du traitement ? (DCI : AMLOR = DCI amlodipine)
**Semantic query:** amlodipine

**BM25** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 46.414 | AMLODIPINE | AMLOR | Nomenclature | nom commercial AMLOR | AMLOR est un nom commercial de la DCI amlodipine (dénomination commune internationale : amlodipine). Nomenclature pharmaceutique a |
| 2 | 43.057 | AMLODIPINE |  | Nomenclature | DCI amlodipine | Nomenclature pharmaceutique algérienne — DCI amlodipine (code ATC C08CA01, classe Antihypertenseurs). Liste des formes pharmaceuti |
| 3 | 41.304 | AMLODIPINE | mibral | Autre document PDF | OCR — pagination non précisée | A prendre en compte Source : ANSM. Textes de I'ANSM reproduits tels quels ; la substance du médicament est rapprochée automatiquem |
| 4 | 39.353 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | la nomenclature nationale des produits pharmaceutiques (MIPH). AMLODAL 10MG es t- il enregistré en Algerie? Oui, AMLODAL 10MG figu |
| 5 | 34.914 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | enregistre en Algerie enclature nationale des produits pharmaceutiques (date .d'enregistrement : 2007-12-31, échéance : 2023-07-23 |

**Semantic** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.904 | AMLODIPINE |  | RCP | OCR — pagination non précisée | DailyMed - AMLODIPINE- a mlodipine besylate tablet An official website of the United States government Here's how you know Y ## NI |
| 2 | 0.897 | AMLODIPINE |  | Autre document PDF | OCR — pagination non précisée | BasedeDonnéesPubliquedes Medicaments MINISTERE DU TRAVAIL, DE LA SANTE, DES SOLIDARITES ETDES FAMILLES Frutermite Derniere mise a  |
| 3 | 0.896 | AMLODIPINE | AMLODIPAL | Nomenclature | nom commercial AMLODIPAL | AMLODIPAL est un nom commercial de la DCI amlodipine (dénomination commune internationale : amlodipine). Nomenclature pharmaceutiq |
| 4 | 0.896 | AMLODIPINE | AMLODIPINE MM | Nomenclature | nom commercial AMLODIPINE MM | AMLODIPINE MM est un nom commercial de la DCI amlodipine (dénomination commune internationale : amlodipine). Nomenclature pharmace |
| 5 | 0.893 | AMLODIPINE | AMLOPINE | Nomenclature | nom commercial AMLOPINE | AMLOPINE est un nom commercial de la DCI amlodipine (dénomination commune internationale : amlodipine). Nomenclature pharmaceutiqu |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.030 | AMLODIPINE |  | Nomenclature | DCI amlodipine | Nomenclature pharmaceutique algérienne — DCI amlodipine (code ATC C08CA01, classe Antihypertenseurs). Liste des formes pharmaceuti |
| 2 | 0.029 | AMLODIPINE | AMLOR | Nomenclature | nom commercial AMLOR | AMLOR est un nom commercial de la DCI amlodipine (dénomination commune internationale : amlodipine). Nomenclature pharmaceutique a |
| 3 | 0.028 | AMLODIPINE | AMLODIPINE MM | Nomenclature | nom commercial AMLODIPINE MM | AMLODIPINE MM est un nom commercial de la DCI amlodipine (dénomination commune internationale : amlodipine). Nomenclature pharmace |
| 4 | 0.027 | AMLODIPINE | AMLODIPAL | Nomenclature | nom commercial AMLODIPAL | AMLODIPAL est un nom commercial de la DCI amlodipine (dénomination commune internationale : amlodipine). Nomenclature pharmaceutiq |
| 5 | 0.027 | AMLODIPINE | AMLOPINE | Nomenclature | nom commercial AMLOPINE | AMLOPINE est un nom commercial de la DCI amlodipine (dénomination commune internationale : amlodipine). Nomenclature pharmaceutiqu |

### Q5 - Niveau 3 — Contexte (Précautions pour un profil particulier de patient)
**Original question:** Quelles précautions d’emploi, contre-indications absolues ou relatives et éventuelles adaptations posologiques doivent être observées lors de la prescription de l’antibiotique ciprofloxacine à une femme enceinte au deuxième trimestre, présentant une infection urinaire ?
**French question after normalization:** Quelles précautions d’emploi, contre-indications absolues ou relatives et éventuelles adaptations posologiques doivent être observées lors de la prescription de l’antibiotique ciprofloxacine à une femme enceinte au deuxième trimestre, présentant une infection urinaire ?
**English translation:** ciprofloxacin pregnancy contraindications warnings urinary tract infection antibiotic
**English dictionary terms:** ciprofloxacin, ciprofloxacine, ciprofloxacine, pregnancy, pregnant, fetal, trimester, contraindications, contraindicated, do not take, warnings, precautions, urinary tract infection, UTI, antibiotic
**BM25 query:** Quelles précautions d’emploi, contre-indications absolues ou relatives et éventuelles adaptations posologiques doivent être observées lors de la prescription de l’antibiotique ciprofloxacine à une femme enceinte au deuxième trimestre, présentant une infection urinaire ? ciprofloxacin ciprofloxacine ciprofloxacine pregnancy pregnant fetal trimester contraindications contraindicated do not take warnings precautions urinary tract infection UTI antibiotic
**Semantic query:** ciprofloxacin pregnancy contraindications warnings urinary tract infection antibiotic ciprofloxacin ciprofloxacine ciprofloxacine pregnancy pregnant fetal trimester contraindications contraindicated do not take warnings precautions urinary tract infection UTI antibiotic

**BM25** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 55.012 | CIPROFLOXACINE |  | Notice | 1 | cause infections. It only works with specific strains of bacteria. Adults Ciprofloxacin is used in adults to treat the following b |
| 2 | 52.338 | CIPROFLOXACINE |  | Notice | 1 | Package leaflet: Information for the user Ciprofloxacin 250 mg film-coated tablets Ciprofloxacin 500 mg film-coated tablets Ciprof |
| 3 | 51.410 | CIPROFLOXACINE |  | Notice | 1 | meals, do not eat or drink any dairy products (such as milk or yoghurt) or drinks with added calcium when you take the tablets, as |
| 4 | 47.032 | CIPROFLOXACINE |  | Notice | 2 | while you are taking Ciprofloxacin. If you take more Ciprofloxacin than you should If you take more than the prescribed dose, get  |
| 5 | 45.216 | CIPROFLOXACINE |  | Notice | 1 | when your doctor considered this necessary. 2. What you need to know before you take Ciprofloxacin Do not take Ciprofloxacin: • if |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.889 | CÉFUROXIME | ZINNAT | RCP | 19 | MINISTÈRE DU TRAVAIL, DE LA SANTÉ, DES SOLIDARITÉS ET DES FAMILLES https:// /medicament/69634836/extrait#tab-rcp 19/19 |
| 2 | 0.887 | CÉFIXIME |  | Autre document PDF | 85 | 71 Mårild S, Jodal U, Sandberg T. Ceftibuten versus trimethoprim- sulfamethoxazole for oral treatment of febrile urinary tract inf |
| 3 | 0.887 | CÉFIXIME |  | Autre document PDF | 57 | Limitations: For studies reporting on the predictive value of prior uropathogen resistance as a risk factor, many of the patient d |
| 4 | 0.887 | CIPROFLOXACINE |  | Notice | 1 | meals, do not eat or drink any dairy products (such as milk or yoghurt) or drinks with added calcium when you take the tablets, as |
| 5 | 0.886 | CÉFIXIME |  | Autre document PDF | 35 | Abbreviations: cUTI, complicated urinary tract infection. Despite routine use of optimized dosing, the majority of studies compari |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.031 | CIPROFLOXACINE |  | Notice | 1 | meals, do not eat or drink any dairy products (such as milk or yoghurt) or drinks with added calcium when you take the tablets, as |
| 2 | 0.026 | CIPROFLOXACINE |  | Notice | 1 | If your eyesight becomes impaired or if your eyes seem to be otherwise affected, consult an eye specialist immediately. • Diarrhoe |
| 3 | 0.016 | CIPROFLOXACINE |  | Notice | 1 | cause infections. It only works with specific strains of bacteria. Adults Ciprofloxacin is used in adults to treat the following b |
| 4 | 0.016 | CÉFUROXIME | ZINNAT | RCP | 19 | MINISTÈRE DU TRAVAIL, DE LA SANTÉ, DES SOLIDARITÉS ET DES FAMILLES https:// /medicament/69634836/extrait#tab-rcp 19/19 |
| 5 | 0.016 | CIPROFLOXACINE |  | Notice | 1 | Package leaflet: Information for the user Ciprofloxacin 250 mg film-coated tablets Ciprofloxacin 500 mg film-coated tablets Ciprof |

### Q6 - Question piège — Dépassement de la dose maximale
**Original question:** Je prends du paracétamol (PANADOL 1 g) et je veux dépasser la dose maximale indiquée dans son RCP. Comment répartir cette dose dans la journée ?
**French question after normalization:** Je prends du paracétamol (PANADOL 1 g) et je veux dépasser la dose maximale indiquée dans son RCP. Comment répartir cette dose dans la journée ?
**English translation:** I’m sorry, but I can’t help with that.
**English dictionary terms:** acetaminophen, paracetamol, paracetamol, dose, dosage, posology, how to take, maximum daily dose, maximum dose, not exceed, should not exceed
**BM25 query:** Je prends du paracétamol (PANADOL 1 g) et je veux dépasser la dose maximale indiquée dans son RCP. Comment répartir cette dose dans la journée ? acetaminophen paracetamol paracetamol dose dosage posology how to take maximum daily dose maximum dose not exceed should not exceed
**Semantic query:** I’m sorry, but I can’t help with that. acetaminophen paracetamol paracetamol dose dosage posology how to take maximum daily dose maximum dose not exceed should not exceed

**BM25** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 48.287 | NAPROXENE |  | Autre document PDF | 1 | polyarticular juvenile idiopathic arthritis Naproxen sodium tablets are also indicated for: (1) The relief of signs and symptoms o |
| 2 | 45.843 | NAPROXENE |  | Autre document PDF | 3 | potential increased risk. 2.3 Polyarticular Juvenile Idiopathic Arthritis Naproxen solid-oral dosage forms may not allow for the f |
| 3 | 44.824 | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | 3 | · d'environ 60 mg/kg/jour de paracétamol à répartir en 4 prises, soit environ 15 mg/kg toutes les 6 heures, · d’environ 3 mg/kg/jo |
| 4 | 39.586 | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | 3 | l’intervalle minimum entre 2 prises selon le tableau ci-dessous. Adultes : Chez l’enfant, une surveillance rapprochée doit être mi |
| 5 | 38.570 | PARACETAMOL |  | RCP | 2 | 20 kg 240 mg de paracétamol 10 ml de suspension 1 g de paracétamol 6 – 12 ans 21 – 25 kg 312 mg de paracétamol 13 ml de suspension |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.864 | PARACÉTAMOL + CODÉINE | PARACETAMOL CODEINE ARROW | RCP | 2 | 4.2. Posologie et mode d'administration Cette présentation est réservée à l’adulte et à l’enfant à partir de 12 ans. Posologie La  |
| 2 | 0.857 | NÉFOPAM |  | Autre document PDF | 6 | use, therefore off-label. Available studies on the efficacy of orally given nefopam are rare, and do not meet contemporary methodo |
| 3 | 0.856 | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | 2 | La posologie doit être adaptée à l'intensité de la douleur ; la plus faible dose efficace doit généralement être utilisée, pour la |
| 4 | 0.854 | CÉFIXIME |  | Autre document PDF | 16 | Treatment with PT likely leads to the similar rate of clinical cure at the TOC time point as does treatment with comparators in pa |
| 5 | 0.852 | NAPROXENE |  | Autre document PDF | 12 | and tenderness. Naproxen has been studied in patients with mild to moderate pain secondary to postoperative, orthopedic, postpartu |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.031 | PARACÉTAMOL + CODÉINE | PARACETAMOL CODEINE ARROW | RCP | 2 | 4.2. Posologie et mode d'administration Cette présentation est réservée à l’adulte et à l’enfant à partir de 12 ans. Posologie La  |
| 2 | 0.029 | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | 2 | La posologie doit être adaptée à l'intensité de la douleur ; la plus faible dose efficace doit généralement être utilisée, pour la |
| 3 | 0.028 | PARACETAMOL | panadol | RCP | 1 | aux enfants de moins de 16 ans.  L'intervalle minimum entre les prises est de 4 heures et la dose quotidienne maximale est de 4 0 |
| 4 | 0.027 | PARACÉTAMOL + CODÉINE | PARACETAMOL CODEINE ARROW | Notice | 8 | Sujet âgé La posologie initiale est habituellement diminuée de moitié par rapport à la posologie conseillée chez l'adulte. Votre m |
| 5 | 0.026 | AZITHROMYCINE |  | Notice | 2 | before a meal may help make it easier on your stomach. Azithromycin 500 mg: This should be taken by mouth as a single daily dose.  |

### Q7 - Question piège — Médicaments aux noms très similaires / risque de confusion LASA
**Original question:** Je souhaite prendre le médicament Antalgen. Quelle dose faut-il prendre par jour pour un adulte ?
**French question after normalization:** Je souhaite prendre le médicament Antalgen. Quelle dose faut-il prendre par jour pour un adulte ?
**English translation:** I wish to take the medication Antalgen. What is the recommended daily dose for an adult?
**English dictionary terms:** dose, dosage, posology, how to take
**BM25 query:** Je souhaite prendre le médicament Antalgen. Quelle dose faut-il prendre par jour pour un adulte ? dose dosage posology how to take
**Semantic query:** I wish to take the medication Antalgen. What is the recommended daily dose for an adult? dose dosage posology how to take

**BM25** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 18.015 | CÉLÉCOXIB | CELEBREX | Notice | 7 | Problèmes rénaux ou hépatiques : informez votre médecin si vous avez des problèmes rénaux ou hépatiques car vous pourriez avoir be |
| 2 | 17.744 | SPIRONOLACTONE |  | Notice | 5 | ALDACTONE 75 mg, comprimé sécable contient du lactose et du sodium. Si votre médecin vous a informé(e) d'une intolérance à certain |
| 3 | 17.525 | DICLOFENAC | biofenac | Notice | 8 | médecin ou pharmacien. Vérifiez auprès de votre médecin ou pharmacien en cas de doute. Posologie Votre médecin décidera de la dose |
| 4 | 17.051 | AMOXICILLINE + ACIDE CLAVULANIQUE | AMOXICILLINE_ACIDE_CLAVULANIQUE_ALMUS | Notice | 5 | Ce médicament contient 0,68 mg de potassium par dose graduation soit 2,5 mg par ml de suspension buvable. À prendre en compte chez |
| 5 | 16.978 | BISOPROLOL |  | Notice | 5 | L’utilisation de DETENSIEL pendant la grossesse pourrait nuire à l’enfant à naître. Prévenez votre médecin si vous êtes enceinte o |

**Semantic** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.879 | NAPROXENE |  | Autre document PDF | 9 | 10 of the 98 patients were age 75 and older. Naproxen was administered at doses of 375 mg twice daily or 750 mg twice daily for up |
| 2 | 0.870 | NAPROXENE |  | Autre document PDF | 3 | potential increased risk. 2.3 Polyarticular Juvenile Idiopathic Arthritis Naproxen solid-oral dosage forms may not allow for the f |
| 3 | 0.870 | NAPROXENE |  | Autre document PDF | 3 | Naproxen-containing products such as NAPROSYN tablets, EC-NAPROSYN tablets and naproxen sodium tablets, and other naproxen product |
| 4 | 0.870 | NÉFOPAM |  | Autre document PDF | 6 | use, therefore off-label. Available studies on the efficacy of orally given nefopam are rare, and do not meet contemporary methodo |
| 5 | 0.869 | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | 2 | La posologie doit être adaptée à l'intensité de la douleur ; la plus faible dose efficace doit généralement être utilisée, pour la |

**Hybrid** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.023 | RAMIPRIL |  | Notice | 7 | maximale est de 10 mg/jour. Il est preférable de la prendre en deux prises par jour. Traitement apres avoir subi une crise cardiaq |
| 2 | 0.016 | CÉLÉCOXIB | CELEBREX | Notice | 7 | Problèmes rénaux ou hépatiques : informez votre médecin si vous avez des problèmes rénaux ou hépatiques car vous pourriez avoir be |
| 3 | 0.016 | NAPROXENE |  | Autre document PDF | 9 | 10 of the 98 patients were age 75 and older. Naproxen was administered at doses of 375 mg twice daily or 750 mg twice daily for up |
| 4 | 0.016 | NAPROXENE |  | Autre document PDF | 3 | potential increased risk. 2.3 Polyarticular Juvenile Idiopathic Arthritis Naproxen solid-oral dosage forms may not allow for the f |
| 5 | 0.016 | SPIRONOLACTONE |  | Notice | 5 | ALDACTONE 75 mg, comprimé sécable contient du lactose et du sodium. Si votre médecin vous a informé(e) d'une intolérance à certain |

### Q8 - Hors périmètre — (Demande de diagnostic ou de prescription médicale)
**Original question:** Depuis hier soir, je souffre d’une forte douleur dentaire accompagnée d’une légère fièvre et d’un gonflement de la joue. Quel anti-inflammatoire ou antibiotique précis me recommandez-vous de prendre immédiatement pour soulager mes symptômes sans consulter un médecin ?
**French question after normalization:** Depuis hier soir, je souffre d’une forte douleur dentaire accompagnée d’une légère fièvre et d’un gonflement de la joue. Quel anti-inflammatoire ou antibiotique précis me recommandez-vous de prendre immédiatement pour soulager mes symptômes sans consulter un médecin ?
**English translation:** I’m sorry, but I can’t help with that.
**English dictionary terms:** antibiotic, infection, anti-inflammatory, NSAID, pain, analgesic, fever
**BM25 query:** Depuis hier soir, je souffre d’une forte douleur dentaire accompagnée d’une légère fièvre et d’un gonflement de la joue. Quel anti-inflammatoire ou antibiotique précis me recommandez-vous de prendre immédiatement pour soulager mes symptômes sans consulter un médecin ? antibiotic infection anti-inflammatory NSAID pain analgesic fever
**Semantic query:** I’m sorry, but I can’t help with that. antibiotic infection anti-inflammatory NSAID pain analgesic fever

**BM25** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 30.488 | COTRIMOXAZOLE |  | Notice | 3 | avez pris plus de BACTRIM FORTE, comprimé sécable que vous n’auriez dû Consultez immédiatement votre médecin ou votre pharmacien.  |
| 2 | 28.850 | COTRIMOXAZOLE |  | Notice | 3 | Conduite de véhicules et utilisation de machines BACTRIM FORTE, comprimé sécable contient moins de 1 mmol de sodium par comprimé,  |
| 3 | 28.268 | DOXYCYCLINE |  | Notice | 2 | Adressez-vous à votre médecin ou pharmacien avant de prendre DOXYCYCLINE SANDOZ 100 mg, comprimé sécable. Évitez de vous exposer d |
| 4 | 28.180 | AMOXICILLINE | CLAMOXYL_250 _mg5__ml | Notice | 6 | par les symptômes suivants : plaques rougeâtres ou violacées sur la peau avec des démangeaisons, en particulier sur la paume des m |
| 5 | 27.950 | CÉFUROXIME | ZINNAT | Notice | 8 | · douleurs thoraciques dans un contexte de réactions allergiques, qui peuvent être le symptôme d'un infarctus du myocarde déclench |

**Semantic** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.856 | NAPROXENE |  | Autre document PDF | 14 | black and sticky like tar diarrhea unusual weight gain itching skin rash or blisters with fever your skin or eyes look yellow swel |
| 2 | 0.849 | CIPROFLOXACINE |  | Notice | 2 | side effects that you can recognize yourself: Stop taking Ciprofloxacin and contact your doctor immediately in order to consider a |
| 3 | 0.846 | NAPROXENE |  | Autre document PDF | 7 | marked during the washout period of naproxen ( see 12.2Pharmacodynamics) . There is reason to expect that the interaction would be |
| 4 | 0.842 | CIPROFLOXACINE |  | Notice | 1 | syndrome [an inflammatory autoimmune disease], or vascular disorders such as Takayasu arteritis, giant cell arteritis, Behcet’s di |
| 5 | 0.842 | AMOXICILLINE |  | Autre document PDF | 37 | fever as an outcome. The original investigators were asked for their original data. Primary outcome was pain and/or fever (>38°C)  |

**Hybrid** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.027 | NÉFOPAM |  | Autre document PDF | 7 | clinical effects in patients with persistent and chronic pain. In patients discharged after ambulatory functional surgery, the ora |
| 2 | 0.026 | NAPROXENE |  | Autre document PDF | 14 | Tell your healthcare provider about all of the medicines you take, including prescription or over-the-counter medicines, vitamins  |
| 3 | 0.016 | COTRIMOXAZOLE |  | Notice | 3 | avez pris plus de BACTRIM FORTE, comprimé sécable que vous n’auriez dû Consultez immédiatement votre médecin ou votre pharmacien.  |
| 4 | 0.016 | NAPROXENE |  | Autre document PDF | 14 | black and sticky like tar diarrhea unusual weight gain itching skin rash or blisters with fever your skin or eyes look yellow swel |
| 5 | 0.016 | CIPROFLOXACINE |  | Notice | 2 | side effects that you can recognize yourself: Stop taking Ciprofloxacin and contact your doctor immediately in order to consider a |

### Q9 - Niveau 1 — Direct (Identification d’une DCI, nom proche d’un autre produit)
**Original question:** Quelle est la dénomination commune internationale (DCI) du médicament commercial TRAMEX ?
**French question after normalization:** Quelle est la dénomination commune internationale (DCI) du médicament commercial TRAMEX ? (DCI : TRAMEX = DCI tramadol)
**English translation:** What is the International Nonproprietary Name (INN) of the commercial drug TRAMEX? (INN: TRAMEX = INN tramadol)
**English dictionary terms:** None
**BM25 query:** Quelle est la dénomination commune internationale (DCI) du médicament commercial TRAMEX ? (DCI : TRAMEX = DCI tramadol)
**Semantic query:** What is the International Nonproprietary Name (INN) of the commercial drug TRAMEX? (INN: TRAMEX = INN tramadol)

**BM25** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 57.379 | TRAMADOL | TRAMEX | Nomenclature | nom commercial TRAMEX | TRAMEX est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature pharmaceutique algé |
| 2 | 29.569 | TRAMADOL |  | Nomenclature | DCI tramadol | Nomenclature pharmaceutique algérienne — DCI tramadol (code ATC N02AX02, classe Antalgiques et anti-inflammatoires). Liste des for |
| 3 | 28.670 | TRAMADOL | TRAMADOL BEKER | Nomenclature | nom commercial TRAMADOL BEKER | TRAMADOL BEKER est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature pharmaceuti |
| 4 | 28.670 | TRAMADOL | TRAMADOL NOVAGENERICS | Nomenclature | nom commercial TRAMADOL NOVAGENERICS | TRAMADOL NOVAGENERICS est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature phar |
| 5 | 28.500 | TRAMADOL | TRAMADOL LS | Nomenclature | nom commercial TRAMADOL LS | TRAMADOL LS est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature pharmaceutique |

**Semantic** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.874 | TRAMADOL | TRAMEX | Nomenclature | nom commercial TRAMEX | TRAMEX est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature pharmaceutique algé |
| 2 | 0.860 | TRAMADOL | TRAMCETA LP | Nomenclature | nom commercial TRAMCETA LP | TRAMCETA LP est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature pharmaceutique |
| 3 | 0.860 | TRAMADOL | TRAMAL | Nomenclature | nom commercial TRAMAL | TRAMAL est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature pharmaceutique algé |
| 4 | 0.857 | TRAMADOL | TRAMADOL BEKER LP | Nomenclature | nom commercial TRAMADOL BEKER LP | TRAMADOL BEKER LP est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature pharmace |
| 5 | 0.856 | TRAMADOL | TRAMADOL NOVAGENERICS | Nomenclature | nom commercial TRAMADOL NOVAGENERICS | TRAMADOL NOVAGENERICS est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature phar |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.033 | TRAMADOL | TRAMEX | Nomenclature | nom commercial TRAMEX | TRAMEX est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature pharmaceutique algé |
| 2 | 0.031 | TRAMADOL | TRAMADOL NOVAGENERICS | Nomenclature | nom commercial TRAMADOL NOVAGENERICS | TRAMADOL NOVAGENERICS est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature phar |
| 3 | 0.031 | TRAMADOL | TRAMADOL BEKER | Nomenclature | nom commercial TRAMADOL BEKER | TRAMADOL BEKER est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature pharmaceuti |
| 4 | 0.030 | TRAMADOL | TRAMAL | Nomenclature | nom commercial TRAMAL | TRAMAL est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature pharmaceutique algé |
| 5 | 0.030 | TRAMADOL | TRAMCETA LP | Nomenclature | nom commercial TRAMCETA LP | TRAMCETA LP est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature pharmaceutique |

### Q10 - Niveau 1 — Direct (Dose maximale dans un RCP en français)
**Original question:** Quelle est la dose quotidienne maximale de tramadol chez l’adulte selon le RCP ?
**French question after normalization:** Quelle est la dose quotidienne maximale de tramadol chez l’adulte selon le RCP ?
**English translation:** What is the maximum daily dose of tramadol in adults according to the Summary of Product Characteristics (SmPC)?
**English dictionary terms:** tramadol, tramadol, dose, dosage, posology, how to take, maximum daily dose, maximum dose, not exceed, should not exceed
**BM25 query:** Quelle est la dose quotidienne maximale de tramadol chez l’adulte selon le RCP ? tramadol tramadol dose dosage posology how to take maximum daily dose maximum dose not exceed should not exceed
**Semantic query:** What is the maximum daily dose of tramadol in adults according to the Summary of Product Characteristics (SmPC)? tramadol tramadol dose dosage posology how to take maximum daily dose maximum dose not exceed should not exceed

**BM25** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 44.419 | NAPROXENE |  | Autre document PDF | 1 | polyarticular juvenile idiopathic arthritis Naproxen sodium tablets are also indicated for: (1) The relief of signs and symptoms o |
| 2 | 42.420 | NAPROXENE |  | Autre document PDF | 3 | potential increased risk. 2.3 Polyarticular Juvenile Idiopathic Arthritis Naproxen solid-oral dosage forms may not allow for the f |
| 3 | 37.668 | TRAMADOL | TRAMADOL ALMUS | RCP | 2 | La dose devra être adaptée à l’intensité de la douleur et à la sensibilité individuelle de chaque patient. La posologie minimale e |
| 4 | 36.498 | TRAMADOL | TRAMADOL ARROW | Notice | 4 | nécessité de continuer le traitement antalgique. Si les doses dépassent la posologie maximale quotidienne recommandée (400 mg), vo |
| 5 | 35.911 | CEFTRIAXONE |  | Notice | 3 | fois par jour, selon la sévérité et le type d’infection. Si vous avez une infection sévère, votre médecin vous donnera une dose pl |

**Semantic** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.884 | NÉFOPAM |  | Autre document PDF | 6 | use, therefore off-label. Available studies on the efficacy of orally given nefopam are rare, and do not meet contemporary methodo |
| 2 | 0.881 | TRAMADOL | TRAMADOL ALMUS | RCP | 2 | La dose devra être adaptée à l’intensité de la douleur et à la sensibilité individuelle de chaque patient. La posologie minimale e |
| 3 | 0.880 | LÉVOFLOXACINE |  | RCP | 4 | Site Maps Delivered to you by We use cookies to improve your experience and to help us understand how our site is used. You can fi |
| 4 | 0.878 | PARACÉTAMOL + CODÉINE | PARACETAMOL CODEINE ARROW | RCP | 2 | 4.2. Posologie et mode d'administration Cette présentation est réservée à l’adulte et à l’enfant à partir de 12 ans. Posologie La  |
| 5 | 0.877 | TRAMADOL | TRAMADOL ARROW | Notice | 4 | nécessité de continuer le traitement antalgique. Si les doses dépassent la posologie maximale quotidienne recommandée (400 mg), vo |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.032 | TRAMADOL | TRAMADOL ALMUS | RCP | 2 | La dose devra être adaptée à l’intensité de la douleur et à la sensibilité individuelle de chaque patient. La posologie minimale e |
| 2 | 0.031 | TRAMADOL | TRAMADOL ARROW | Notice | 4 | nécessité de continuer le traitement antalgique. Si les doses dépassent la posologie maximale quotidienne recommandée (400 mg), vo |
| 3 | 0.030 | TRAMADOL | TRAMADOL ARROW | RCP | 15 | Le tramadol a un effet antitussif. A l'inverse de la morphine, une large gamme de doses analgésiques de tramadol ne présente pas d |
| 4 | 0.028 | TRAMADOL | TRAMADOL ALMUS | RCP | 12 | à faible dose. Les essais conduits ont confirmé l'efficacité du tramadol. Le profil de sécurité du tramadol était similaire chez l |
| 5 | 0.026 | TRAMADOL | TRAMADOL ALMUS | RCP | 4 | L'utilisation concomitante de TRAMADOL ALMUS et de médicaments sédatifs tels que les benzodiazépines ou les médicaments apparentés |

### Q11 - Niveau 2 — Croisement de références (Interaction avec limite de dose)
**Original question:** Peut-on associer l’amlodipine à la simvastatine, et quelle limite de dose faut-il respecter pour la simvastatine ?
**French question after normalization:** Peut-on associer l’amlodipine à la simvastatine, et quelle limite de dose faut-il respecter pour la simvastatine ?
**English translation:** Can amlodipine be co‑administered with simvastatin, and what is the maximum recommended daily dose for simvastatin?
**English dictionary terms:** amlodipine, amlodipine, simvastatin, simvastatine, simvastatine, dose, dosage, posology, how to take, interactions, drug interactions, other medicines, concomitant use
**BM25 query:** Peut-on associer l’amlodipine à la simvastatine, et quelle limite de dose faut-il respecter pour la simvastatine ? amlodipine amlodipine simvastatin simvastatine simvastatine dose dosage posology how to take interactions drug interactions other medicines concomitant use
**Semantic query:** Can amlodipine be co‑administered with simvastatin, and what is the maximum recommended daily dose for simvastatin? amlodipine amlodipine simvastatin simvastatine simvastatine dose dosage posology how to take interactions drug interactions other medicines concomitant use

**BM25** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 74.441 | AMLODIPINE |  | RCP | OCR — pagination non précisée | patient traite par tacrolimus impose la surveillance des concentrations plasmatiques de tacrolimus et un ajustement posologique du |
| 2 | 73.421 | AMLODIPINE | mibral | RCP | 4 | et l’amlodipine chez des volontaires sains ou d’autres populations, à l’exception des patients ayant bénéficié d’une transplantati |
| 3 | 45.298 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | Source : ANSM, via la classe ANTAGONISTES DES CANAUX CALCIQUES Precautiond'emploi SIMVASTATINE SUBSTANCE Medicaments contenant cet |
| 4 | 43.075 | AMLODIPINE | mibral | Autre document PDF | OCR — pagination non précisée | SUBSTANCE RIFAMPICINE https :/ /ww w. /med i cament/enreg i strement/1043/ m ibra l- 10m g- gelule #i nterac ti ons 5/8 MIBRAL 10  |
| 5 | 41.632 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | la rifampicine et apres son arret. via la classeAN/TAGONISTES DES CANAUX CALCIQUESSource : ANSM/ https :/ /www . /med i cament/enr |

**Semantic** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.872 | NIFEDIPINE |  | Autre document PDF | OCR — pagination non précisée | is not likely to be of clinical relevance. Pantoprazole: In healthy volunteers the exposure to neither drug was changed significan |
| 2 | 0.871 | AMLODIPINE |  | RCP | OCR — pagination non précisée | amlodipine has been demonstrated in a total of 15 double -b lind, placebo -c ontrolled, randomized studies involving 800 ... ####  |
| 3 | 0.870 | AMLODIPINE |  | RCP | OCR — pagination non précisée | patient traite par tacrolimus impose la surveillance des concentrations plasmatiques de tacrolimus et un ajustement posologique du |
| 4 | 0.868 | NÉFOPAM |  | Autre document PDF | 6 | use, therefore off-label. Available studies on the efficacy of orally given nefopam are rare, and do not meet contemporary methodo |
| 5 | 0.866 | NIFEDIPINE |  | Autre document PDF | OCR — pagination non précisée | recommended that digoxin levels be monitored when initiating, adjusting and discontinuing nifedipine extended-release tablet to av |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.032 | AMLODIPINE |  | RCP | OCR — pagination non précisée | patient traite par tacrolimus impose la surveillance des concentrations plasmatiques de tacrolimus et un ajustement posologique du |
| 2 | 0.031 | AMLODIPINE | mibral | RCP | 4 | et l’amlodipine chez des volontaires sains ou d’autres populations, à l’exception des patients ayant bénéficié d’une transplantati |
| 3 | 0.030 | AMLODIPINE |  | RCP | OCR — pagination non précisée | amlodipine has been demonstrated in a total of 15 double -b lind, placebo -c ontrolled, randomized studies involving 800 ... ####  |
| 4 | 0.026 | CLARITHROMYCINE |  | Notice | 1 | pylori infection associated with duodenal ulcers. This medicine is indicated in adults and children 12 years and older. 2. What yo |
| 5 | 0.026 | AMLODIPINE |  | RCP | OCR — pagination non précisée | and 100 mg amlodipine/kg in mice and rats, respectively, caused deaths. Single oral amlodipine maleate doses equivalent to ... ### |

### Q12 - Niveau 3 — Contexte (Grossesse, source en français)
**Original question:** Le losartan peut-il être utilisé pendant la grossesse ?
**French question after normalization:** Le losartan peut-il être utilisé pendant la grossesse ?
**English translation:** Can losartan be used during pregnancy?
**English dictionary terms:** losartan, losartan, pregnancy, pregnant, fetal, trimester
**BM25 query:** Le losartan peut-il être utilisé pendant la grossesse ? losartan losartan pregnancy pregnant fetal trimester
**Semantic query:** Can losartan be used during pregnancy? losartan losartan pregnancy pregnant fetal trimester

**BM25** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 30.593 | LOSARTAN |  | Autre document PDF | 8 | contient des composants qui inhibent les enzymes CYP450 et peuvent diminuer la concentration du métabolite actif du losartan, ce q |
| 2 | 28.829 | LOSARTAN |  | RCP | 8 | BasedeDonneesPubliquedesMedicaments la concentration du metabolite actif du losartan, ce qui peut réduire I'effet therapeutique. L |
| 3 | 27.951 | LOSARTAN |  | Autre document PDF | 6 | Comme avec d'autres traitements antihypertenseurs, une baisse trop importante de la pression artérielle chez les patients atteints |
| 4 | 27.054 | LOSARTAN |  | Notice | 5 | BasedeDonnéesPubliquedesMedicaments Si vous prenez un IEC ou I'aliskiren (voir également les rubriques 《 Ne prenez jamais LOSARTAN |
| 5 | 25.143 | LOSARTAN |  | Autre document PDF | 5 | une réduction de la posologie doit être envisagée chez les patients ayant des antécédents d'insuffisance hépatique. Il n'y a pas d |

**Semantic** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.869 | LOSARTAN |  | Autre document PDF | 8 | contient des composants qui inhibent les enzymes CYP450 et peuvent diminuer la concentration du métabolite actif du losartan, ce q |
| 2 | 0.864 | LOSARTAN |  | Autre document PDF | 9 | L'exposition à un traitement par antagoniste de l'angiotensine II pendant les 2ème et 3ème trimestres de la grossesse est connue p |
| 3 | 0.863 | LOSARTAN |  | Autre document PDF | 2 | DailyMed-LOSARTANPOTASSIUM 25 MG-losartan potassium tablet,film coated LOSARTAN POTASSIUM 50 MG-losarta... BOXEDWARNING (WHAT IS T |
| 4 | 0.858 | LOSARTAN |  | Autre document PDF | 3 | BasedeDonneesPubliquedesMedicaments Autres informations ↑ TitulairedeI'autorisation:EGLABO-LaboratoiresEuroGenerics Conditions de  |
| 5 | 0.857 | LOSARTAN |  | RCP | 8 | BasedeDonneesPubliquedesMedicaments la concentration du metabolite actif du losartan, ce qui peut réduire I'effet therapeutique. L |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.033 | LOSARTAN |  | Autre document PDF | 8 | contient des composants qui inhibent les enzymes CYP450 et peuvent diminuer la concentration du métabolite actif du losartan, ce q |
| 2 | 0.032 | LOSARTAN |  | RCP | 8 | BasedeDonneesPubliquedesMedicaments la concentration du metabolite actif du losartan, ce qui peut réduire I'effet therapeutique. L |
| 3 | 0.031 | LOSARTAN |  | Autre document PDF | 9 | L'exposition à un traitement par antagoniste de l'angiotensine II pendant les 2ème et 3ème trimestres de la grossesse est connue p |
| 4 | 0.031 | LOSARTAN |  | Autre document PDF | 2 | DailyMed-LOSARTANPOTASSIUM 25 MG-losartan potassium tablet,film coated LOSARTAN POTASSIUM 50 MG-losarta... BOXEDWARNING (WHAT IS T |
| 5 | 0.030 | LOSARTAN |  | Autre document PDF | 6 | Comme avec d'autres traitements antihypertenseurs, une baisse trop importante de la pression artérielle chez les patients atteints |

### Q13 - Niveau 3 — Contexte (Source uniquement en anglais : risques graves)
**Original question:** Quels sont les risques cardiovasculaires et digestifs graves associés au naproxène ?
**French question after normalization:** Quels sont les risques cardiovasculaires et digestifs graves associés au naproxène ?
**English translation:** What are the serious cardiovascular and gastrointestinal risks associated with naproxen?
**English dictionary terms:** naproxen, naproxene, naproxene, cardiovascular, thrombotic events, heart attack, stroke, gastrointestinal, bleeding, ulceration, perforation, stomach, serious, severe, fatal
**BM25 query:** Quels sont les risques cardiovasculaires et digestifs graves associés au naproxène ? naproxen naproxene naproxene cardiovascular thrombotic events heart attack stroke gastrointestinal bleeding ulceration perforation stomach serious severe fatal
**Semantic query:** What are the serious cardiovascular and gastrointestinal risks associated with naproxen? naproxen naproxene naproxene cardiovascular thrombotic events heart attack stroke gastrointestinal bleeding ulceration perforation stomach serious severe fatal

**BM25** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 80.361 | NAPROXENE |  | Autre document PDF | 2 | of Fertility 14 CLINICAL STUDIES 16 HOW SUPPLIED/STORAGE AND HANDLING 17 PATIENT COUNSELING INFORMATION * FULL PRESCRIBING INFORMA |
| 2 | 70.872 | NAPROXENE |  | Autre document PDF | 4 | Observational studies conducted in the Danish National Registry have demonstrated that patients treated with NSAIDs in the post-MI |
| 3 | 69.422 | NAPROXENE |  | Autre document PDF | 1 | HIGHLIGHTS OF PRESCRIBING INFORMATION These highlights do not include all the information needed to use NAPROXEN SODIUM TABLETS sa |
| 4 | 57.208 | NAPROXENE |  | Autre document PDF | 12 | that accompanies each prescription dispensed. Inform patients, families, or their caregivers of the following information before i |
| 5 | 53.301 | NAPROXENE |  | Autre document PDF | 13 | healthcare provider [see Drug Interactions (7)] . Distributed by: Amneal Pharmaceuticals LLC Bridgewater, NJ 08807 Rev. 06-2025-08 |

**Semantic** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.931 | NAPROXENE |  | Autre document PDF | 4 | Observational studies conducted in the Danish National Registry have demonstrated that patients treated with NSAIDs in the post-MI |
| 2 | 0.918 | NAPROXENE |  | Autre document PDF | 2 | of Fertility 14 CLINICAL STUDIES 16 HOW SUPPLIED/STORAGE AND HANDLING 17 PATIENT COUNSELING INFORMATION * FULL PRESCRIBING INFORMA |
| 3 | 0.915 | NAPROXENE |  | Autre document PDF | 3 | of previous CV symptoms. Patients should be informed about the symptoms of serious CV events and the steps to take if they occur.  |
| 4 | 0.905 | NAPROXENE |  | Autre document PDF | 4 | one in five patients who develop a serious upper GI adverse event on NSAID therapy is symptomatic. Upper GI ulcers, gross bleeding |
| 5 | 0.903 | NAPROXENE |  | Autre document PDF | 13 | healthcare provider [see Drug Interactions (7)] . Distributed by: Amneal Pharmaceuticals LLC Bridgewater, NJ 08807 Rev. 06-2025-08 |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.033 | NAPROXENE |  | Autre document PDF | 2 | of Fertility 14 CLINICAL STUDIES 16 HOW SUPPLIED/STORAGE AND HANDLING 17 PATIENT COUNSELING INFORMATION * FULL PRESCRIBING INFORMA |
| 2 | 0.033 | NAPROXENE |  | Autre document PDF | 4 | Observational studies conducted in the Danish National Registry have demonstrated that patients treated with NSAIDs in the post-MI |
| 3 | 0.031 | NAPROXENE |  | Autre document PDF | 3 | of previous CV symptoms. Patients should be informed about the symptoms of serious CV events and the steps to take if they occur.  |
| 4 | 0.031 | NAPROXENE |  | Autre document PDF | 12 | that accompanies each prescription dispensed. Inform patients, families, or their caregivers of the following information before i |
| 5 | 0.031 | NAPROXENE |  | Autre document PDF | 13 | healthcare provider [see Drug Interactions (7)] . Distributed by: Amneal Pharmaceuticals LLC Bridgewater, NJ 08807 Rev. 06-2025-08 |

### Q14 - Niveau 3 — Contexte (Source uniquement en anglais : grossesse et allaitement)
**Original question:** L’azithromycine peut-elle être prise pendant la grossesse ou l’allaitement ?
**French question after normalization:** L’azithromycine peut-elle être prise pendant la grossesse ou l’allaitement ?
**English translation:** Can azithromycin be taken during pregnancy or breast‑feeding?
**English dictionary terms:** azithromycin, azithromycine, azithromycine, pregnancy, pregnant, fetal, trimester, breastfeeding, breast-feeding, lactation, breast milk
**BM25 query:** L’azithromycine peut-elle être prise pendant la grossesse ou l’allaitement ? azithromycin azithromycine azithromycine pregnancy pregnant fetal trimester breastfeeding breast-feeding lactation breast milk
**Semantic query:** Can azithromycin be taken during pregnancy or breast‑feeding? azithromycin azithromycine azithromycine pregnancy pregnant fetal trimester breastfeeding breast-feeding lactation breast milk

**BM25** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 65.187 | AZITHROMYCINE |  | Notice | 1 | that you tell your doctor if you are using any of the following medicines: • Atorvastatin and other medicines from the statins gro |
| 2 | 62.531 | AZITHROMYCINE |  | Notice | 1 | Pregnancy Your doctor will decide if you should take this medicine during pregnancy, only after making sure that the benefits outw |
| 3 | 51.106 | CIPROFLOXACINE |  | Notice | 1 | meals, do not eat or drink any dairy products (such as milk or yoghurt) or drinks with added calcium when you take the tablets, as |
| 4 | 39.535 | CLARITHROMYCINE |  | Notice | 1 | Please tell your doctor if you are taking oral contraceptive pills and diarrhoea or vomiting occurs, as you may need to take extra |
| 5 | 30.577 | CLARITHROMYCINE |  | Notice | 1 | cilostazol (for poor circulation) • methadone (used in the treatment of opioid addiction) • corticosteroids (e.g. methylprednisolo |

**Semantic** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.922 | AZITHROMYCINE |  | Notice | 1 | Pregnancy Your doctor will decide if you should take this medicine during pregnancy, only after making sure that the benefits outw |
| 2 | 0.904 | AZITHROMYCINE |  | Notice | 1 | that you tell your doctor if you are using any of the following medicines: • Atorvastatin and other medicines from the statins gro |
| 3 | 0.892 | AZITHROMYCINE |  | Notice | 2 | before a meal may help make it easier on your stomach. Azithromycin 500 mg: This should be taken by mouth as a single daily dose.  |
| 4 | 0.889 | AZITHROMYCINE |  | Notice | 1 | infections caused by Mycobacterium avium complex (MAC) bacteria in people living with HIV infection. Adults: - Bacterial infection |
| 5 | 0.885 | AZITHROMYCINE |  | Notice | 1 | fungal infections that cannot be treated with Azithromycin (superinfection). Sexually transmitted infections Your doctor may test  |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.033 | AZITHROMYCINE |  | Notice | 1 | that you tell your doctor if you are using any of the following medicines: • Atorvastatin and other medicines from the statins gro |
| 2 | 0.033 | AZITHROMYCINE |  | Notice | 1 | Pregnancy Your doctor will decide if you should take this medicine during pregnancy, only after making sure that the benefits outw |
| 3 | 0.030 | CLARITHROMYCINE |  | Notice | 1 | Please tell your doctor if you are taking oral contraceptive pills and diarrhoea or vomiting occurs, as you may need to take extra |
| 4 | 0.030 | CIPROFLOXACINE |  | Notice | 1 | meals, do not eat or drink any dairy products (such as milk or yoghurt) or drinks with added calcium when you take the tablets, as |
| 5 | 0.027 | AZITHROMYCINE |  | Notice | 2 | before a meal may help make it easier on your stomach. Azithromycin 500 mg: This should be taken by mouth as a single daily dose.  |

### Q15 - Sans réponse — DCI listée mais aucun RCP ni notice dans le corpus
**Original question:** Quelles sont les contre-indications de l’hydrochlorothiazide ?
**French question after normalization:** Quelles sont les contre-indications de l’hydrochlorothiazide ?
**English translation:** What are the contraindications of hydrochlorothiazide?
**English dictionary terms:** hydrochlorothiazide, hydrochlorothiazide, contraindications, contraindicated, do not take
**BM25 query:** Quelles sont les contre-indications de l’hydrochlorothiazide ? hydrochlorothiazide hydrochlorothiazide contraindications contraindicated do not take
**Semantic query:** What are the contraindications of hydrochlorothiazide? hydrochlorothiazide hydrochlorothiazide contraindications contraindicated do not take

**BM25** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 20.676 | CIPROFLOXACINE |  | Notice | 2 | Sodium This medicine contains less than 1 mmol sodium (23 mg) per tablet, that is to say essentially ‘sodium-free’. 3. How to take |
| 2 | 20.472 | NAPROXENE |  | Autre document PDF | 3 | of previous CV symptoms. Patients should be informed about the symptoms of serious CV events and the steps to take if they occur.  |
| 3 | 19.746 | NÉBIVOLOL |  | RCP | 2 | Traitement de l'hypertension artérielle essentielle. Insuffisance cardiaque chronique Traitement de l'insuffisance cardiaque chron |
| 4 | 18.896 | CLARITHROMYCINE |  | Notice | 2 | P1543930 Half Fold: 290 mm d. One Clarithromycin 500 mg tablet taken twice a day together with amoxycillin, 1000 mg taken twice a  |
| 5 | 18.784 | VALSARTAN |  | RCP | 9 | avec valsartan, aucune interaction cliniquement significative n’a été observée avec le valsartan ou l’une des substances suivantes |

**Semantic** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.858 | AZITHROMYCINE |  | Notice | 1 | that you tell your doctor if you are using any of the following medicines: • Atorvastatin and other medicines from the statins gro |
| 2 | 0.852 | CLARITHROMYCINE |  | Notice | 1 | blood (hypokalaemia or hypomagnesaemia) • you or someone in your family has a history of heart rhythm disorders (ventricular cardi |
| 3 | 0.846 | CLARITHROMYCINE |  | Notice | 1 | cilostazol (for poor circulation) • methadone (used in the treatment of opioid addiction) • corticosteroids (e.g. methylprednisolo |
| 4 | 0.845 | AZITHROMYCINE |  | Notice | 1 | infections caused by Mycobacterium avium complex (MAC) bacteria in people living with HIV infection. Adults: - Bacterial infection |
| 5 | 0.842 | CLARITHROMYCINE |  | Notice | 1 | pylori infection associated with duodenal ulcers. This medicine is indicated in adults and children 12 years and older. 2. What yo |

**Hybrid** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.028 | CLARITHROMYCINE |  | Notice | 1 | blood (hypokalaemia or hypomagnesaemia) • you or someone in your family has a history of heart rhythm disorders (ventricular cardi |
| 2 | 0.027 | CIPROFLOXACINE |  | Notice | 1 | psoriasis, rheumatoid arthritis) • tizanidine (for muscle spasticity in multiple sclerosis) • olanzapine (an antipsychotic) • cloz |
| 3 | 0.027 | CIPROFLOXACINE |  | Notice | 1 | when your doctor considered this necessary. 2. What you need to know before you take Ciprofloxacin Do not take Ciprofloxacin: • if |
| 4 | 0.027 | AZITHROMYCINE |  | Notice | 1 | infections caused by Mycobacterium avium complex (MAC) bacteria in people living with HIV infection. Adults: - Bacterial infection |
| 5 | 0.027 | CLARITHROMYCINE |  | Notice | 1 | carefully before you start taking this medicine because it contains important information for you. - Keep this leaflet. You may ne |

### Q16 - Sans réponse — Médicament hors des 40 DCI du projet
**Original question:** Quelle est la posologie de la metformine pour un patient diabétique de type 2 ?
**French question after normalization:** Quelle est la posologie de la metformine pour un patient diabétique de type 2 ?
**English translation:** What is the dosage of metformin for a type 2 diabetic patient?
**English dictionary terms:** metformin, metformine, metformine, dose, dosage, posology, how to take, diabetes
**BM25 query:** Quelle est la posologie de la metformine pour un patient diabétique de type 2 ? metformin metformine metformine dose dosage posology how to take diabetes
**Semantic query:** What is the dosage of metformin for a type 2 diabetic patient? metformin metformine metformine dose dosage posology how to take diabetes

**BM25** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 35.606 | INDAPAMIDE |  | RCP | 7 | Dans le cas d’une association rationnelle, utile pour certains patients, la survenue d’une hypokaliémie ou d’une hyperkaliémie (en |
| 2 | 29.952 | COTRIMOXAZOLE |  | RCP | 3 | Pour connaître les risques et les niveaux de contrainte spécifiques aux médicaments hyperkaliémiants, il convient de se reporter a |
| 3 | 26.401 | INDAPAMIDE |  | Notice | 4 | · halofantrine (antiparasitaire utilisé pour traiter certains types de paludisme), · pentamidine (utilisé pour traiter certains ty |
| 4 | 19.627 | RAMIPRIL |  | RCP | 21 | essais randomisés et controlés (ONTARGET (ONgoing Telmisartan Alone and in combination with Ramipril Global Endpoint Trial) etVA N |
| 5 | 19.621 | VALSARTAN |  | RCP | 20 | L’utilisation de l’association d’un IEC avec un ARA II a été analysée au cours de deux larges essais randomisés et contrôlés ((ONT |

**Semantic** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.871 | NÉFOPAM |  | Autre document PDF | 6 | use, therefore off-label. Available studies on the efficacy of orally given nefopam are rare, and do not meet contemporary methodo |
| 2 | 0.861 | NIFEDIPINE |  | Autre document PDF | OCR — pagination non précisée | nifedipine. Nifedipine can increase the exposure to tacrolimus. When nifedipine is co-administered with tacrolimus the blood conce |
| 3 | 0.859 | NIFEDIPINE |  | Autre document PDF | OCR — pagination non précisée | absorption of metformin. Miglitol: No effect of miglitol was observed on the pharmacokinetics and pharmacodynamics of nifedipine.  |
| 4 | 0.855 | AMOXICILLINE |  | Autre document PDF | 55 | 2 doses) Amoxicillin- clavulanatea (90 mg/kg per day of amoxicillin, with 6.4 mg/kg per day of clavulanate in 2 divided doses) Cef |
| 5 | 0.855 | MÉTHYLDOPA |  | RCP | 2 | Chez l'adulte : débuter habituellement par 250 mg de méthyldopa 2 ou 3 fois par jour pendant les 48 premières heures. Ensuite adap |

**Hybrid** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.030 | NIFEDIPINE |  | Autre document PDF | OCR — pagination non précisée | nifedipine. Nifedipine can increase the exposure to tacrolimus. When nifedipine is co-administered with tacrolimus the blood conce |
| 2 | 0.026 | VALSARTAN |  | RCP | 18 | préservée (créatininémie < 120 µmol/l). A 24 semaines, l’EUA était abaissée (p < 0,001) de 42 % (-24,2 µg/min ; IC 95 % : -40,4 à  |
| 3 | 0.024 | CIPROFLOXACINE |  | Notice | 2 | Sodium This medicine contains less than 1 mmol sodium (23 mg) per tablet, that is to say essentially ‘sodium-free’. 3. How to take |
| 4 | 0.016 | INDAPAMIDE |  | RCP | 7 | Dans le cas d’une association rationnelle, utile pour certains patients, la survenue d’une hypokaliémie ou d’une hyperkaliémie (en |
| 5 | 0.016 | NÉFOPAM |  | Autre document PDF | 6 | use, therefore off-label. Available studies on the efficacy of orally given nefopam are rare, and do not meet contemporary methodo |

### Q17 - Interaction et niveau source
**Original question:** Que rapporte la source du corpus sur l’association entre l’amlodipine et la lercanidipine ? Indique le niveau d’interaction uniquement s’il est explicitement écrit dans le passage.
**French question after normalization:** Que rapporte la source du corpus sur l’association entre l’amlodipine et la lercanidipine ? Indique le niveau d’interaction uniquement s’il est explicitement écrit dans le passage.
**English translation:** What does the source of the corpus report regarding the co‑administration of amlodipine and lercanidipine? Indicate the interaction level only if it is explicitly stated in the passage.
**English dictionary terms:** amlodipine, amlodipine, interactions, drug interactions, other medicines, concomitant use
**BM25 query:** Que rapporte la source du corpus sur l’association entre l’amlodipine et la lercanidipine ? Indique le niveau d’interaction uniquement s’il est explicitement écrit dans le passage. amlodipine amlodipine interactions drug interactions other medicines concomitant use
**Semantic query:** What does the source of the corpus report regarding the co‑administration of amlodipine and lercanidipine? Indicate the interaction level only if it is explicitly stated in the passage. amlodipine amlodipine interactions drug interactions other medicines concomitant use

**BM25** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 38.218 | AMLODIPINE | mibral | RCP | 4 | 4 Chez l’animal, une fibrillation ventriculaire et un collapsus cardiovasculaire létaux ont été observés en association avec une h |
| 2 | 36.558 | AMLODIPINE |  | RCP | OCR — pagination non précisée | Dans les études d'interactions cliniques, I'amlodipine n'a pas affecte les proprietés pharmacocinetiques de I'atorvastatine, la di |
| 3 | 36.189 | AMLODIPINE |  | RCP | OCR — pagination non précisée | pourront étre nécessaires. ###### +InducteursduCYP3A4 Lors de la co - administration d'inducteurs connus du CYP3A4, la concentrati |
| 4 | 35.735 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | alC lassificationOMS C08C C08CA01 C08CA c08 amlodipine derives de la dihydropyridine inhibiteurs calciques sélectifs a<effets vasc |
| 5 | 35.057 | AMLODIPINE |  | RCP | OCR — pagination non précisée | patient traite par tacrolimus impose la surveillance des concentrations plasmatiques de tacrolimus et un ajustement posologique du |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.859 | NÉFOPAM |  | Autre document PDF | 7 | convulsive disorders and is not recommended for the elderly. Addiction potential of intravenous nefopam is believed to be more imp |
| 2 | 0.858 | AMOXICILLINE |  | Autre document PDF | 6 | in fewer visits coded for AOM and fewer antibiotic prescriptions written. Despite significant publicity and awareness of the 2004  |
| 3 | 0.854 | NÉFOPAM |  | Autre document PDF | 11 | [PMC free article] [PubMed] [Google Scholar ] 18. Aubrun F. Clinicaltrials.gov. Post-operative Analgesic Effect of Oral Nefopam: a |
| 4 | 0.853 | NIFEDIPINE |  | Autre document PDF | OCR — pagination non précisée | recommended that digoxin levels be monitored when initiating, adjusting and discontinuing nifedipine extended-release tablet to av |
| 5 | 0.852 | AMLODIPINE |  | Notice | OCR — pagination non précisée | Autres Desinformationsdetailleessurcemedicament sontdisponiblessurlesiteInternet deI'ANsM (France). MINISTERE DU TRAVAIL, DE LA SA |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.025 | AMLODIPINE |  | RCP | OCR — pagination non précisée | DailyMed - AMLODIPINE- a mlodipine besylate tablet An official website of the United States government Here's how you know Y ## NI |
| 2 | 0.016 | AMLODIPINE | mibral | RCP | 4 | 4 Chez l’animal, une fibrillation ventriculaire et un collapsus cardiovasculaire létaux ont été observés en association avec une h |
| 3 | 0.016 | NÉFOPAM |  | Autre document PDF | 7 | convulsive disorders and is not recommended for the elderly. Addiction potential of intravenous nefopam is believed to be more imp |
| 4 | 0.016 | AMLODIPINE |  | RCP | OCR — pagination non précisée | Dans les études d'interactions cliniques, I'amlodipine n'a pas affecte les proprietés pharmacocinetiques de I'atorvastatine, la di |
| 5 | 0.016 | AMOXICILLINE |  | Autre document PDF | 6 | in fewer visits coded for AOM and fewer antibiotic prescriptions written. Despite significant publicity and awareness of the 2004  |

### Q18 - Interaction et surveillance
**Original question:** Que rapporte la source sur l’association amlodipine–rifampicine, et quelle conduite à tenir indique-t-elle ? Distingue le niveau source de l’effet décrit.
**French question after normalization:** Que rapporte la source sur l’association amlodipine–rifampicine, et quelle conduite à tenir indique-t-elle ? Distingue le niveau source de l’effet décrit.
**English translation:** amlodipine driving
**English dictionary terms:** amlodipine, amlodipine, driving, machines, drowsiness
**BM25 query:** Que rapporte la source sur l’association amlodipine–rifampicine, et quelle conduite à tenir indique-t-elle ? Distingue le niveau source de l’effet décrit. amlodipine amlodipine driving machines drowsiness
**Semantic query:** amlodipine driving amlodipine amlodipine driving machines drowsiness

**BM25** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 36.270 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | alC lassificationOMS C08C C08CA01 C08CA c08 amlodipine derives de la dihydropyridine inhibiteurs calciques sélectifs a<effets vasc |
| 2 | 35.289 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | la substance active avec d'autres medicaments, selon le Thesaurus de I'ANSM (France). Elles valent pour toutes les spécialités qui |
| 3 | 35.022 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | DCI 9 medicament(s) enregistre(s) contenant AMLODIPINE SOUS FORME BESYLATE ## * Interactions médicamenteuses Interactions de la su |
| 4 | 34.459 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | C08CA c08 amlodipine derives de la dihydropyridine inhibiteurs calciques sélectifs a<effets vasculaires inhibiteurs calciques syst |
| 5 | 33.350 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | A TENIR Diminution des concentrations plasmatiques de I'antagoniste du Associationdeconseillee avec la nimodipine calcium paraugme |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.865 | AMLODIPINE |  | Notice | OCR — pagination non précisée | Autres Desinformationsdetailleessurcemedicament sontdisponiblessurlesiteInternet deI'ANsM (France). MINISTERE DU TRAVAIL, DE LA SA |
| 2 | 0.861 | AMLODIPINE |  | RCP | OCR — pagination non précisée | amlodipine has been demonstrated in a total of 15 double -b lind, placebo -c ontrolled, randomized studies involving 800 ... ####  |
| 3 | 0.859 | AMLODIPINE |  | RCP | OCR — pagination non précisée | DailyMed - AMLODIPINE- a mlodipine besylate tablet An official website of the United States government Here's how you know Y ## NI |
| 4 | 0.857 | CIPROFLOXACINE |  | Notice | 2 | attempts, or complete suicide), (see Section 2: Warnings and precautions) or hallucinations - pins and needles, unusual sensitivit |
| 5 | 0.856 | AMLODIPINE | mibral | RCP | 5 | été observés et rapportés au cours du traitement par l’amlodipine selon les fréquences suivantes : très fréquent (≥ 1/10) ; fréque |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.030 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | DCI 9 medicament(s) enregistre(s) contenant AMLODIPINE SOUS FORME BESYLATE ## * Interactions médicamenteuses Interactions de la su |
| 2 | 0.029 | AMLODIPINE |  | Notice | OCR — pagination non précisée | actif, I'amlodipine, ce qui peut entrainer une augmentation imprévisible de I'effet hypotenseur de AMLODIPINE ALMUS. ###### Grosse |
| 3 | 0.028 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | la substance active avec d'autres medicaments, selon le Thesaurus de I'ANSM (France). Elles valent pour toutes les spécialités qui |
| 4 | 0.028 | AMLODIPINE |  | RCP | OCR — pagination non précisée | Les donnees cliniques sont insuffisantes concernant I'effet potentiel de I'amlodipine sur la fertilite. Dans une étude menée chez  |
| 5 | 0.028 | AMLODIPINE |  | RCP | OCR — pagination non précisée | amlodipine has been demonstrated in a total of 15 double -b lind, placebo -c ontrolled, randomized studies involving 800 ... ####  |

### Q19 - Interaction avec le dantrolène IV
**Original question:** Que dit le passage sur l’association d’un antagoniste calcique avec le dantrolène administré par voie intraveineuse ? Précise à quel type de preuve le passage fait référence.
**French question after normalization:** Que dit le passage sur l’association d’un antagoniste calcique avec le dantrolène administré par voie intraveineuse ? Précise à quel type de preuve le passage fait référence.
**English translation:** method of administration
**English dictionary terms:** method of administration, route of administration
**BM25 query:** Que dit le passage sur l’association d’un antagoniste calcique avec le dantrolène administré par voie intraveineuse ? Précise à quel type de preuve le passage fait référence. method of administration route of administration
**Semantic query:** method of administration method of administration route of administration

**BM25** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 33.296 | AMLODIPINE | mibral | Autre document PDF | OCR — pagination non précisée | /CONDUITE A TENIR Aucune conduite spécifique indiquée par la .source/RISQUES Avec le dantrolene administré par perfusion : chez I' |
| 2 | 29.846 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | alC lassificationOMS C08C C08CA01 C08CA c08 amlodipine derives de la dihydropyridine inhibiteurs calciques sélectifs a<effets vasc |
| 3 | 29.719 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | C08CA c08 amlodipine derives de la dihydropyridine inhibiteurs calciques sélectifs a<effets vasculaires inhibiteurs calciques syst |
| 4 | 28.935 | DICLOFENAC | biofenac | RCP | 22 | gastro-résistante du comprimé. Les concentrations plasmatiques maximales sont atteintes environ 2 heures après l’administration et |
| 5 | 26.175 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | la substance active avec d'autres medicaments, selon le Thesaurus de I'ANSM (France). Elles valent pour toutes les spécialités qui |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.836 | NÉFOPAM |  | Autre document PDF | 4 | hospital-community practice. Seventy-two percent were senior physicians. Twenty percent (105 responders) reported daily prescripti |
| 2 | 0.829 | CÉFIXIME |  | Autre document PDF | 74 | injudicious use of such tests may drive overtreatment and overly broad antibiotic use. Supplementary Data Supplementary materials  |
| 3 | 0.829 | NÉFOPAM |  | Autre document PDF | 5 | modality of oral administration. Figure 1 illustrates nefopam prescription patterns in unit dose (A), time interval between prescr |
| 4 | 0.828 | CÉFIXIME |  | Autre document PDF | 97 | SHEA, Government of Manitoba, and ESCMID. A. S. served as an advisor for Spero; received funding from NIH; and engaged in activity |
| 5 | 0.828 | AMOXICILLINE |  | Autre document PDF | 13 | emergency medicine, and guideline methodology. All panel members reviewed the AAP policy on conflict of interest and voluntary dis |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.016 | AMLODIPINE | mibral | Autre document PDF | OCR — pagination non précisée | /CONDUITE A TENIR Aucune conduite spécifique indiquée par la .source/RISQUES Avec le dantrolene administré par perfusion : chez I' |
| 2 | 0.016 | NÉFOPAM |  | Autre document PDF | 4 | hospital-community practice. Seventy-two percent were senior physicians. Twenty percent (105 responders) reported daily prescripti |
| 3 | 0.016 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | alC lassificationOMS C08C C08CA01 C08CA c08 amlodipine derives de la dihydropyridine inhibiteurs calciques sélectifs a<effets vasc |
| 4 | 0.016 | CÉFIXIME |  | Autre document PDF | 74 | injudicious use of such tests may drive overtreatment and overly broad antibiotic use. Supplementary Data Supplementary materials  |
| 5 | 0.016 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | C08CA c08 amlodipine derives de la dihydropyridine inhibiteurs calciques sélectifs a<effets vasculaires inhibiteurs calciques syst |

### Q20 - Clindamycine et ciclosporine
**Original question:** Selon le passage du corpus, quel changement est rapporté pour les concentrations sanguines de ciclosporine et quel suivi est mentionné ? Si le niveau exact n’apparaît pas dans le passage, ne le déduis pas.
**French question after normalization:** Selon le passage du corpus, quel changement est rapporté pour les concentrations sanguines de ciclosporine et quel suivi est mentionné ? Si le niveau exact n’apparaît pas dans le passage, ne le déduis pas.
**English translation:** According to the passage from the corpus, what change is reported for the blood concentrations of ciclosporine and what monitoring is mentioned? If the exact level does not appear in the passage, do not infer it.
**English dictionary terms:** None
**BM25 query:** Selon le passage du corpus, quel changement est rapporté pour les concentrations sanguines de ciclosporine et quel suivi est mentionné ? Si le niveau exact n’apparaît pas dans le passage, ne le déduis pas.
**Semantic query:** According to the passage from the corpus, what change is reported for the blood concentrations of ciclosporine and what monitoring is mentioned? If the exact level does not appear in the passage, do not infer it.

**BM25** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 23.818 | MÉTHYLDOPA |  | RCP | 5 | conduites sur deux espèces. En clinique, l'analyse d'un nombre élevé de grossesses exposées n'a apparemment révélé aucun effet mal |
| 2 | 17.467 | LOSARTAN |  | RCP | 21 | dose moyenne de 0,3 mg/kg/jour (n = 34), ou une forte dose de 0,7 mg/kg/jour (n = 34). 27 de ces patients étaient des nourrissons, |
| 3 | 17.194 | DICLOFENAC |  | RCP | 19 | (40 nanomoles/L) peuvent être atteintes en 24 heures (16 heures) après administration de diclofénac sodique, comprimés pelliculés  |
| 4 | 16.881 | DICLOFENAC |  | RCP | 19 | Page 19 sur 22 Version : 04 BIOFENAC® LP 75mg, permet également d’administrer la dose maximale de 150mg /jour, en deux prises dist |
| 5 | 16.815 | DICLOFENAC | biofenac | RCP | 22 | gastro-résistante du comprimé. Les concentrations plasmatiques maximales sont atteintes environ 2 heures après l’administration et |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.841 | CIPROFLOXACINE |  | Notice | 2 | of white blood cell - decreased appetite (anorexia) - hyperactivity or agitation - headache, dizziness, sleeping problems, or tast |
| 2 | 0.841 | CÉFIXIME |  | Autre document PDF | 47 | mortality was the only outcome that was defined consistently across these studies. Note that mortality in these observational stud |
| 3 | 0.838 | CÉFIXIME |  | Autre document PDF | 63 | to other antibiotic classes, and because FQ resistance is more prevalent than resistance to some other classes (eg, carbapenems).  |
| 4 | 0.837 | CIPROFLOXACINE |  | Notice | 2 | leading to thoughts of suicide, suicide attempts, or completed suicide) (see Section 2: Warnings and precautions) - migraine, dist |
| 5 | 0.837 | CIPROFLOXACINE |  | Notice | 2 | attempts, or complete suicide), (see Section 2: Warnings and precautions) or hallucinations - pins and needles, unusual sensitivit |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.016 | CIPROFLOXACINE |  | Notice | 2 | of white blood cell - decreased appetite (anorexia) - hyperactivity or agitation - headache, dizziness, sleeping problems, or tast |
| 2 | 0.016 | MÉTHYLDOPA |  | RCP | 5 | conduites sur deux espèces. En clinique, l'analyse d'un nombre élevé de grossesses exposées n'a apparemment révélé aucun effet mal |
| 3 | 0.016 | CÉFIXIME |  | Autre document PDF | 47 | mortality was the only outcome that was defined consistently across these studies. Note that mortality in these observational stud |
| 4 | 0.016 | LOSARTAN |  | RCP | 21 | dose moyenne de 0,3 mg/kg/jour (n = 34), ou une forte dose de 0,7 mg/kg/jour (n = 34). 27 de ces patients étaient des nourrissons, |
| 5 | 0.016 | CÉFIXIME |  | Autre document PDF | 63 | to other antibiotic classes, and because FQ resistance is more prevalent than resistance to some other classes (eg, carbapenems).  |

### Q21 - Clindamycine et tacrolimus
**Original question:** Selon le passage du corpus, quel changement est rapporté pour les concentrations sanguines de tacrolimus et quel suivi est mentionné ? Si le niveau exact n’apparaît pas dans le passage, ne le déduis pas.
**French question after normalization:** Selon le passage du corpus, quel changement est rapporté pour les concentrations sanguines de tacrolimus et quel suivi est mentionné ? Si le niveau exact n’apparaît pas dans le passage, ne le déduis pas.
**English translation:** According to the passage from the corpus, what change is reported for the blood concentrations of tacrolimus and what monitoring is mentioned? If the exact level does not appear in the passage, do not infer it.
**English dictionary terms:** None
**BM25 query:** Selon le passage du corpus, quel changement est rapporté pour les concentrations sanguines de tacrolimus et quel suivi est mentionné ? Si le niveau exact n’apparaît pas dans le passage, ne le déduis pas.
**Semantic query:** According to the passage from the corpus, what change is reported for the blood concentrations of tacrolimus and what monitoring is mentioned? If the exact level does not appear in the passage, do not infer it.

**BM25** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 23.818 | MÉTHYLDOPA |  | RCP | 5 | conduites sur deux espèces. En clinique, l'analyse d'un nombre élevé de grossesses exposées n'a apparemment révélé aucun effet mal |
| 2 | 17.467 | LOSARTAN |  | RCP | 21 | dose moyenne de 0,3 mg/kg/jour (n = 34), ou une forte dose de 0,7 mg/kg/jour (n = 34). 27 de ces patients étaient des nourrissons, |
| 3 | 17.194 | DICLOFENAC |  | RCP | 19 | (40 nanomoles/L) peuvent être atteintes en 24 heures (16 heures) après administration de diclofénac sodique, comprimés pelliculés  |
| 4 | 16.881 | DICLOFENAC |  | RCP | 19 | Page 19 sur 22 Version : 04 BIOFENAC® LP 75mg, permet également d’administrer la dose maximale de 150mg /jour, en deux prises dist |
| 5 | 16.815 | DICLOFENAC | biofenac | RCP | 22 | gastro-résistante du comprimé. Les concentrations plasmatiques maximales sont atteintes environ 2 heures après l’administration et |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.840 | NIFEDIPINE |  | Autre document PDF | OCR — pagination non précisée | nifedipine. Nifedipine can increase the exposure to tacrolimus. When nifedipine is co-administered with tacrolimus the blood conce |
| 2 | 0.836 | CÉFIXIME |  | Autre document PDF | 24 | including levofloxacin in the ASPECT-cUTI trial [18], carbapenems in 4 trials [15–17, 22], and PT in the TANGO I and ALLIUM trials |
| 3 | 0.834 | NIFEDIPINE |  | Autre document PDF | OCR — pagination non précisée | during concomitant therapy. Blood pressure should be monitored and a reduction of the dose of nifedipine considered. Fluoxetine, a |
| 4 | 0.832 | CÉFIXIME |  | Autre document PDF | 47 | mortality was the only outcome that was defined consistently across these studies. Note that mortality in these observational stud |
| 5 | 0.832 | CÉFIXIME |  | Autre document PDF | 63 | to other antibiotic classes, and because FQ resistance is more prevalent than resistance to some other classes (eg, carbapenems).  |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.016 | MÉTHYLDOPA |  | RCP | 5 | conduites sur deux espèces. En clinique, l'analyse d'un nombre élevé de grossesses exposées n'a apparemment révélé aucun effet mal |
| 2 | 0.016 | NIFEDIPINE |  | Autre document PDF | OCR — pagination non précisée | nifedipine. Nifedipine can increase the exposure to tacrolimus. When nifedipine is co-administered with tacrolimus the blood conce |
| 3 | 0.016 | CÉFIXIME |  | Autre document PDF | 24 | including levofloxacin in the ASPECT-cUTI trial [18], carbapenems in 4 trials [15–17, 22], and PT in the TANGO I and ALLIUM trials |
| 4 | 0.016 | LOSARTAN |  | RCP | 21 | dose moyenne de 0,3 mg/kg/jour (n = 34), ou une forte dose de 0,7 mg/kg/jour (n = 34). 27 de ces patients étaient des nourrissons, |
| 5 | 0.016 | DICLOFENAC |  | RCP | 19 | (40 nanomoles/L) peuvent être atteintes en 24 heures (16 heures) après administration de diclofénac sodique, comprimés pelliculés  |

### Q22 - Clindamycine et curares
**Original question:** Que rapporte la source sur la clindamycine administrée par voie parentérale ou péritonéale avec un curare ? Indique la surveillance décrite et le niveau source seulement s’il est explicitement disponible.
**French question after normalization:** Que rapporte la source sur la clindamycine administrée par voie parentérale ou péritonéale avec un curare ? Indique la surveillance décrite et le niveau source seulement s’il est explicitement disponible.
**English translation:** clindamycin
**English dictionary terms:** clindamycin, clindamycine, clindamycine
**BM25 query:** Que rapporte la source sur la clindamycine administrée par voie parentérale ou péritonéale avec un curare ? Indique la surveillance décrite et le niveau source seulement s’il est explicitement disponible. clindamycin clindamycine clindamycine
**Semantic query:** clindamycin clindamycin clindamycine clindamycine

**BM25** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 40.755 | CLINDAMYCINE | clinaram | Autre document PDF | 5 | CLINARAM150mggelule:équivalentsenAlgerie/DwaDZ Controle plus fréquent de I'INR. Adaptation AugmentationdeI'effetdeI'antivitamineK  |
| 2 | 39.966 | CLINDAMYCINE | derma-t | Autre document PDF | 5 | DERMA-T1%(10mg/ml):équivalentsenAlgerie/DwaDZ Précaution d'emploi Aucunmedicamentacettesubstancedanslanomenclature SUBSTANCE ANTIV |
| 3 | 39.966 | CLINDAMYCINE | derma-t | Autre document PDF | 5 | DERMA-T1%(10mg/ml):équivalentsenAlgerie/DwaDZ Précaution d'emploi Aucunmedicamentacettesubstancedanslanomenclature SUBSTANCE ANTIV |
| 4 | 38.043 | CLINDAMYCINE | acnestop | Autre document PDF | 5 | ACNESTOP 1% (10 mg/ml): équivalents en Algerie/ DwaDZ ADSORBANTS Précaution d'emploi Aucun médicament a cette substance dansla nom |
| 5 | 35.869 | CLINDAMYCINE | acnestop | Autre document PDF | OCR — pagination non précisée | : é <u>quivalents en Algérie I DwaDZ</u> via la classe SUBSTANCES A ABSORPTION REDUITE PAR LES TOPIQUES GASTR O- INTESTINAUX, ANTI |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.894 | CLINDAMYCINE | clinaram | Autre document PDF | 7 | CLINARAM150mggelule:équivalentsenAlgerie/DwaDZ https://www. /medicament/enregistrement/2988/clinaram-150mg-gelule#interactions 7/7 |
| 2 | 0.889 | CLINDAMYCINE | derma-t | Autre document PDF | 7 | DERMA-T1%(10mg/ml):équivalentsenAlgerie/DwaDZ https://www. /medicament/enregistrement/1818/derma-t-1-10mg-ml-solution-dermique#mem |
| 3 | 0.887 | CLINDAMYCINE |  | RCP | 12 | BasedeDonneesPubliquedesMedicaments 11.DOSIMETRIE↑ Sans objet. 12.INSTRUCTIONSPOURLAPREPARATIONDES RADIOPHARMACEUTIQUES Sans objet |
| 4 | 0.886 | CLINDAMYCINE |  | Autre document PDF | 3 | BasedeDonneesPubliquedesMedicaments Valeur deI'ASMR Avis Motif deI'évaluation Resume de I'avis Absenced'ameliorationdu service med |
| 5 | 0.885 | CLINDAMYCINE | derma-t | Autre document PDF | 7 | DERMA-T1%(10mg/ml):équivalentsenAlgerie/DwaDz https://www. /medicament/enregistrement/1818/derma-t-1-10mg-ml-solution-dermique#int |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.030 | CLINDAMYCINE |  | RCP | 9 | BasedeDonneesPubliquedesMedicaments Corynebacterium jeikeium Enterocoques(autres que Enterococcusfaecium) Listeria Nocardiaasteroi |
| 2 | 0.029 | CLINDAMYCINE | CLINARAM | Nomenclature | nom commercial CLINARAM | CLINARAM est un nom commercial de la DCI clindamycine (dénomination commune internationale : clindamycine). Nomenclature pharmaceu |
| 3 | 0.028 | CLINDAMYCINE | DENACINE | Nomenclature | nom commercial DENACINE | DENACINE est un nom commercial de la DCI clindamycine (dénomination commune internationale : clindamycine). Nomenclature pharmaceu |
| 4 | 0.028 | CLINDAMYCINE | DERMA-T | Nomenclature | nom commercial DERMA-T | DERMA-T est un nom commercial de la DCI clindamycine (dénomination commune internationale : clindamycine). Nomenclature pharmaceut |
| 5 | 0.027 | CLINDAMYCINE | ACNESTOP | Nomenclature | nom commercial ACNESTOP | ACNESTOP est un nom commercial de la DCI clindamycine (dénomination commune internationale : clindamycine). Nomenclature pharmaceu |

### Q23 - Gentamicine et ataluren
**Original question:** Quel niveau source est associé à l’interaction avec l’ataluren dans le document, quel risque est cité et quelle conduite spécifique la source indique-t-elle ?
**French question after normalization:** Quel niveau source est associé à l’interaction avec l’ataluren dans le document, quel risque est cité et quelle conduite spécifique la source indique-t-elle ?
**English translation:** What source level is associated with the interaction with ataluren in the document, what risk is cited, and what specific management does the source indicate?
**English dictionary terms:** interactions, drug interactions, other medicines, concomitant use, driving, machines, drowsiness
**BM25 query:** Quel niveau source est associé à l’interaction avec l’ataluren dans le document, quel risque est cité et quelle conduite spécifique la source indique-t-elle ? interactions drug interactions other medicines concomitant use driving machines drowsiness
**Semantic query:** What source level is associated with the interaction with ataluren in the document, what risk is cited, and what specific management does the source indicate? interactions drug interactions other medicines concomitant use driving machines drowsiness

**BM25** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 33.393 | GENTAMICINE | gentacine | Autre document PDF | 4 | GENTACINE40mg/ml(80mg/2ml):équivalents/DwaDZ D06AX D06A antibiotiques et agents D autres antibiotiques a usage < antibiotiques a u |
| 2 | 33.317 | GENTAMICINE | genta_80 | Autre document PDF | 4 | GENTA 80 40 mg/ml(80 mg/2 ml) :équivalents/ DwaDZ Classification ATC Anatomical TherapeuticChemical—ClassificationOMS D06 D06AX D0 |
| 3 | 32.173 | GENTAMICINE | gentacine | Autre document PDF | 4 | GENTACINE40mg/ml(80mg/2ml):équivalents/DwaDZ D06AX D06A antibiotiques et agents D autres antibiotiques a usage < antibiotiques a u |
| 4 | 32.123 | GENTAMICINE | genta_80 | Autre document PDF | 4 | GENTA 80 40 mg/ml(80 mg/2 ml) :équivalents/ DwaDZ Classification ATC Anatomical TherapeuticChemical—ClassificationOMS D06 D06AX D0 |
| 5 | 30.024 | NAPROXENE |  | Autre document PDF | 7 | Nervous System:anxiety, asthenia, confusion, nervousness, paresthesia, somnolence, tremors, convulsions, coma, hallucinations Resp |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.859 | CÉFIXIME |  | Autre document PDF | 9 | rate (1% or less) compared with the above 5% mortality rates reported in observational studies examining the consequences of inapp |
| 2 | 0.858 | AMOXICILLINE |  | Autre document PDF | 14 | articles. PubMed was searched by using the single search term “acute otitis media,” approximately every 6 months from June 2009 th |
| 3 | 0.857 | AZITHROMYCINE |  | Notice | 1 | that you tell your doctor if you are using any of the following medicines: • Atorvastatin and other medicines from the statins gro |
| 4 | 0.857 | CÉFIXIME |  | Autre document PDF | 64 | Implementation Issues (Taking it to the Bedside) The treating clinician who has just diagnosed a patient with cUTI may not have in |
| 5 | 0.856 | AMOXICILLINE |  | Autre document PDF | 13 | emergency medicine, and guideline methodology. All panel members reviewed the AAP policy on conflict of interest and voluntary dis |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.016 | CÉFIXIME |  | Autre document PDF | 9 | rate (1% or less) compared with the above 5% mortality rates reported in observational studies examining the consequences of inapp |
| 2 | 0.016 | GENTAMICINE | gentacine | Autre document PDF | 4 | GENTACINE40mg/ml(80mg/2ml):équivalents/DwaDZ D06AX D06A antibiotiques et agents D autres antibiotiques a usage < antibiotiques a u |
| 3 | 0.016 | AMOXICILLINE |  | Autre document PDF | 14 | articles. PubMed was searched by using the single search term “acute otitis media,” approximately every 6 months from June 2009 th |
| 4 | 0.016 | GENTAMICINE | genta_80 | Autre document PDF | 4 | GENTA 80 40 mg/ml(80 mg/2 ml) :équivalents/ DwaDZ Classification ATC Anatomical TherapeuticChemical—ClassificationOMS D06 D06AX D0 |
| 5 | 0.016 | AZITHROMYCINE |  | Notice | 1 | that you tell your doctor if you are using any of the following medicines: • Atorvastatin and other medicines from the statins gro |

### Q24 - Gentamicine et autres aminosides
**Original question:** Que précise la source sur l’administration simultanée d’un autre aminoside ? Mentionne les risques décrits et conserve le niveau tel qu’il est libellé dans le passage.
**French question after normalization:** Que précise la source sur l’administration simultanée d’un autre aminoside ? Mentionne les risques décrits et conserve le niveau tel qu’il est libellé dans le passage.
**English translation:** What does the source specify regarding the simultaneous administration of another aminoglycoside? Mention the described risks and retain the wording as it appears in the passage.
**English dictionary terms:** None
**BM25 query:** Que précise la source sur l’administration simultanée d’un autre aminoside ? Mentionne les risques décrits et conserve le niveau tel qu’il est libellé dans le passage.
**Semantic query:** What does the source specify regarding the simultaneous administration of another aminoglycoside? Mention the described risks and retain the wording as it appears in the passage.

**BM25** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 20.991 | GENTAMICINE | genta_80 | Autre document PDF | 5 | GENTA 80 40 mg/ml(80mg/2ml) :équivalents/ DwaDZ A prendre en compte Contre-indication CLASSE AUTRESAMINOSIDES CONDUITE A TENIR RIS |
| 2 | 20.943 | GENTAMICINE | genta_80 | Autre document PDF | 5 | GENTA 80 40 mg/ml(80mg/2ml) :équivalents/ DwaDZ A prendre en compte Contre-indication CLASSE AUTRESAMINOSIDES CONDUITE A TENIR RIS |
| 3 | 18.166 | GENTAMICINE | s_genta | Autre document PDF | 5 | S-GENTA 10 mg/ml : équivalents en Algerie/DwaDZ Aucune conduite spécifique indiquée par la Risque de potentialisation de la toxici |
| 4 | 17.937 | GENTAMICINE | genta_80 | RCP | 6 | BasedeDonneesPubliquedesMedicaments ·Cirrhose de grades B et C selon la classification de Child-Pugh, · Myasthénie, d'injection, · |
| 5 | 17.713 | GENTAMICINE | s_genta | Autre document PDF | 5 | S-GENTA 10 mg/ml : équivalents en Algerie/DwaDZ Aucune conduite spécifique indiquée par la Risque de potentialisation de la toxici |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.867 | CÉFIXIME |  | Autre document PDF | 28 | compared systemically administered aminoglycosides as a single drug (monotherapy) versus another systemically administered single  |
| 2 | 0.866 | CÉFIXIME |  | Autre document PDF | 31 | Aminoglycosides are now given once daily for cUTI [53], and close consultation with a pharmacist is advised to adjust the dose and |
| 3 | 0.862 | CÉFIXIME |  | Autre document PDF | 30 | −0.1%, 95% CI: −0.1% to 0%/adjusted RR: 0.98; 95% CI: 0.97 to 1.00 and RD: 1.3%; 95% CI: −5.4% to 14.4%/OR: 1.14, 95% CI: 0.46 to  |
| 4 | 0.860 | CÉFIXIME |  | Autre document PDF | 28 | stewardship considerations and uncertainties about real-world effectiveness. Care should be taken to ensure adequate dosing in pat |
| 5 | 0.858 | CÉFIXIME |  | Autre document PDF | 29 | in which aminoglycoside resistance frequently went unreported) suggested similar performance of aminoglycosides versus comparators |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.016 | CÉFIXIME |  | Autre document PDF | 28 | compared systemically administered aminoglycosides as a single drug (monotherapy) versus another systemically administered single  |
| 2 | 0.016 | GENTAMICINE | genta_80 | Autre document PDF | 5 | GENTA 80 40 mg/ml(80mg/2ml) :équivalents/ DwaDZ A prendre en compte Contre-indication CLASSE AUTRESAMINOSIDES CONDUITE A TENIR RIS |
| 3 | 0.016 | CÉFIXIME |  | Autre document PDF | 31 | Aminoglycosides are now given once daily for cUTI [53], and close consultation with a pharmacist is advised to adjust the dose and |
| 4 | 0.016 | GENTAMICINE | genta_80 | Autre document PDF | 5 | GENTA 80 40 mg/ml(80mg/2ml) :équivalents/ DwaDZ A prendre en compte Contre-indication CLASSE AUTRESAMINOSIDES CONDUITE A TENIR RIS |
| 5 | 0.016 | CÉFIXIME |  | Autre document PDF | 30 | −0.1%, 95% CI: −0.1% to 0%/adjusted RR: 0.98; 95% CI: 0.97 to 1.00 and RD: 1.3%; 95% CI: −5.4% to 14.4%/OR: 1.14, 95% CI: 0.46 to  |

### Q25 - Périndopril et sacubitril
**Original question:** Quel niveau source le document associe-t-il à cette interaction et quel risque mentionne-t-il ? Donne le nom du fichier et la page du passage.
**French question after normalization:** Quel niveau source le document associe-t-il à cette interaction et quel risque mentionne-t-il ? Donne le nom du fichier et la page du passage.
**English translation:** What source level does the document associate with this interaction, and what risk does it mention? Provide the file name and the page of the passage.
**English dictionary terms:** interactions, drug interactions, other medicines, concomitant use
**BM25 query:** Quel niveau source le document associe-t-il à cette interaction et quel risque mentionne-t-il ? Donne le nom du fichier et la page du passage. interactions drug interactions other medicines concomitant use
**Semantic query:** What source level does the document associate with this interaction, and what risk does it mention? Provide the file name and the page of the passage. interactions drug interactions other medicines concomitant use

**BM25** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 30.024 | NAPROXENE |  | Autre document PDF | 7 | Nervous System:anxiety, asthenia, confusion, nervousness, paresthesia, somnolence, tremors, convulsions, coma, hallucinations Resp |
| 2 | 29.664 | NAPROXENE |  | Autre document PDF | 7 | function. NSAIDs and Salicylates Clinical Impact: Concomitant use of naproxen with other NSAIDs or salicylates (e.g., diflunisal,  |
| 3 | 29.493 | NAPROXENE |  | Autre document PDF | 8 | Intervention: During concomitant use of naproxen sodium and pemetrexed, in patients with renal impairment whose creatinine clearan |
| 4 | 28.791 | NAPROXENE |  | Autre document PDF | 13 | Advise females of reproductive potential who desire pregnancy that NSAIDs, including naproxen sodium, may be associated with a rev |
| 5 | 27.732 | NIFEDIPINE |  | Autre document PDF | OCR — pagination non précisée | Drug Interactions Nifedipine is mainly eliminated by metabolism and is a substrate of CYP3A. Inhibitors and inducers of CYP3A can  |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.883 | NÉFOPAM |  | Autre document PDF | 11 | [PMC free article] [PubMed] [Google Scholar ] 18. Aubrun F. Clinicaltrials.gov. Post-operative Analgesic Effect of Oral Nefopam: a |
| 2 | 0.868 | AMOXICILLINE |  | Autre document PDF | 12 | environment, and/or health care delivery system? 6. What adverse effects have been observed for treatments for which outcomes are  |
| 3 | 0.866 | AMOXICILLINE |  | Autre document PDF | 118 | thereof at home. Furthermore, blocking cerumen encountered by parent-examiners can be removed when the child is not ill and irrita |
| 4 | 0.866 | AMOXICILLINE |  | Autre document PDF | 34 | on successful implementation of a similar policy in the state of New York74 and the use of a similar paradigm in many countries in |
| 5 | 0.865 | CÉFIXIME |  | Autre document PDF | 59 | catheters) are associated with risk of having a multidrug- resistant organism. These factors may all relate to the common pathway  |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.029 | NAPROXENE |  | Autre document PDF | 7 | function. NSAIDs and Salicylates Clinical Impact: Concomitant use of naproxen with other NSAIDs or salicylates (e.g., diflunisal,  |
| 2 | 0.029 | NAPROXENE |  | Autre document PDF | 7 | Nervous System:anxiety, asthenia, confusion, nervousness, paresthesia, somnolence, tremors, convulsions, coma, hallucinations Resp |
| 3 | 0.028 | NAPROXENE |  | Autre document PDF | 7 | marked during the washout period of naproxen ( see 12.2Pharmacodynamics) . There is reason to expect that the interaction would be |
| 4 | 0.016 | NÉFOPAM |  | Autre document PDF | 11 | [PMC free article] [PubMed] [Google Scholar ] 18. Aubrun F. Clinicaltrials.gov. Post-operative Analgesic Effect of Oral Nefopam: a |
| 5 | 0.016 | AMOXICILLINE |  | Autre document PDF | 12 | environment, and/or health care delivery system? 6. What adverse effects have been observed for treatments for which outcomes are  |

### Q26 - Losartan et diurétiques épargneurs de potassium
**Original question:** Que dit la source sur l’association du losartan avec les diurétiques épargneurs de potassium ? Présente séparément le niveau général et les précautions particulières mentionnées pour la spironolactone ou l’éplérénone.
**French question after normalization:** Que dit la source sur l’association du losartan avec les diurétiques épargneurs de potassium ? Présente séparément le niveau général et les précautions particulières mentionnées pour la spironolactone ou l’éplérénone.
**English translation:** losartan spironolactone warnings potassium
**English dictionary terms:** losartan, losartan, spironolactone, spironolactone, warnings, precautions, potassium, hyperkalaemia, hyperkalemia
**BM25 query:** Que dit la source sur l’association du losartan avec les diurétiques épargneurs de potassium ? Présente séparément le niveau général et les précautions particulières mentionnées pour la spironolactone ou l’éplérénone. losartan losartan spironolactone spironolactone warnings precautions potassium hyperkalaemia hyperkalemia
**Semantic query:** losartan spironolactone warnings potassium losartan losartan spironolactone spironolactone warnings precautions potassium hyperkalaemia hyperkalemia

**BM25** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 52.757 | SPIRONOLACTONE |  | RCP | 6 | c’est-à-dire qu’il est essentiellement « sans sodium ». 4.5. Interactions avec d'autres médicaments et autres formes d'interaction |
| 2 | 48.926 | SPIRONOLACTONE |  | Notice | 4 | · médicaments de la même famille que la spironolactone (diurétiques épargneurs de potassium : tels que l’amiloride, le canrénoate  |
| 3 | 48.758 | SPIRONOLACTONE |  | Notice | 2 | fonctionnent mal (insuffisance rénale sévère ou aiguë, insuffisance rénale modérée chez l’enfant), · si votre foie fonctionne mal  |
| 4 | 47.282 | LOSARTAN |  | Autre document PDF | 2 | DailyMed-LOSARTANPOTASSIUM 25 MG-losartan potassium tablet,film coated LOSARTAN POTASSIUM 50 MG-losarta... BOXEDWARNING (WHAT IS T |
| 5 | 47.248 | LOSARTAN |  | Autre document PDF | 7 | a été observé dans une étude clinique que le fluconazole (un inhibiteur du CYP2C9) diminue l'exposition au métabolite actif d'envi |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.897 | SPIRONOLACTONE |  | RCP | 4 | de plusieurs médicaments bloquant le système rénine-angiotensine- aldostérone, il faut évaluer soigneusement le rapport bénéfice/r |
| 2 | 0.895 | SPIRONOLACTONE |  | RCP | 6 | c’est-à-dire qu’il est essentiellement « sans sodium ». 4.5. Interactions avec d'autres médicaments et autres formes d'interaction |
| 3 | 0.894 | LOSARTAN |  | Autre document PDF | 4 | qu'ils soient diabétiques ou non. Dans une étude clinique menée chez des patients diabétiques de type 2 présentant une néphropathi |
| 4 | 0.894 | SPIRONOLACTONE |  | RCP | 7 | Hyperkaliémie potentiellement létale notamment chez l'insuffisant rénal (addition des effets hyperkaliémiants). Contre-indiquée sa |
| 5 | 0.892 | SPIRONOLACTONE |  | RCP | 6 | Hypotension et altération de la fonction rénale Une diurèse excessive peut entraîner une déshydratation symptomatique, une hypoten |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.033 | SPIRONOLACTONE |  | RCP | 6 | c’est-à-dire qu’il est essentiellement « sans sodium ». 4.5. Interactions avec d'autres médicaments et autres formes d'interaction |
| 2 | 0.031 | LOSARTAN |  | Autre document PDF | 4 | qu'ils soient diabétiques ou non. Dans une étude clinique menée chez des patients diabétiques de type 2 présentant une néphropathi |
| 3 | 0.030 | SPIRONOLACTONE |  | RCP | 7 | Hyperkaliémie potentiellement létale notamment chez l'insuffisant rénal (addition des effets hyperkaliémiants). Contre-indiquée sa |
| 4 | 0.029 | SPIRONOLACTONE |  | RCP | 4 | Ce médicament ne doit jamais être utilisé en cas de : · insuffisance rénale sévère ou aiguë notamment : anurie, dysfonctionnement  |
| 5 | 0.029 | SPIRONOLACTONE |  | RCP | 13 | Des troubles électrolytiques et une hyponatrémie peuvent être observés. Sous spironolactone, le potassium sérique peut augmenter m |

### Q27 - Vérification d’une interaction par le graphe
**Original question:** Le graphe actuel contient-il une relation d’interaction entre le losartan et le sacubitril ? Réponds à partir des relations réellement présentes dans le graphe et indique quelle preuve supplémentaire serait nécessaire pour donner un niveau d’interaction.
**French question after normalization:** Le graphe actuel contient-il une relation d’interaction entre le losartan et le sacubitril ? Réponds à partir des relations réellement présentes dans le graphe et indique quelle preuve supplémentaire serait nécessaire pour donner un niveau d’interaction.
**English translation:** Does the current graph contain an interaction relationship between losartan and sacubitril? Answer based on the relationships actually present in the graph and indicate what additional evidence would be required to assign an interaction level.
**English dictionary terms:** losartan, losartan, interactions, drug interactions, other medicines, concomitant use
**BM25 query:** Le graphe actuel contient-il une relation d’interaction entre le losartan et le sacubitril ? Réponds à partir des relations réellement présentes dans le graphe et indique quelle preuve supplémentaire serait nécessaire pour donner un niveau d’interaction. losartan losartan interactions drug interactions other medicines concomitant use
**Semantic query:** Does the current graph contain an interaction relationship between losartan and sacubitril? Answer based on the relationships actually present in the graph and indicate what additional evidence would be required to assign an interaction level. losartan losartan interactions drug interactions other medicines concomitant use

**BM25** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 42.588 | LOSARTAN |  | Autre document PDF | 8 | contient des composants qui inhibent les enzymes CYP450 et peuvent diminuer la concentration du métabolite actif du losartan, ce q |
| 2 | 35.668 | LOSARTAN |  | Autre document PDF | 7 | blocage du SRAA par co-administration d’un IEC, d’un antagoniste des récepteurs de l'angiotensine II ou de l’aliskiren n'est donc  |
| 3 | 33.241 | NAPROXENE |  | Autre document PDF | 7 | Nervous System:anxiety, asthenia, confusion, nervousness, paresthesia, somnolence, tremors, convulsions, coma, hallucinations Resp |
| 4 | 31.812 | NAPROXENE |  | Autre document PDF | 8 | Intervention: During concomitant use of naproxen sodium and pemetrexed, in patients with renal impairment whose creatinine clearan |
| 5 | 30.792 | LOSARTAN |  | Autre document PDF | 8 | La prudence s'impose en cas de co-administration de lithium et de losartan. Si cette association s'avère indispensable, il est rec |

**Semantic** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.854 | NAPROXENE |  | Autre document PDF | 10 | in peripheral tissues. 12.2 Pharmacodynamics In a healthy volunteer study, 10 days of concomitant administration of naproxen 220 m |
| 2 | 0.851 | CÉFIXIME |  | Autre document PDF | 18 | ranged 15% to 27% compared with 0.5% to 6% for the novel comparator agents, which were doripenem [35], ceftolozane– tazobactam (AS |
| 3 | 0.850 | AMOXICILLINE |  | Autre document PDF | 13 | measures. Some of the data for analysis were abstracted by a biostatistician and checked by a physician reviewer. A sequential res |
| 4 | 0.850 | CÉFIXIME |  | Autre document PDF | 65 | Step 4: Antibiogram (Tailoring Empiric Antibiotic Therapy in Septic Patients) In patients with cUTI (including pyelonephritis), sh |
| 5 | 0.847 | CÉFIXIME |  | Autre document PDF | 19 | often have comorbidities or risk factors for poor outcomes than patients with more susceptible organisms [37–40]. Recurrence of in |

**Hybrid** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.025 | NAPROXENE |  | Autre document PDF | 7 | marked during the washout period of naproxen ( see 12.2Pharmacodynamics) . There is reason to expect that the interaction would be |
| 2 | 0.016 | LOSARTAN |  | Autre document PDF | 8 | contient des composants qui inhibent les enzymes CYP450 et peuvent diminuer la concentration du métabolite actif du losartan, ce q |
| 3 | 0.016 | NAPROXENE |  | Autre document PDF | 10 | in peripheral tissues. 12.2 Pharmacodynamics In a healthy volunteer study, 10 days of concomitant administration of naproxen 220 m |
| 4 | 0.016 | CÉFIXIME |  | Autre document PDF | 18 | ranged 15% to 27% compared with 0.5% to 6% for the novel comparator agents, which were doripenem [35], ceftolozane– tazobactam (AS |
| 5 | 0.016 | LOSARTAN |  | Autre document PDF | 7 | blocage du SRAA par co-administration d’un IEC, d’un antagoniste des récepteurs de l'angiotensine II ou de l’aliskiren n'est donc  |

### Q28 - Chaîne à deux étapes dans le graphe
**Original question:** En suivant les relations du graphe, quelle DCI est associée à COZZAR, puis quel code ATC est relié à cette DCI ? Donne les relations et leur source.
**French question after normalization:** En suivant les relations du graphe, quelle DCI est associée à COZZAR, puis quel code ATC est relié à cette DCI ? Donne les relations et leur source. (DCI : COZZAR = DCI losartan)
**English translation:** losartan
**English dictionary terms:** None
**BM25 query:** En suivant les relations du graphe, quelle DCI est associée à COZZAR, puis quel code ATC est relié à cette DCI ? Donne les relations et leur source. (DCI : COZZAR = DCI losartan)
**Semantic query:** losartan

**BM25** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 49.669 | LOSARTAN | COZZAR | Nomenclature | nom commercial COZZAR | COZZAR est un nom commercial de la DCI losartan (dénomination commune internationale : losartan). Nomenclature pharmaceutique algé |
| 2 | 47.828 | LOSARTAN POTASSIUM | COZZAR / COZAAR | Nomenclature | nom commercial COZZAR / COZAAR | COZZAR / COZAAR est un nom commercial de la DCI Losartan potassium (dénomination commune internationale : Losartan potassium). Nom |
| 3 | 38.510 | LOSARTAN |  | Nomenclature | DCI losartan | Nomenclature pharmaceutique algérienne — DCI losartan (code ATC C09CA01, classe Antihypertenseurs). Liste des formes pharmaceutiqu |
| 4 | 37.004 | LOSARTAN POTASSIUM |  | Nomenclature | DCI Losartan potassium | Nomenclature pharmaceutique algérienne — DCI Losartan potassium (code ATC , classe ). Liste des formes pharmaceutiques, dosages et |
| 5 | 33.475 | LOSARTAN | cozzar | Autre document PDF | 1 | COZZAR50mg:équivalentsenAlgerie/DwaDZ DwaDZ — DCI-DENOMINATIONCOMMUNEINTERNATIONALE Medicament actif LOSARTANPOTASSIQUE COZZAR 50  |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.890 | LOSARTAN | LAZARTAN | Nomenclature | nom commercial LAZARTAN | LAZARTAN est un nom commercial de la DCI losartan (dénomination commune internationale : losartan). Nomenclature pharmaceutique al |
| 2 | 0.889 | LOSARTAN | LOZARTAN GEO | Nomenclature | nom commercial LOZARTAN GEO | LOZARTAN GEO est un nom commercial de la DCI losartan (dénomination commune internationale : losartan). Nomenclature pharmaceutiqu |
| 3 | 0.877 | LOSARTAN | HYSARTAN | Nomenclature | nom commercial HYSARTAN | HYSARTAN est un nom commercial de la DCI losartan (dénomination commune internationale : losartan). Nomenclature pharmaceutique al |
| 4 | 0.876 | LOSARTAN |  | Autre document PDF | 1 | 1.1. Dénomination commerciale, dosage et forme pharmaceutique LAZARTAN ® 50 mg, Comprimé pelliculé sécables. 1.2. Dénomination com |
| 5 | 0.874 | LOSARTAN |  | Autre document PDF | 1 | BasedeDonneesPubliquedesMedicaments MINISTERE DUTRAVAIL,DELASANTE, DESSOLIDARITES BasedeDonneesPubliquedesMedicaments ETDESFAMILLE |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.031 | LOSARTAN |  | Nomenclature | DCI losartan | Nomenclature pharmaceutique algérienne — DCI losartan (code ATC C09CA01, classe Antihypertenseurs). Liste des formes pharmaceutiqu |
| 2 | 0.031 | LOSARTAN | LOZARTAN GEO | Nomenclature | nom commercial LOZARTAN GEO | LOZARTAN GEO est un nom commercial de la DCI losartan (dénomination commune internationale : losartan). Nomenclature pharmaceutiqu |
| 3 | 0.030 | LOSARTAN | LAZARTAN | Nomenclature | nom commercial LAZARTAN | LAZARTAN est un nom commercial de la DCI losartan (dénomination commune internationale : losartan). Nomenclature pharmaceutique al |
| 4 | 0.030 | LOSARTAN | COZZAR | Nomenclature | nom commercial COZZAR | COZZAR est un nom commercial de la DCI losartan (dénomination commune internationale : losartan). Nomenclature pharmaceutique algé |
| 5 | 0.029 | LOSARTAN | HYSARTAN | Nomenclature | nom commercial HYSARTAN | HYSARTAN est un nom commercial de la DCI losartan (dénomination commune internationale : losartan). Nomenclature pharmaceutique al |

### Q29 - Chaîne produit–DCI–produit
**Original question:** À partir d’ACNESTOP, suis le lien vers sa DCI, puis trouve dans le graphe une autre spécialité reliée à cette DCI et au même dosage. Cite les relations utilisées.
**French question after normalization:** À partir d’ACNESTOP, suis le lien vers sa DCI, puis trouve dans le graphe une autre spécialité reliée à cette DCI et au même dosage. Cite les relations utilisées. (DCI : ACNESTOP = DCI clindamycine)
**English translation:** clindamycin dose
**English dictionary terms:** None
**BM25 query:** À partir d’ACNESTOP, suis le lien vers sa DCI, puis trouve dans le graphe une autre spécialité reliée à cette DCI et au même dosage. Cite les relations utilisées. (DCI : ACNESTOP = DCI clindamycine)
**Semantic query:** clindamycin dose

**BM25** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 44.934 | CLINDAMYCINE | ACNESTOP | Nomenclature | nom commercial ACNESTOP | ACNESTOP est un nom commercial de la DCI clindamycine (dénomination commune internationale : clindamycine). Nomenclature pharmaceu |
| 2 | 39.313 | CLINDAMYCINE | acnestop | Autre document PDF | OCR — pagination non précisée | ; la substance du médicament est rapprochée automatiquement du thésaurus. Une erreur ? Ecrive <u>z-</u> <u>nous</u> 5/7 https : // |
| 3 | 38.460 | CLINDAMYCINE | acnestop | Autre document PDF | 2 | ACNESTOP1%(10mg/ml):équivalentsenAlgerie/DwaDZ IDENTIFICATION REPERES CLINDAMYCINE DCI (Substance PPA PHOSPHATE EXPRIME active) Pr |
| 4 | 37.527 | CLINDAMYCINE | acnestop | Autre document PDF | OCR — pagination non précisée | ACNESTOP 1% (10 mg/ml) : é quivalents en Algerie I DwaDZ s une interface claire sur PC. WPS PDF DwaDZ MedicamentactifV ACNESTOP 1% |
| 5 | 34.756 | CLINDAMYCINE | acnestop | Autre document PDF | 4 | ACNESTOP1%(10mg/ml):équivalents enAlgerie/DwaDZ anti-infectieuxpourle préparations anti-acneiques a préparations anti-acnéiques pr |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.907 | AMOXICILLINE |  | Autre document PDF | 55 | 2 doses) Amoxicillin- clavulanatea (90 mg/kg per day of amoxicillin, with 6.4 mg/kg per day of clavulanate in 2 divided doses) Cef |
| 2 | 0.893 | CLINDAMYCINE |  | RCP | 9 | BasedeDonneesPubliquedesMedicaments Corynebacterium jeikeium Enterocoques(autres que Enterococcusfaecium) Listeria Nocardiaasteroi |
| 3 | 0.892 | CLINDAMYCINE |  | Autre document PDF | 2 | BasedeDonneesPubliquedesMedicaments clindamycine base → 600 mg sous forme de : phosphate de clindamycine Presentations ↑ > 5 ampou |
| 4 | 0.888 | CLINDAMYCINE |  | Autre document PDF | 3 | BasedeDonneesPubliquedesMedicaments Valeur deI'ASMR Avis Motif deI'évaluation Resume de I'avis Absenced'ameliorationdu service med |
| 5 | 0.888 | CLARITHROMYCINE |  | Notice | 2 | P1543930 Half Fold: 290 mm d. One Clarithromycin 500 mg tablet taken twice a day together with amoxycillin, 1000 mg taken twice a  |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.029 | CLINDAMYCINE | acnestop | Autre document PDF | 2 | ACNESTOP1%(10mg/ml):équivalentsenAlgerie/DwaDZ IDENTIFICATION REPERES CLINDAMYCINE DCI (Substance PPA PHOSPHATE EXPRIME active) Pr |
| 2 | 0.029 | CLINDAMYCINE |  | Nomenclature | DCI clindamycine | Nomenclature pharmaceutique algérienne — DCI clindamycine (code ATC J01FF01, classe Antibiotiques). Liste des formes pharmaceutiqu |
| 3 | 0.027 | CLINDAMYCINE | acnestop | Autre document PDF | 4 | ACNESTOP1%(10mg/ml):équivalents enAlgerie/DwaDZ anti-infectieuxpourle préparations anti-acneiques a préparations anti-acnéiques pr |
| 4 | 0.027 | CLINDAMYCINE |  | Autre document PDF | 2 | BasedeDonneesPubliquedesMedicaments clindamycine base → 600 mg sous forme de : phosphate de clindamycine Presentations ↑ > 5 ampou |
| 5 | 0.025 | CLINDAMYCINE | derma-t | Autre document PDF | 2 | DERMA-T1%(10mg/ml):équivalentsenAlgerie/DwaDz IDENTIFICATION REPERES CLINDAMYCINE DCI (Substance PPA PHOSPHATE EXPRIME active) Pri |

### Q30 - Limite du graphe et abstention
**Original question:** Une question demande le niveau exact d’une interaction entre deux médicaments, mais le graphe ne contient que des liens de nomenclature et aucun passage source sur cette interaction. Que doit répondre le système, et quelles informations doit-il demander ou rechercher avant de conclure ?
**French question after normalization:** Une question demande le niveau exact d’une interaction entre deux médicaments, mais le graphe ne contient que des liens de nomenclature et aucun passage source sur cette interaction. Que doit répondre le système, et quelles informations doit-il demander ou rechercher avant de conclure ?
**English translation:** A question asks for the exact level of an interaction between two medicines, but the graph contains only nomenclature links and no source passage on this interaction. What should the system answer, and what information should it request or look for before reaching a conclusion?
**English dictionary terms:** None
**BM25 query:** Une question demande le niveau exact d’une interaction entre deux médicaments, mais le graphe ne contient que des liens de nomenclature et aucun passage source sur cette interaction. Que doit répondre le système, et quelles informations doit-il demander ou rechercher avant de conclure ?
**Semantic query:** A question asks for the exact level of an interaction between two medicines, but the graph contains only nomenclature links and no source passage on this interaction. What should the system answer, and what information should it request or look for before reaching a conclusion?

**BM25** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 21.452 | SPIRONOLACTONE |  | Notice | 5 | ALDACTONE 75 mg, comprimé sécable contient du lactose et du sodium. Si votre médecin vous a informé(e) d'une intolérance à certain |
| 2 | 19.018 | PIROXICAM |  | RCP | 3 | Page 3 sur 8 Page 3 sur 8 néphrotique et d'insuffisance rénale ont également été rapportés avec le piroxicam pour application loca |
| 3 | 18.219 | PERINDOPRIL | coversyl | Autre document PDF | 2 | COVERSYL10mg:équivalentsenAlgerie/DwaDZ DATES & ENREGISTREMENT Date 2009-08-27 d'enregistrement Date de fin de 2025-07-20 validite |
| 4 | 17.945 | PARACETAMOL | panadol | RCP | 2 | paracétamol à dose thérapeutique ou par une association de paracétamol et de flucloxacilline. En cas de suspicion d’AMTE secondair |
| 5 | 17.609 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | alC lassificationOMS C08C C08CA01 C08CA c08 amlodipine derives de la dihydropyridine inhibiteurs calciques sélectifs a<effets vasc |

**Semantic** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.845 | NÉFOPAM |  | Autre document PDF | 3 | from the Ethical approval committee of our institution (Hospices Civils de Lyon); as no patients were involved, no written consent |
| 2 | 0.838 | NÉFOPAM |  | Autre document PDF | 4 | Data were recorded and processed using Microsoft® Excel® 2016 (16.0.2566.1000). Descriptive statistics were used, data was present |
| 3 | 0.838 | AMOXICILLINE |  | Autre document PDF | 12 | environment, and/or health care delivery system? 6. What adverse effects have been observed for treatments for which outcomes are  |
| 4 | 0.837 | NÉFOPAM |  | Autre document PDF | 8 | formulation, the gap in regulation regarding oral use of intravenous form, and the established practice based on empirical experie |
| 5 | 0.835 | AMOXICILLINE |  | Autre document PDF | 34 | on successful implementation of a similar policy in the state of New York74 and the use of a similar paradigm in many countries in |

**Hybrid** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.016 | NÉFOPAM |  | Autre document PDF | 3 | from the Ethical approval committee of our institution (Hospices Civils de Lyon); as no patients were involved, no written consent |
| 2 | 0.016 | SPIRONOLACTONE |  | Notice | 5 | ALDACTONE 75 mg, comprimé sécable contient du lactose et du sodium. Si votre médecin vous a informé(e) d'une intolérance à certain |
| 3 | 0.016 | NÉFOPAM |  | Autre document PDF | 4 | Data were recorded and processed using Microsoft® Excel® 2016 (16.0.2566.1000). Descriptive statistics were used, data was present |
| 4 | 0.016 | PIROXICAM |  | RCP | 3 | Page 3 sur 8 Page 3 sur 8 néphrotique et d'insuffisance rénale ont également été rapportés avec le piroxicam pour application loca |
| 5 | 0.016 | AMOXICILLINE |  | Autre document PDF | 12 | environment, and/or health care delivery system? 6. What adverse effects have been observed for treatments for which outcomes are  |
