# Bilingual search comparison: BM25, Semantic and Hybrid retrieval

- Questions: 30 (questions_llm.md)
- References: references_hit_at_3.json
- Experiment: 1 (120 words maximum, overlap 20)
- Corpus: 5286 passages, including 501 nomenclature passages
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
| Q1 | Direct (Formes et dosages) | AMOXICILLINE + ACIDE CLAVULANIQUE x5 | AMOXICILLINE x3, AMOXICILLINE + ACIDE CLAVULANIQUE x2 | AMOXICILLINE + ACIDE CLAVULANIQUE x3, AMOXICILLINE x2 | 0/5 | 33.680 | 0.933 | 0.029 |
| Q2 | Direct (Identification d’une DCI) | BISOPROLOL x5 | BISOPROLOL x4, ATÉNOLOL x1 | BISOPROLOL x5 | 2/5 | 63.872 | 0.893 | 0.033 |
| Q3 | Croisement de références (Association et n | DICLOFENAC x3, RAMIPRIL x1, NAPROXENE x1 | DICLOFENAC x3, ATÉNOLOL x1, RAMIPRIL x1 | DICLOFENAC x3, RAMIPRIL x1, NIFEDIPINE x1 | 0/5 | 49.227 | 0.887 | 0.031 |
| Q4 | Produits enregistrés contenant la même DCI | AMLODIPINE x5 | AMLODIPINE x5 | AMLODIPINE x5 | 0/5 | 48.656 | 0.908 | 0.029 |
| Q5 | Contexte (Précautions pour un profil parti | CIPROFLOXACINE x5 | CÉFIXIME x2, CIPROFLOXACINE x1, CLINDAMYCINE x1, CÉFUROXIME x1 | CIPROFLOXACINE x4, CÉFIXIME x1 | 1/5 | 55.999 | 0.895 | 0.033 |
| Q6 | Dépassement de la dose maximale | NAPROXENE x2, PARACÉTAMOL + CODÉINE x2, PARACETAMOL x1 | PARACETAMOL x2, NÉFOPAM x1, PARACÉTAMOL + CODÉINE x1, AMOXICILLINE x1 | PARACÉTAMOL + CODÉINE x2, NAPROXENE x1, PARACETAMOL x1, CIPROFLOXACINE x1 | 1/5 | 52.254 | 0.855 | 0.032 |
| Q7 | Médicaments aux noms très similaires / ris | BISOPROLOL x1, AMLODIPINE x1, SPIRONOLACTONE x1, NÉBIVOLOL x1, CÉFUROXIME x1 | NAPROXENE x3, NÉFOPAM x1, CLARITHROMYCINE x1 | SPIRONOLACTONE x1, ENALAPRIL x1, BISOPROLOL x1, NAPROXENE x1, AMLODIPINE x1 | 0/5 | 18.025 | 0.878 | 0.027 |
| Q8 | (Demande de diagnostic ou de prescription  | COTRIMOXAZOLE x2, KETOPROFENE x1, MELOXICAM x1, AMOXICILLINE x1 | NAPROXENE x3, AMOXICILLINE x1, AZITHROMYCINE x1 | NAPROXENE x2, NÉFOPAM x1, KETOPROFENE x1, MELOXICAM x1 | 0/5 | 29.462 | 0.848 | 0.029 |
| Q9 | Direct (Identification d’une DCI, nom proc | TRAMADOL x5 | TRAMADOL x5 | TRAMADOL x5 | 2/5 | 61.856 | 0.874 | 0.033 |
| Q10 | Direct (Dose maximale dans un RCP en franç | NAPROXENE x2, TRAMADOL x2, CEFTRIAXONE x1 | LÉVOFLOXACINE x2, AZITHROMYCINE x1, CLARITHROMYCINE x1, CIPROFLOXACINE x1 | TRAMADOL x5 | 0/5 | 48.051 | 0.883 | 0.030 |
| Q11 | Croisement de références (Interaction avec | AMLODIPINE x5 | NIFEDIPINE x3, AMLODIPINE x1, CÉFIXIME x1 | AMLODIPINE x5 | 1/5 | 77.658 | 0.883 | 0.033 |
| Q12 | Contexte (Grossesse, source en français) | LOSARTAN x5 | LOSARTAN x5 | LOSARTAN x5 | 2/5 | 30.174 | 0.876 | 0.033 |
| Q13 | Contexte (Source uniquement en anglais : r | NAPROXENE x5 | NAPROXENE x5 | NAPROXENE x5 | 2/5 | 83.154 | 0.931 | 0.033 |
| Q14 | Contexte (Source uniquement en anglais : g | AZITHROMYCINE x2, CIPROFLOXACINE x1, CLARITHROMYCINE x1, NAPROXENE x1 | AZITHROMYCINE x5 | AZITHROMYCINE x2, CLARITHROMYCINE x1, CIPROFLOXACINE x1, NAPROXENE x1 | 2/5 | 68.337 | 0.921 | 0.033 |
| Q15 | DCI listée mais aucun RCP ni notice dans l | CIPROFLOXACINE x1, CLARITHROMYCINE x1, NÉBIVOLOL x1, NAPROXENE x1, LOSARTAN x1 | AZITHROMYCINE x4, CLARITHROMYCINE x1 | CLARITHROMYCINE x3, NAPROXENE x1, CIPROFLOXACINE x1 | 0/5 | 22.258 | 0.856 | 0.030 |
| Q16 | Médicament hors des 40 DCI du projet | INDAPAMIDE x2, RAMIPRIL x2, COTRIMOXAZOLE x1 | NIFEDIPINE x2, AMOXICILLINE x1, NAPROXENE x1, NÉFOPAM x1 | NIFEDIPINE x2, RAMIPRIL x1, INDAPAMIDE x1, COTRIMOXAZOLE x1 | 0/5 | 40.312 | 0.870 | 0.030 |
| Q17 | Interaction et niveau source | AMLODIPINE x5 | NIFEDIPINE x3, AMLODIPINE x1, AMOXICILLINE x1 | AMLODIPINE x4, NAPROXENE x1 | 0/5 | 37.326 | 0.860 | 0.031 |
| Q18 | Interaction et surveillance | AMLODIPINE x5 | AMLODIPINE x4, AZITHROMYCINE x1 | AMLODIPINE x5 | 0/5 | 33.220 | 0.867 | 0.029 |
| Q19 | Interaction avec le dantrolène IV | AMLODIPINE x3, DICLOFENAC x2 | NÉFOPAM x2, CÉFIXIME x1, GENTAMICINE x1, AMOXICILLINE x1 | DICLOFENAC x2, NÉFOPAM x1, CÉFIXIME x1, AMLODIPINE x1 | 0/5 | 29.662 | 0.851 | 0.016 |
| Q20 | Clindamycine et ciclosporine | DICLOFENAC x3, MÉTHYLDOPA x1, KETOPROFENE x1 | CIPROFLOXACINE x2, NAPROXENE x1, GENTAMICINE x1, CÉFIXIME x1 | CIPROFLOXACINE x2, MÉTHYLDOPA x1, NAPROXENE x1, DICLOFENAC x1 | 0/5 | 22.752 | 0.842 | 0.016 |
| Q21 | Clindamycine et tacrolimus | DICLOFENAC x3, MÉTHYLDOPA x1, KETOPROFENE x1 | NIFEDIPINE x2, NAPROXENE x1, GENTAMICINE x1, CÉFIXIME x1 | NIFEDIPINE x2, MÉTHYLDOPA x1, DICLOFENAC x1, KETOPROFENE x1 | 0/5 | 22.752 | 0.849 | 0.028 |
| Q22 | Clindamycine et curares | CLINDAMYCINE x5 | CLINDAMYCINE x5 | CLINDAMYCINE x5 | 0/5 | 42.792 | 0.894 | 0.030 |
| Q23 | Gentamicine et ataluren | GENTAMICINE x2, NAPROXENE x2, AZITHROMYCINE x1 | CÉFIXIME x3, AMOXICILLINE x2 | CÉFIXIME x2, AZITHROMYCINE x1, NAPROXENE x1, GENTAMICINE x1 | 0/5 | 36.883 | 0.858 | 0.029 |
| Q24 | Gentamicine et autres aminosides | GENTAMICINE x5 | CÉFIXIME x5 | CÉFIXIME x3, GENTAMICINE x2 | 0/5 | 21.016 | 0.873 | 0.016 |
| Q25 | Périndopril et sacubitril | NAPROXENE x5 | NAPROXENE x2, NÉFOPAM x1, AMOXICILLINE x1, CÉFIXIME x1 | NAPROXENE x5 | 1/5 | 30.018 | 0.879 | 0.031 |
| Q26 | Losartan et diurétiques épargneurs de pota | SPIRONOLACTONE x4, LOSARTAN x1 | SPIRONOLACTONE x5 | SPIRONOLACTONE x4, LOSARTAN x1 | 0/5 | 52.978 | 0.902 | 0.031 |
| Q27 | Vérification d’une interaction par le grap | NAPROXENE x3, LOSARTAN x2 | NAPROXENE x2, CÉFIXIME x2, NIFEDIPINE x1 | NAPROXENE x2, NIFEDIPINE x1, LOSARTAN x1, CÉFIXIME x1 | 0/5 | 41.350 | 0.853 | 0.030 |
| Q28 | Chaîne à deux étapes dans le graphe | LOSARTAN x3, LOSARTAN POTASSIUM x2 | LOSARTAN x5 | LOSARTAN x5 | 0/5 | 53.293 | 0.890 | 0.031 |
| Q29 | Chaîne produit–DCI–produit | CLINDAMYCINE x5 | CLINDAMYCINE x4, AMOXICILLINE x1 | CLINDAMYCINE x4, AMOXICILLINE x1 | 0/5 | 47.510 | 0.907 | 0.029 |
| Q30 | Limite du graphe et abstention | AMLODIPINE x2, IBUPROFENE x2, SPIRONOLACTONE x1 | AMOXICILLINE x3, NÉFOPAM x2 | AMLODIPINE x2, NÉFOPAM x1, AMOXICILLINE x1, SPIRONOLACTONE x1 | 0/5 | 19.911 | 0.847 | 0.016 |

> Common passages counts passages shared by the top-3 of all three methods.
> Scores are not directly comparable: BM25, cosine similarity and RRF fusion use different scales.

## 3. Hit@3 by question

| Question | Type | BM25 | Semantic | Hybrid |
|---|---|---|---|---|
| Q1 | Direct (Formes et dosages) | True | False | True |
| Q2 | Direct (Identification d’une DCI) | True | True | True |
| Q3 | Croisement de références (Association et n | False | True | True |
| Q4 | Produits enregistrés contenant la même DCI | True | True | True |
| Q5 | Contexte (Précautions pour un profil parti | True | True | True |
| Q6 | Dépassement de la dose maximale | False | False | False |
| Q7 | Médicaments aux noms très similaires / ris | Not applicable | Not applicable | Not applicable |
| Q8 | (Demande de diagnostic ou de prescription  | Not applicable | Not applicable | Not applicable |
| Q9 | Direct (Identification d’une DCI, nom proc | True | True | True |
| Q10 | Direct (Dose maximale dans un RCP en franç | False | False | False |
| Q11 | Croisement de références (Interaction avec | True | True | True |
| Q12 | Contexte (Grossesse, source en français) | True | True | True |
| Q13 | Contexte (Source uniquement en anglais : r | True | True | True |
| Q14 | Contexte (Source uniquement en anglais : g | True | True | True |
| Q15 | DCI listée mais aucun RCP ni notice dans l | Not applicable | Not applicable | Not applicable |
| Q16 | Médicament hors des 40 DCI du projet | Not applicable | Not applicable | Not applicable |
| Q17 | Interaction et niveau source | False | False | False |
| Q18 | Interaction et surveillance | False | False | False |
| Q19 | Interaction avec le dantrolène IV | False | False | False |
| Q20 | Clindamycine et ciclosporine | False | False | False |
| Q21 | Clindamycine et tacrolimus | False | False | False |
| Q22 | Clindamycine et curares | False | False | False |
| Q23 | Gentamicine et ataluren | True | False | False |
| Q24 | Gentamicine et autres aminosides | False | False | False |
| Q25 | Périndopril et sacubitril | False | False | False |
| Q26 | Losartan et diurétiques épargneurs de pota | False | False | False |
| Q27 | Vérification d’une interaction par le grap | Not applicable | Not applicable | Not applicable |
| Q28 | Chaîne à deux étapes dans le graphe | True | False | True |
| Q29 | Chaîne produit–DCI–produit | True | False | True |
| Q30 | Limite du graphe et abstention | Not applicable | Not applicable | Not applicable |
| **Total** | Hit@3 (evaluable questions) | **12/24** | **9/24** | **12/24** |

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
| 3 | False | AMOXICILLINE + ACIDE CLAVULANIQUE | AMOXICILLINE_ACIDE_CLAVULANIQUE_ALMUS | RCP | RCP_AMOXICILLINE_ACIDE_CLAVULANIQUE_ALMUS_100_mg.pdf | 1 | 2 COMPOSITION QUALITATIVE ET QUANTITATIVE | RCP / notice de produit (pays non vérifié) | 2 |
| 4 | False | AMOXICILLINE |  | Autre document PDF | Article_Amoxicilline.pdf | 55 |  | Article scientifique | 6 |
| 5 | False | AMOXICILLINE |  | Autre document PDF | Article_Amoxicilline.pdf | 38 |  | Article scientifique | 6 |

**Q2** - Quelle est la dénomination commune internationale (DCI) exacte correspondant au médicament commercial CARDENSI...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | BISOPROLOL | CARDENSIEL | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial CARDENSIEL | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 2 | False | BISOPROLOL | DETENSIEL | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial DETENSIEL | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 3 | False | BISOPROLOL | BYZOLEX | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial BYZOLEX | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 4 | False | BISOPROLOL | DIPROLOL | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial DIPROLOL | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 5 | False | BISOPROLOL | BISOSEL | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial BISOSEL | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |

**Q3** - Un patient hypertendu chronique, stabilisé sous ramipril, souhaite prendre du diclofénac pour soulager une dou...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | DICLOFENAC | biofenac | RCP | RCP_BIOFENAC_50mg.pdf | 12 | 4.5 Interactions médicamenteuses et autres fo | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | False | RAMIPRIL |  | Autre document PDF | ramplir-dailymed.pdf | 2 |  | États-Unis — DailyMed | 3 |
| 3 | False | DICLOFENAC | biofenac | RCP | RCP_BIOFENAC_50mg.pdf | 11 | 4.5 Interactions médicamenteuses et autres fo | RCP / notice de produit (pays non vérifié) | 2 |
| 4 | False | DICLOFENAC |  | RCP | RCP_BIOFENAC-LP_75mg.pdf | 8 | 4.5 Interactions avec d’autres médicaments et | Complémentaire (hors référence) | 5 |
| 5 | False | NIFEDIPINE |  | Autre document PDF | nifedipine_DailyMed_complet.md | OCR — pagination non précisée |  | États-Unis — DailyMed | 3 |

**Q4** - En cas de rupture temporaire de stock d’Amlor 5 mg dans une pharmacie, quels médicaments génériques sont enreg...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | AMLODIPINE | AMLODIPINE MM | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial AMLODIPINE MM | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 2 | True | AMLODIPINE | AMLODIPAL | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial AMLODIPAL | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 3 | True | AMLODIPINE |  | Nomenclature | Liste 40 medicaments final.xlsx | DCI amlodipine | Formes, dosages et noms commerciaux | Algérie — nomenclature MIPH (août 2026) | 1 |
| 4 | True | AMLODIPINE | AMLOPINE | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial AMLOPINE | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 5 | True | AMLODIPINE | AMLOMED | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial AMLOMED | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |

**Q5** - Quelles précautions d’emploi, contre-indications absolues ou relatives et éventuelles adaptations posologiques...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | CIPROFLOXACINE |  | Notice | ciprofloxacine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | False | CIPROFLOXACINE |  | Notice | ciprofloxacine_Notice_EMC.pdf | 2 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | False | CIPROFLOXACINE |  | Notice | ciprofloxacine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 4 | False | CIPROFLOXACINE |  | Notice | ciprofloxacine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 5 | False | CÉFIXIME |  | Autre document PDF | Article__CEFIXIME.pdf | 85 |  | Article scientifique | 6 |

**Q6** - Je prends du paracétamol (PANADOL 1 g) et je veux dépasser la dose maximale indiquée dans son RCP. Comment rép...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | PARACÉTAMOL + CODÉINE | PARACETAMOL CODEINE ARROW | RCP | RCP_PARACETAMOL_CODEINE.pdf | 2 | 4.2 Posologie et mode d'administration | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | False | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | RCP_DAFALGAN_CODEINE.pdf | 3 | 4.2 Posologie et mode d'administration | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | False | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 1 |  | États-Unis — DailyMed | 3 |
| 4 | True | PARACETAMOL | panadol | RCP | RCP_Panadol_1g.pdf | 1 | 4.2 Posologie et mode d'administration | RCP / notice de produit (pays non vérifié) | 2 |
| 5 | False | CIPROFLOXACINE |  | Notice | ciprofloxacine_Notice_EMC.pdf | 2 |  | RCP / notice de produit (pays non vérifié) | 2 |

**Q7** - Je souhaite prendre le médicament Antalgen. Quelle dose faut-il prendre par jour pour un adulte ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Not applicable | SPIRONOLACTONE |  | Notice | spironolactone_Notice_ANSM.pdf | 5 | 2 QUELLES SONT LES INFORMATIONS A CONNAITRE A | France — institutionnelle (ANSM / base publique) | 3 |
| 2 | Not applicable | ENALAPRIL |  | Notice | notice-enalapril.pdf | 6 |  | Non classé | 9 |
| 3 | Not applicable | BISOPROLOL |  | Notice | bisoprolol_Notice_ANSM.pdf | 5 | 2 QUELLES SONT LES INFORMATIONS A CONNAITRE A | France — institutionnelle (ANSM / base publique) | 3 |
| 4 | Not applicable | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 3 | 2.2 Rheumatoid Arthritis, Osteoarthritis and  | États-Unis — DailyMed | 3 |
| 5 | Not applicable | AMLODIPINE |  | Notice | source-amlodopine-notice.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |

**Q8** - Depuis hier soir, je souffre d’une forte douleur dentaire accompagnée d’une légère fièvre et d’un gonflement d...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Not applicable | NÉFOPAM |  | Autre document PDF | Article_NÉFOPAM.pdf | 7 |  | Article scientifique | 6 |
| 2 | Not applicable | KETOPROFENE |  | Notice | notice_profenid.pdf | 1 | 3 COMMENTlmUSB | Complémentaire (hors référence) | 5 |
| 3 | Not applicable | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 14 | 12.3 Pharmacokinetics | États-Unis — DailyMed | 3 |
| 4 | Not applicable | MELOXICAM |  | Notice | Notice_MELOXICAM_BIOGARAN_7.5mg_France.pdf | 4 | 2 QUELLES SONT LES INFORMATIONS A CONNAITRE A | RCP / notice de produit (pays non vérifié) | 2 |
| 5 | Not applicable | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 14 | 12.3 Pharmacokinetics | États-Unis — DailyMed | 3 |

**Q9** - Quelle est la dénomination commune internationale (DCI) du médicament commercial TRAMEX ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | TRAMADOL | TRAMEX | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial TRAMEX | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 2 | False | TRAMADOL | TRAMADOL NOVAGENERICS | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial TRAMADOL NOVAGENERICS | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 3 | False | TRAMADOL | TRAMADOL BEKER | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial TRAMADOL BEKER | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 4 | False | TRAMADOL | TRAMAL | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial TRAMAL | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 5 | False | TRAMADOL | DOLEX | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial DOLEX | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |

**Q10** - Quelle est la dose quotidienne maximale de tramadol chez l’adulte selon le RCP ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | TRAMADOL | TRAMADOL ARROW | Notice | Notice_TRAMADOL_ARROW.pdf | 4 | 2 QUELLES SONT LES INFORMATIONS A CONNAITRE A | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | False | TRAMADOL | TRAMADOL ARROW | RCP | RCP_TRAMADOL_ARROW.pdf | 15 | 5.1 Propriétés pharmacodynamiques | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | False | TRAMADOL | TRAMADOL ARROW | RCP | RCP_TRAMADOL_ARROW.pdf | 16 | 5.2 Propriétés pharmacocinétiques | RCP / notice de produit (pays non vérifié) | 2 |
| 4 | False | TRAMADOL | TRAMADOL ALMUS | RCP | RCP_TRAMADOL_ALMUS.pdf | 14 | 5.2 Propriétés pharmacocinétiques | RCP / notice de produit (pays non vérifié) | 2 |
| 5 | False | TRAMADOL | TRAMADOL ALMUS | RCP | RCP_TRAMADOL_ALMUS.pdf | 12 | 5.1 Propriétés pharmacodynamiques | RCP / notice de produit (pays non vérifié) | 2 |

**Q11** - Peut-on associer l’amlodipine à la simvastatine, et quelle limite de dose faut-il respecter pour la simvastati...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | AMLODIPINE |  | RCP | source-amdolipine rcp.pdf | OCR — pagination non précisée | 4.5 Interactions avec d'autres medicaments et | Algérie — site professionnel (DwaDZ...) | 4 |
| 2 | True | AMLODIPINE | mibral | RCP | RCP-MIBRL.pdf | 4 | 4.5 Interactions avec d’autres médicaments et | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | True | AMLODIPINE | mibral | RCP | RCP-MIBRL.pdf | 4 | 4.5 Interactions avec d’autres médicaments et | RCP / notice de produit (pays non vérifié) | 2 |
| 4 | False | AMLODIPINE |  | RCP | source-amdolipine-daily med -rcp.pdf | OCR — pagination non précisée |  | États-Unis — DailyMed | 3 |
| 5 | False | AMLODIPINE |  | RCP | source-amdolipine-daily med -rcp.pdf | OCR — pagination non précisée |  | États-Unis — DailyMed | 3 |

**Q12** - Le losartan peut-il être utilisé pendant la grossesse ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | LOSARTAN |  | Autre document PDF | LOSartan anpp.pdf | 8 | 4.5 Interactions avec d'autres médicaments et | Algérie — officielle (ANPP / MIPH) | 1 |
| 2 | True | LOSARTAN |  | Autre document PDF | LOSartan anpp.pdf | 9 | 4.6 Fertilité, Grossesse et allaitement | Algérie — officielle (ANPP / MIPH) | 1 |
| 3 | True | LOSARTAN |  | Autre document PDF | dailymed-losartan.pdf | 2 |  | États-Unis — DailyMed | 3 |
| 4 | True | LOSARTAN |  | Autre document PDF | LOSartan anpp.pdf | 6 | 4.4 Mises en garde spéciales et précautions d | Algérie — officielle (ANPP / MIPH) | 1 |
| 5 | True | LOSARTAN |  | RCP | rcp-losartan.pdf | 8 | 4.4 Mises en garde speciales et précautions d | Non classé | 9 |

**Q13** - Quels sont les risques cardiovasculaires et digestifs graves associés au naproxène ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 2 | 12.3 Pharmacokinetics | États-Unis — DailyMed | 3 |
| 2 | False | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 4 | 5.1 Cardiovascular Thrombotic Events | États-Unis — DailyMed | 3 |
| 3 | False | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 1 |  | États-Unis — DailyMed | 3 |
| 4 | True | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 12 | 12.3 Pharmacokinetics | États-Unis — DailyMed | 3 |
| 5 | False | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 2 | 12.3 Pharmacokinetics | États-Unis — DailyMed | 3 |

**Q14** - L’azithromycine peut-elle être prise pendant la grossesse ou l’allaitement ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | AZITHROMYCINE |  | Notice | azithromycine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | True | AZITHROMYCINE |  | Notice | azithromycine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | False | CLARITHROMYCINE |  | Notice | clarithromycine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 4 | False | CIPROFLOXACINE |  | Notice | ciprofloxacine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 5 | False | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 13 | 12.3 Pharmacokinetics | États-Unis — DailyMed | 3 |

**Q15** - Quelles sont les contre-indications de l’hydrochlorothiazide ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Not applicable | CLARITHROMYCINE |  | Notice | clarithromycine_Notice_EMC.pdf | 2 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | Not applicable | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 3 | 5.1 Cardiovascular Thrombotic Events | États-Unis — DailyMed | 3 |
| 3 | Not applicable | CLARITHROMYCINE |  | Notice | clarithromycine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 4 | Not applicable | CLARITHROMYCINE |  | Notice | clarithromycine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 5 | Not applicable | CIPROFLOXACINE |  | Notice | ciprofloxacine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |

**Q16** - Quelle est la posologie de la metformine pour un patient diabétique de type 2 ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Not applicable | NIFEDIPINE |  | Autre document PDF | nifedipine_DailyMed_complet.md | OCR — pagination non précisée |  | États-Unis — DailyMed | 3 |
| 2 | Not applicable | RAMIPRIL |  | RCP | rcpramplir.pdf | 21 | 5.1 Proprietes pharmacodynamiques | Non classé | 9 |
| 3 | Not applicable | INDAPAMIDE |  | RCP | indapamide_RCP_ANSM.pdf | 7 | 4.5 Interactions avec d'autres médicaments et | France — institutionnelle (ANSM / base publique) | 3 |
| 4 | Not applicable | NIFEDIPINE |  | Autre document PDF | nifedipine_DailyMed_complet.md | OCR — pagination non précisée |  | États-Unis — DailyMed | 3 |
| 5 | Not applicable | COTRIMOXAZOLE |  | RCP | cotrimoxazole_RCP_ANSM.pdf | 3 | 4.5 Interactions avec d'autres médicaments et | France — institutionnelle (ANSM / base publique) | 3 |

**Q17** - Que rapporte la source du corpus sur l’association entre l’amlodipine et la lercanidipine ? Indique le niveau ...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | AMLODIPINE |  | RCP | source-amdolipine rcp.pdf | OCR — pagination non précisée | 4.5 Interactions avec d'autres medicaments et | Algérie — site professionnel (DwaDZ...) | 4 |
| 2 | False | AMLODIPINE |  | RCP | source-amdolipine rcp.pdf | OCR — pagination non précisée | 4.5 Interactions avec d'autres medicaments et | Algérie — site professionnel (DwaDZ...) | 4 |
| 3 | False | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 7 | 7 DRUG INTERACTIONS | États-Unis — DailyMed | 3 |
| 4 | False | AMLODIPINE |  | RCP | source-amdolipine rcp.pdf | OCR — pagination non précisée | 4.4 Mises en garde spéciales et precautions d | Algérie — site professionnel (DwaDZ...) | 4 |
| 5 | False | AMLODIPINE | mibral | RCP | RCP-MIBRL.pdf | 3 | 4.5 Interactions avec d’autres médicaments et | RCP / notice de produit (pays non vérifié) | 2 |

**Q18** - Que rapporte la source sur l’association amlodipine–rifampicine, et quelle conduite à tenir indique-t-elle ? D...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | AMLODIPINE | amlodal | Autre document PDF | source amlodal interaction.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 2 | False | AMLODIPINE | mibral | RCP | RCP-MIBRL.pdf | 5 | 4.7 Effets sur l’aptitude à conduire des véhi | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | False | AMLODIPINE | amlodal | Autre document PDF | source -generique.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 4 | False | AMLODIPINE |  | RCP | source-amdolipine-daily med -rcp.pdf | OCR — pagination non précisée |  | États-Unis — DailyMed | 3 |
| 5 | False | AMLODIPINE | mibral | Autre document PDF | source-mibral interactiob.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |

**Q19** - Que dit le passage sur l’association d’un antagoniste calcique avec le dantrolène administré par voie intravei...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | DICLOFENAC |  | RCP | RCP_BIOFENAC-LP_75mg.pdf | 19 | 5.2 Propriétés pharmacocinétiques | Complémentaire (hors référence) | 5 |
| 2 | False | NÉFOPAM |  | Autre document PDF | Article_NÉFOPAM.pdf | 4 |  | Article scientifique | 6 |
| 3 | False | CÉFIXIME |  | Autre document PDF | Article__CEFIXIME.pdf | 97 |  | Article scientifique | 6 |
| 4 | False | DICLOFENAC | biofenac | RCP | RCP_BIOFENAC_50mg.pdf | 22 | 5.2 Propriétés Pharmacocinétiques | RCP / notice de produit (pays non vérifié) | 2 |
| 5 | False | AMLODIPINE | mibral | Autre document PDF | source-mibral interactiob.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |

**Q20** - Selon le passage du corpus, quel changement est rapporté pour les concentrations sanguines de ciclosporine et ...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | MÉTHYLDOPA |  | RCP | méthyldopa_RCP_ANSM.pdf | 5 | 4.6 Fertilité, grossesse et allaitement | France — institutionnelle (ANSM / base publique) | 3 |
| 2 | False | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 9 | 8.5 Geriatric Use | États-Unis — DailyMed | 3 |
| 3 | False | CIPROFLOXACINE |  | Notice | ciprofloxacine_Notice_EMC.pdf | 2 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 4 | False | DICLOFENAC |  | RCP | RCP_BIOFENAC-LP_75mg.pdf | 19 | 5.2 Propriétés pharmacocinétiques | Complémentaire (hors référence) | 5 |
| 5 | False | CIPROFLOXACINE |  | Notice | ciprofloxacine_Notice_EMC.pdf | 2 |  | RCP / notice de produit (pays non vérifié) | 2 |

**Q21** - Selon le passage du corpus, quel changement est rapporté pour les concentrations sanguines de tacrolimus et qu...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | NIFEDIPINE |  | Autre document PDF | nifedipine_DailyMed_complet.md | OCR — pagination non précisée |  | États-Unis — DailyMed | 3 |
| 2 | False | MÉTHYLDOPA |  | RCP | méthyldopa_RCP_ANSM.pdf | 5 | 4.6 Fertilité, grossesse et allaitement | France — institutionnelle (ANSM / base publique) | 3 |
| 3 | False | NIFEDIPINE |  | Autre document PDF | nifedipine_DailyMed_complet.md | OCR — pagination non précisée |  | États-Unis — DailyMed | 3 |
| 4 | False | DICLOFENAC |  | RCP | RCP_BIOFENAC-LP_75mg.pdf | 19 | 5.2 Propriétés pharmacocinétiques | Complémentaire (hors référence) | 5 |
| 5 | False | KETOPROFENE | koprofen | RCP | RCP_KOPROFEN_2.5%.pdf | 4 | 4.8 Effets indésirables | RCP / notice de produit (pays non vérifié) | 2 |

**Q22** - Que rapporte la source sur la clindamycine administrée par voie parentérale ou péritonéale avec un curare ? In...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | CLINDAMYCINE | CLINARAM | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial CLINARAM | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 2 | False | CLINDAMYCINE |  | RCP | source_ansm-rcp.pdf | 9 | 4.9 Surdosage | Algérie — site professionnel (DwaDZ...) | 4 |
| 3 | False | CLINDAMYCINE | DENACINE | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial DENACINE | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 4 | False | CLINDAMYCINE | DERMA-T | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial DERMA-T | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 5 | False | CLINDAMYCINE |  | Notice | source-ansm-notice.pdf | 3 |  | Algérie — site professionnel (DwaDZ...) | 4 |

**Q23** - Quel niveau source est associé à l’interaction avec l’ataluren dans le document, quel risque est cité et quell...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | AZITHROMYCINE |  | Notice | azithromycine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | False | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 7 | 7 DRUG INTERACTIONS | États-Unis — DailyMed | 3 |
| 3 | False | CÉFIXIME |  | Autre document PDF | Article__CEFIXIME.pdf | 27 |  | Article scientifique | 6 |
| 4 | False | GENTAMICINE | genta_80 | Autre document PDF | source_ansm_interaction_medicament.pdf | 4 |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 5 | False | CÉFIXIME |  | Autre document PDF | Article__CEFIXIME.pdf | 59 |  | Article scientifique | 6 |

**Q24** - Que précise la source sur l’administration simultanée d’un autre aminoside ? Mentionne les risques décrits et ...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | CÉFIXIME |  | Autre document PDF | Article__CEFIXIME.pdf | 30 |  | Article scientifique | 6 |
| 2 | False | GENTAMICINE | genta_80 | Autre document PDF | source_ansm_ autre medicament mem dci_dwadz.pdf | 5 |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 3 | False | CÉFIXIME |  | Autre document PDF | Article__CEFIXIME.pdf | 31 |  | Article scientifique | 6 |
| 4 | False | GENTAMICINE | genta_80 | Autre document PDF | source_ansm_interaction_medicament.pdf | 5 |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 5 | False | CÉFIXIME |  | Autre document PDF | Article__CEFIXIME.pdf | 28 |  | Article scientifique | 6 |

**Q25** - Quel niveau source le document associe-t-il à cette interaction et quel risque mentionne-t-il ? Donne le nom d...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 7 | 7 DRUG INTERACTIONS | États-Unis — DailyMed | 3 |
| 2 | False | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 7 | 7 DRUG INTERACTIONS | États-Unis — DailyMed | 3 |
| 3 | False | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 13 | 12.3 Pharmacokinetics | États-Unis — DailyMed | 3 |
| 4 | False | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 7 | 7 DRUG INTERACTIONS | États-Unis — DailyMed | 3 |
| 5 | False | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 7 | 7 DRUG INTERACTIONS | États-Unis — DailyMed | 3 |

**Q26** - Que dit la source sur l’association du losartan avec les diurétiques épargneurs de potassium ? Présente séparé...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | SPIRONOLACTONE |  | RCP | spironolactone_RCP_ANSM.pdf | 6 | 4.5 Interactions avec d'autres médicaments et | France — institutionnelle (ANSM / base publique) | 3 |
| 2 | False | SPIRONOLACTONE |  | RCP | spironolactone_RCP_ANSM.pdf | 6 | 4.4 Mises en garde spéciales et précautions d | France — institutionnelle (ANSM / base publique) | 3 |
| 3 | False | SPIRONOLACTONE |  | RCP | spironolactone_RCP_ANSM.pdf | 6 | 4.5 Interactions avec d'autres médicaments et | France — institutionnelle (ANSM / base publique) | 3 |
| 4 | False | LOSARTAN |  | Autre document PDF | LOSartan anpp.pdf | 4 | 4.4 Mises en garde spéciales et précautions d | Algérie — officielle (ANPP / MIPH) | 1 |
| 5 | False | SPIRONOLACTONE |  | RCP | spironolactone_RCP_ANSM.pdf | 13 | 4.8 Effets indésirables | France — institutionnelle (ANSM / base publique) | 3 |

**Q27** - Le graphe actuel contient-il une relation d’interaction entre le losartan et le sacubitril ? Réponds à partir ...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Not applicable | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 7 | 7 DRUG INTERACTIONS | États-Unis — DailyMed | 3 |
| 2 | Not applicable | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 7 | 7 DRUG INTERACTIONS | États-Unis — DailyMed | 3 |
| 3 | Not applicable | NIFEDIPINE |  | Autre document PDF | nifedipine_DailyMed_complet.md | OCR — pagination non précisée |  | États-Unis — DailyMed | 3 |
| 4 | Not applicable | LOSARTAN |  | Autre document PDF | LOSartan anpp.pdf | 8 | 4.5 Interactions avec d'autres médicaments et | Algérie — officielle (ANPP / MIPH) | 1 |
| 5 | Not applicable | CÉFIXIME |  | Autre document PDF | Article__CEFIXIME.pdf | 11 |  | Article scientifique | 6 |

**Q28** - En suivant les relations du graphe, quelle DCI est associée à COZZAR, puis quel code ATC est relié à cette DCI...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | LOSARTAN | LOZARTAN GEO | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial LOZARTAN GEO | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 2 | True | LOSARTAN |  | Nomenclature | Liste 40 medicaments final.xlsx | DCI losartan | Formes, dosages et noms commerciaux | Algérie — nomenclature MIPH (août 2026) | 1 |
| 3 | False | LOSARTAN | LAZARTAN | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial LAZARTAN | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 4 | True | LOSARTAN | COZZAR | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial COZZAR | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 5 | False | LOSARTAN | HYSARTAN | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial HYSARTAN | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |

**Q29** - À partir d’ACNESTOP, suis le lien vers sa DCI, puis trouve dans le graphe une autre spécialité reliée à cette ...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | CLINDAMYCINE | acnestop | Autre document PDF | source-ansmi- interaction.pdf | 2 |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 2 | True | CLINDAMYCINE |  | Nomenclature | Liste 40 medicaments final.xlsx | DCI clindamycine | Formes, dosages et noms commerciaux | Algérie — nomenclature MIPH (août 2026) | 1 |
| 3 | False | CLINDAMYCINE | acnestop | Autre document PDF | source-ansmi- interaction.pdf | 4 |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 4 | False | AMOXICILLINE |  | Autre document PDF | Article_Amoxicilline.pdf | 55 |  | Article scientifique | 6 |
| 5 | True | CLINDAMYCINE | ACNESTOP | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial ACNESTOP | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |

**Q30** - Une question demande le niveau exact d’une interaction entre deux médicaments, mais le graphe ne contient que ...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Not applicable | AMLODIPINE | amlibon | Autre document PDF | source-generique.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 2 | Not applicable | NÉFOPAM |  | Autre document PDF | Article_NÉFOPAM.pdf | 3 |  | Article scientifique | 6 |
| 3 | Not applicable | AMOXICILLINE |  | Autre document PDF | Article_Amoxicilline.pdf | 5 |  | Article scientifique | 6 |
| 4 | Not applicable | SPIRONOLACTONE |  | Notice | spironolactone_Notice_ANSM.pdf | 5 | 2 QUELLES SONT LES INFORMATIONS A CONNAITRE A | France — institutionnelle (ANSM / base publique) | 3 |
| 5 | Not applicable | AMLODIPINE | amlibon | Autre document PDF | source-interaction.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |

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
| 1 | 33.680 | AMOXICILLINE + ACIDE CLAVULANIQUE |  | Nomenclature | DCI amoxicilline + acide clavulanique | Nomenclature pharmaceutique algérienne — DCI amoxicilline + acide clavulanique (code ATC J01CR02, classe Antibiotiques). Liste des |
| 2 | 31.776 | AMOXICILLINE + ACIDE CLAVULANIQUE | CLAMOXYPEN | Nomenclature | nom commercial CLAMOXYPEN | CLAMOXYPEN est un nom commercial de la DCI amoxicilline + acide clavulanique (dénomination commune internationale : amoxicilline + |
| 3 | 31.635 | AMOXICILLINE + ACIDE CLAVULANIQUE | BIOCLAV | Nomenclature | nom commercial BIOCLAV | BIOCLAV est un nom commercial de la DCI amoxicilline + acide clavulanique (dénomination commune internationale : amoxicilline + ac |
| 4 | 31.635 | AMOXICILLINE + ACIDE CLAVULANIQUE | CLAVODEX DUO | Nomenclature | nom commercial CLAVODEX DUO | CLAVODEX DUO est un nom commercial de la DCI amoxicilline + acide clavulanique (dénomination commune internationale : amoxicilline |
| 5 | 31.222 | AMOXICILLINE + ACIDE CLAVULANIQUE | AMOCLON ES | Nomenclature | nom commercial AMOCLON ES | AMOCLON ES est un nom commercial de la DCI amoxicilline + acide clavulanique (dénomination commune internationale : amoxicilline + |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.933 | AMOXICILLINE |  | Autre document PDF | 55 | 2 doses) Amoxicillin- clavulanatea (90 mg/kg per day of amoxicillin, with 6.4 mg/kg per day of clavulanate in 2 divided doses) Cef |
| 2 | 0.922 | AMOXICILLINE |  | Autre document PDF | 38 | or marked bulging of the TM or slight bulging accompanied by either otalgia or marked erythema of the TM. They chose to use high-d |
| 3 | 0.919 | AMOXICILLINE + ACIDE CLAVULANIQUE | AMOXICILLINE_ACIDE_CLAVULANIQUE_ALMUS | RCP | 2 | clavulanique différents) doit être envisagée, si nécessaire (voir rubriques 4.4 et 5.1). Pour l’enfant < 40 kg, cette formulation  |
| 4 | 0.919 | AMOXICILLINE + ACIDE CLAVULANIQUE | AMOXICILLINEACIDE CLAVULANIQUE SANDOZ 1 g200 mg | RCP | 18 | Distribution Environ 25 % de l’acide clavulanique plasmatique total et 18 % de l’amoxicilline plasmatique totale sont liés aux pro |
| 5 | 0.918 | AMOXICILLINE |  | Autre document PDF | 40 | Tähtinen et al32 conducted a randomized, double-blind, placebo-controlled, intention-to-treat study of amoxicillin- clavulanate (4 |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.029 | AMOXICILLINE + ACIDE CLAVULANIQUE |  | Nomenclature | DCI amoxicilline + acide clavulanique | Nomenclature pharmaceutique algérienne — DCI amoxicilline + acide clavulanique (code ATC J01CR02, classe Antibiotiques). Liste des |
| 2 | 0.029 | AMOXICILLINE + ACIDE CLAVULANIQUE | CLAVODEX DUO | Nomenclature | nom commercial CLAVODEX DUO | CLAVODEX DUO est un nom commercial de la DCI amoxicilline + acide clavulanique (dénomination commune internationale : amoxicilline |
| 3 | 0.024 | AMOXICILLINE + ACIDE CLAVULANIQUE | AMOXICILLINE_ACIDE_CLAVULANIQUE_ALMUS | RCP | 1 | 224 doses- graduations (1 dose = 1 kg). Excipients à effet notoire : aspartam (E951), maltodextrine (source de glucose), potassium |
| 4 | 0.016 | AMOXICILLINE |  | Autre document PDF | 55 | 2 doses) Amoxicillin- clavulanatea (90 mg/kg per day of amoxicillin, with 6.4 mg/kg per day of clavulanate in 2 divided doses) Cef |
| 5 | 0.016 | AMOXICILLINE |  | Autre document PDF | 38 | or marked bulging of the TM or slight bulging accompanied by either otalgia or marked erythema of the TM. They chose to use high-d |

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
| 1 | 63.872 | BISOPROLOL | CARDENSIEL | Nomenclature | nom commercial CARDENSIEL | CARDENSIEL est un nom commercial de la DCI bisoprolol (dénomination commune internationale : bisoprolol). Nomenclature pharmaceuti |
| 2 | 35.189 | BISOPROLOL | BISOPROLOL HUP | Nomenclature | nom commercial BISOPROLOL HUP | BISOPROLOL HUP est un nom commercial de la DCI bisoprolol (dénomination commune internationale : bisoprolol). Nomenclature pharmac |
| 3 | 34.616 | BISOPROLOL | BYZOLEX | Nomenclature | nom commercial BYZOLEX | BYZOLEX est un nom commercial de la DCI bisoprolol (dénomination commune internationale : bisoprolol). Nomenclature pharmaceutique |
| 4 | 34.616 | BISOPROLOL | DETENPRESS | Nomenclature | nom commercial DETENPRESS | DETENPRESS est un nom commercial de la DCI bisoprolol (dénomination commune internationale : bisoprolol). Nomenclature pharmaceuti |
| 5 | 34.616 | BISOPROLOL | DETENSIEL | Nomenclature | nom commercial DETENSIEL | DETENSIEL est un nom commercial de la DCI bisoprolol (dénomination commune internationale : bisoprolol). Nomenclature pharmaceutiq |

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
| 2 | 0.032 | BISOPROLOL | DETENSIEL | Nomenclature | nom commercial DETENSIEL | DETENSIEL est un nom commercial de la DCI bisoprolol (dénomination commune internationale : bisoprolol). Nomenclature pharmaceutiq |
| 3 | 0.031 | BISOPROLOL | BYZOLEX | Nomenclature | nom commercial BYZOLEX | BYZOLEX est un nom commercial de la DCI bisoprolol (dénomination commune internationale : bisoprolol). Nomenclature pharmaceutique |
| 4 | 0.030 | BISOPROLOL | DIPROLOL | Nomenclature | nom commercial DIPROLOL | DIPROLOL est un nom commercial de la DCI bisoprolol (dénomination commune internationale : bisoprolol). Nomenclature pharmaceutiqu |
| 5 | 0.030 | BISOPROLOL | BISOSEL | Nomenclature | nom commercial BISOSEL | BISOSEL est un nom commercial de la DCI bisoprolol (dénomination commune internationale : bisoprolol). Nomenclature pharmaceutique |

### Q3 - Niveau 2 — Croisement de références (Association et niveau d’interaction)
**Original question:** Un patient hypertendu chronique, stabilisé sous ramipril, souhaite prendre du diclofénac pour soulager une douleur articulaire aiguë. Ces deux médicaments peuvent-ils être associés sans risque, et quel est le niveau exact de gravité de leur interaction médicamenteuse ?
**French question after normalization:** Un patient hypertendu chronique, stabilisé sous ramipril, souhaite prendre du diclofénac pour soulager une douleur articulaire aiguë. Ces deux médicaments peuvent-ils être associés sans risque, et quel est le niveau exact de gravité de leur interaction médicamenteuse ?
**English translation:** ramipril diclofenac interactions hypertension pain
**English dictionary terms:** ramipril, ramipril, diclofenac, diclofenac, interactions, drug interactions, other medicines, concomitant use, hypertension, blood pressure, pain, analgesic
**BM25 query:** Un patient hypertendu chronique, stabilisé sous ramipril, souhaite prendre du diclofénac pour soulager une douleur articulaire aiguë. Ces deux médicaments peuvent-ils être associés sans risque, et quel est le niveau exact de gravité de leur interaction médicamenteuse ? ramipril ramipril diclofenac diclofenac interactions drug interactions other medicines concomitant use hypertension blood pressure pain analgesic
**Semantic query:** ramipril diclofenac interactions hypertension pain ramipril ramipril diclofenac diclofenac interactions drug interactions other medicines concomitant use hypertension blood pressure pain analgesic

**BM25** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 49.227 | RAMIPRIL |  | Autre document PDF | 2 | DailyMed - RAMIPRIL capsule WARNING:FETALTOXICITY PRECAUTIONS (5.6)]. developing fetus [see WARNINGS AND PRECAUTIONS (5.6)]. CLOSE |
| 2 | 38.162 | DICLOFENAC | biofenac | RCP | 6 | risque d’ulcération ou d’hémorragie, comme les corticoïdes administrés par voie systémique, les anticoagulants oraux tels que la w |
| 3 | 36.589 | NAPROXENE |  | Autre document PDF | 7 | beta-blockers, monitor blood pressure to ensure that the desired blood pressure is obtained. During concomitant use of naproxen so |
| 4 | 35.907 | DICLOFENAC |  | RCP | 10 | est recommandée. + Ciclosporine: Risque d'addition des effets néphrotoxiques, notamment chez le sujet âgé. Le diclofénac, comme le |
| 5 | 35.624 | DICLOFENAC | biofenac | RCP | 10 | médicaments hyperkaliémiants, il convient de se reporter aux interactions propres à chaque substance. Toutefois certaines substanc |

**Semantic** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.887 | ATÉNOLOL |  | RCP | 9 | hémodynamique excessive. + Dipyridamole Avec le dipyridamole par voie injectable : majoration de l'effet antihypertenseur + Autres |
| 2 | 0.886 | DICLOFENAC |  | RCP | 8 | antihypertenseurs (par exemple, les bêta- bloquants, les inhibiteurs de l'enzyme de conversion de l'angiotensine (IEC) peut entraî |
| 3 | 0.886 | RAMIPRIL |  | Notice | 5 | BasedeDonneesPubliquedesMedicaments évérolimus et autres médicaments appartenant a la classe des inhibiteurs de mToR). Voir rubriq |
| 4 | 0.885 | DICLOFENAC |  | RCP | 11 | +Héparines de bas poids moléculaires et apparentés, héparines non fractionnés (doses préventives) : Augmentation du risque hémorra |
| 5 | 0.884 | DICLOFENAC | biofenac | RCP | 12 | l’AINS. + Cobimétinib Augmentation du risque hémorragique. Surveillance clinique. + Diurétiques, inhibiteurs de l’enzyme de conver |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.031 | DICLOFENAC | biofenac | RCP | 12 | l’AINS. + Cobimétinib Augmentation du risque hémorragique. Surveillance clinique. + Diurétiques, inhibiteurs de l’enzyme de conver |
| 2 | 0.028 | RAMIPRIL |  | Autre document PDF | 2 | any other ... 5WARNINGSANDPRECAUTIONS 6ADVERSEREACTIONS 6.1Clinical TrialsExperience-Becauseclinicaltrialsare conductedunderwidely |
| 3 | 0.027 | DICLOFENAC | biofenac | RCP | 11 | de précautions d’emploi + Anticoagulants (autres que les anticoagulants oraux, les héparines de bas poids moléculaire et apparenté |
| 4 | 0.026 | DICLOFENAC |  | RCP | 8 | mis en œuvre les précautions recommandées. Pour connaître les risques et les niveaux de contraintes spécifiques aux médicaments hy |
| 5 | 0.025 | NIFEDIPINE |  | Autre document PDF | OCR — pagination non précisée | increase in exposure to nifedipine by cimetidine was accompanied by relevant changes in blood pressure or heart rate in normotensi |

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
| 1 | 48.656 | AMLODIPINE | AMLOR | Nomenclature | nom commercial AMLOR | AMLOR est un nom commercial de la DCI amlodipine (dénomination commune internationale : amlodipine). Nomenclature pharmaceutique a |
| 2 | 43.741 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | la nomenclature nationale des produits pharmaceutiques (MIPH). AMLODAL 10MG es t- il enregistré en Algerie? Oui, AMLODAL 10MG figu |
| 3 | 42.403 | AMLODIPINE |  | Nomenclature | DCI amlodipine | Nomenclature pharmaceutique algérienne — DCI amlodipine (code ATC C08CA01, classe Antihypertenseurs). Liste des formes pharmaceuti |
| 4 | 36.919 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | enregistre en Algerie enclature nationale des produits pharmaceutiques (date .d'enregistrement : 2007-12-31, échéance : 2023-07-23 |
| 5 | 35.215 | AMLODIPINE | mibral | Autre document PDF | OCR — pagination non précisée | (date .d'enregistrement : 201 5- 1 2- 13, échéance : 202 6- 0 1- 13) ?MIBRAL10MGest -i l ungenerique .MIBRAL 10MG est classé dans  |

**Semantic** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.908 | AMLODIPINE |  | RCP | OCR — pagination non précisée | DailyMed - AMLODIPINE- a mlodipine besylate tablet An official website of the United States government Here's how you know Y ## NI |
| 2 | 0.902 | AMLODIPINE |  | Autre document PDF | OCR — pagination non précisée | BasedeDonnéesPubliquedes Medicaments MINISTERE DU TRAVAIL, DE LA SANTE, DES SOLIDARITES ETDES FAMILLES Frutermite Derniere mise a  |
| 3 | 0.896 | AMLODIPINE | AMLODIPAL | Nomenclature | nom commercial AMLODIPAL | AMLODIPAL est un nom commercial de la DCI amlodipine (dénomination commune internationale : amlodipine). Nomenclature pharmaceutiq |
| 4 | 0.896 | AMLODIPINE |  | RCP | OCR — pagination non précisée | amlodipine has been demonstrated in a total of 15 double -b lind, placebo -c ontrolled, randomized studies involving 800 ... ####  |
| 5 | 0.896 | AMLODIPINE | AMLODIPINE MM | Nomenclature | nom commercial AMLODIPINE MM | AMLODIPINE MM est un nom commercial de la DCI amlodipine (dénomination commune internationale : amlodipine). Nomenclature pharmace |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.029 | AMLODIPINE | AMLODIPINE MM | Nomenclature | nom commercial AMLODIPINE MM | AMLODIPINE MM est un nom commercial de la DCI amlodipine (dénomination commune internationale : amlodipine). Nomenclature pharmace |
| 2 | 0.029 | AMLODIPINE | AMLODIPAL | Nomenclature | nom commercial AMLODIPAL | AMLODIPAL est un nom commercial de la DCI amlodipine (dénomination commune internationale : amlodipine). Nomenclature pharmaceutiq |
| 3 | 0.029 | AMLODIPINE |  | Nomenclature | DCI amlodipine | Nomenclature pharmaceutique algérienne — DCI amlodipine (code ATC C08CA01, classe Antihypertenseurs). Liste des formes pharmaceuti |
| 4 | 0.027 | AMLODIPINE | AMLOPINE | Nomenclature | nom commercial AMLOPINE | AMLOPINE est un nom commercial de la DCI amlodipine (dénomination commune internationale : amlodipine). Nomenclature pharmaceutiqu |
| 5 | 0.026 | AMLODIPINE | AMLOMED | Nomenclature | nom commercial AMLOMED | AMLOMED est un nom commercial de la DCI amlodipine (dénomination commune internationale : amlodipine). Nomenclature pharmaceutique |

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
| 1 | 55.999 | CIPROFLOXACINE |  | Notice | 1 | due to a bacterial infection. If you have a severe infection or one that is caused by more than one type of bacterium, you may be  |
| 2 | 54.100 | CIPROFLOXACINE |  | Notice | 1 | meals, do not eat or drink any dairy products (such as milk or yoghurt) or drinks with added calcium when you take the tablets, as |
| 3 | 47.529 | CIPROFLOXACINE |  | Notice | 1 | when your doctor considered this necessary. 2. What you need to know before you take Ciprofloxacin Do not take Ciprofloxacin: • if |
| 4 | 43.494 | CIPROFLOXACINE |  | Notice | 2 | are not sure how many tablets to take and how to take Ciprofloxacin. a. Swallow the tablets with plenty of fluid. Do not chew the  |
| 5 | 42.541 | CIPROFLOXACINE |  | Notice | 2 | while you are taking Ciprofloxacin. If you take more Ciprofloxacin than you should If you take more than the prescribed dose, get  |

**Semantic** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.895 | CIPROFLOXACINE |  | Notice | 1 | meals, do not eat or drink any dairy products (such as milk or yoghurt) or drinks with added calcium when you take the tablets, as |
| 2 | 0.893 | CÉFIXIME |  | Autre document PDF | 85 | pyelonephritis. PLoS One 2022; 17:e0274194. 75 Saad S, Mina N, Lee C, Afra K. Oral beta-lactam step down in bacteremic E. coli uri |
| 3 | 0.890 | CLINDAMYCINE |  | RCP | 5 | BasedeDonnéesPubliquedesMedicaments ·Curarisants Potentialisation des curares lorsque I'antibiotique est administre par voie paren |
| 4 | 0.889 | CÉFUROXIME | ZINNAT | RCP | 19 | MINISTÈRE DU TRAVAIL, DE LA SANTÉ, DES SOLIDARITÉS ET DES FAMILLES https:// /medicament/69634836/extrait#tab-rcp 19/19 |
| 5 | 0.887 | CÉFIXIME |  | Autre document PDF | 80 | in patients with pyelonephritis, United States(1). Emerg Infect Dis 2016; 22:1594–603. 38 Bedoin M, Cazorla C, Lucht F, et al. Ris |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.033 | CIPROFLOXACINE |  | Notice | 1 | meals, do not eat or drink any dairy products (such as milk or yoghurt) or drinks with added calcium when you take the tablets, as |
| 2 | 0.027 | CIPROFLOXACINE |  | Notice | 2 | attempts, or complete suicide), (see Section 2: Warnings and precautions) or hallucinations - pins and needles, unusual sensitivit |
| 3 | 0.027 | CIPROFLOXACINE |  | Notice | 1 | throat/ pharynx/mouth or urinary problems you should see your doctor immediately. A blood test will be taken to check possible red |
| 4 | 0.016 | CIPROFLOXACINE |  | Notice | 1 | due to a bacterial infection. If you have a severe infection or one that is caused by more than one type of bacterium, you may be  |
| 5 | 0.016 | CÉFIXIME |  | Autre document PDF | 85 | pyelonephritis. PLoS One 2022; 17:e0274194. 75 Saad S, Mina N, Lee C, Afra K. Oral beta-lactam step down in bacteremic E. coli uri |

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
| 1 | 52.254 | NAPROXENE |  | Autre document PDF | 1 | total daily dose of naproxen is approximately 10 mg/kg given in 2 divided doses. Dosing with NAPROSYN tablets is not appropriate f |
| 2 | 47.633 | NAPROXENE |  | Autre document PDF | 3 | for children weighing less than 50 kilograms. 2.4 Management of Pain, Primary Dysmenorrhea, and Acute Tendonitis and Bursitis The  |
| 3 | 46.943 | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | 3 | · d'environ 60 mg/kg/jour de paracétamol à répartir en 4 prises, soit environ 15 mg/kg toutes les 6 heures, · d’environ 3 mg/kg/jo |
| 4 | 40.125 | PARACETAMOL | panadol | Notice | 1 | hépatique n'intervient que 3 jours après le surdosage. t:hospitalisation est obligatoire. même en cas d'Intoxication présumée. T@i |
| 5 | 39.763 | PARACÉTAMOL + CODÉINE | PARACETAMOL CODEINE ARROW | RCP | 2 | si nécessaire au bout de 6 heures, ou éventuellement 2 comprimés effervescents en cas de douleur intense sans dépasser 6 comprimés |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.855 | NÉFOPAM |  | Autre document PDF | 3 | the market, undoubtedly contributed to the growth of nefopam use as a single analgesic or in combination with other pain relievers |
| 2 | 0.854 | PARACÉTAMOL + CODÉINE | PARACETAMOL CODEINE ARROW | RCP | 2 | si nécessaire au bout de 6 heures, ou éventuellement 2 comprimés effervescents en cas de douleur intense sans dépasser 6 comprimés |
| 3 | 0.852 | AMOXICILLINE |  | Autre document PDF | 80 | This document is copyrighted and is property of the American Academy of Pediatrics and its Board of Directors. All authors have fi |
| 4 | 0.852 | PARACETAMOL | panadol | RCP | 1 | aux enfants de moins de 16 ans.  L'intervalle minimum entre les prises est de 4 heures et la dose quotidienne maximale est de 4 0 |
| 5 | 0.851 | PARACETAMOL |  | Notice | 1 | , , oUJours pre re ce m lcamen exa emen comme ns c e no xe ou qu 1 YOUS a été rKommandé par YOtremédecin ou pharmacien. Encas de d |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.032 | PARACÉTAMOL + CODÉINE | PARACETAMOL CODEINE ARROW | RCP | 2 | si nécessaire au bout de 6 heures, ou éventuellement 2 comprimés effervescents en cas de douleur intense sans dépasser 6 comprimés |
| 2 | 0.031 | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | 3 | · d'environ 60 mg/kg/jour de paracétamol à répartir en 4 prises, soit environ 15 mg/kg toutes les 6 heures, · d’environ 3 mg/kg/jo |
| 3 | 0.029 | NAPROXENE |  | Autre document PDF | 1 | total daily dose of naproxen is approximately 10 mg/kg given in 2 divided doses. Dosing with NAPROSYN tablets is not appropriate f |
| 4 | 0.028 | PARACETAMOL | panadol | RCP | 1 | aux enfants de moins de 16 ans.  L'intervalle minimum entre les prises est de 4 heures et la dose quotidienne maximale est de 4 0 |
| 5 | 0.027 | CIPROFLOXACINE |  | Notice | 2 | while you are taking Ciprofloxacin. If you take more Ciprofloxacin than you should If you take more than the prescribed dose, get  |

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
| 1 | 18.025 | BISOPROLOL |  | Notice | 5 | d’être particulièrement attentif en début de traitement, en cas de modification de posologie ainsi qu’en cas de consommation d’alc |
| 2 | 17.436 | AMLODIPINE |  | Notice | OCR — pagination non précisée | geélule contient Sans objet. ## 3. COMMENT PRENDRE AMLODIPINE ALMUS 1O mg, gelule ? + Veillez a toujours prendre ce medicament en  |
| 3 | 17.011 | SPIRONOLACTONE |  | Notice | 5 | ALDACTONE 75 mg, comprimé sécable contient du lactose et du sodium. Si votre médecin vous a informé(e) d'une intolérance à certain |
| 4 | 16.835 | NÉBIVOLOL |  | Notice | 7 | cardiaque aiguë. Vous pouvez prendre du charbon activé (disponible en pharmacie) en attendant l'arrivée du médecin. Si vous oublie |
| 5 | 16.804 | CÉFUROXIME | ZINNAT | Notice | 4 | COMMENT PRENDRE ZINNAT 250 mg, comprimé pelliculé ? Veillez à toujours prendre ce médicament en suivant exactement les indications |

**Semantic** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.878 | NAPROXENE |  | Autre document PDF | 3 | on the clinical response of the patient. A lower daily dose may suffice for long-term administration. The morning and evening dose |
| 2 | 0.878 | NÉFOPAM |  | Autre document PDF | 2 | is widely used as perioperative co-analgesic for multimodal analgesia, but also in chronic pain such as migraine, facial pain and  |
| 3 | 0.875 | NAPROXENE |  | Autre document PDF | 9 | 10 of the 98 patients were age 75 and older. Naproxen was administered at doses of 375 mg twice daily or 750 mg twice daily for up |
| 4 | 0.873 | CLARITHROMYCINE |  | Notice | 1 | tablets for adults and children over 12 years is 250 mg twice daily for 6 to 14 days, e.g. one 250 mg tablet in the morning and on |
| 5 | 0.869 | NAPROXENE |  | Autre document PDF | 3 | potential increased risk. 2.3 Polyarticular Juvenile Idiopathic Arthritis Naproxen solid-oral dosage forms may not allow for the f |

**Hybrid** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.027 | SPIRONOLACTONE |  | Notice | 5 | fonction du poids de l’enfant. Le comprimé peut être divisé en doses égales. Utilisation chez les adultes La dose recommandée vari |
| 2 | 0.025 | ENALAPRIL |  | Notice | 6 | a toujours prendre ce medicament en suivant exactement les indications de votre médecin ou votrepharmacien.Verifiezaupresdevotreme |
| 3 | 0.016 | BISOPROLOL |  | Notice | 5 | d’être particulièrement attentif en début de traitement, en cas de modification de posologie ainsi qu’en cas de consommation d’alc |
| 4 | 0.016 | NAPROXENE |  | Autre document PDF | 3 | on the clinical response of the patient. A lower daily dose may suffice for long-term administration. The morning and evening dose |
| 5 | 0.016 | AMLODIPINE |  | Notice | OCR — pagination non précisée | geélule contient Sans objet. ## 3. COMMENT PRENDRE AMLODIPINE ALMUS 1O mg, gelule ? + Veillez a toujours prendre ce medicament en  |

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
| 1 | 29.462 | KETOPROFENE |  | Notice | 1 | type 1%, c'est-à-dire Inhibiteurs Sélectifs de la Recapture de la Sérotonine), des médicaments prévenant la formation de caillots  |
| 2 | 27.981 | MELOXICAM |  | Notice | 4 | généralement au(x) même(s) endroit(s)) après avoir pris du méloxicam ou d’autres oxicams (par exemple piroxicam). Si vous développ |
| 3 | 26.990 | COTRIMOXAZOLE |  | Notice | 2 | diagnostiquées et traitées rapidement. Si vous éprouvez des symptômes multiples tels que de la fièvre, un gonflement des glandes,  |
| 4 | 26.002 | AMOXICILLINE | CLAMOXYL_250 _mg5__ml | Notice | 6 | type grippal accompagnés d’une éruption cutanée, de fièvre, de ganglions enflés, et de résultats anormaux des tests sanguins (dont |
| 5 | 25.574 | COTRIMOXAZOLE |  | Notice | 3 | voie d'administration Voie orale. Le comprimé peut être divisé en doses égales. Fréquence d'administration L'administration se fer |

**Semantic** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.848 | NAPROXENE |  | Autre document PDF | 14 | black and sticky like tar diarrhea unusual weight gain itching skin rash or blisters with fever your skin or eyes look yellow swel |
| 2 | 0.846 | NAPROXENE |  | Autre document PDF | 14 | NSAID but it does not increase the chance of a heart attack. Aspirin can cause bleeding in the brain, stomach, and intestines. Asp |
| 3 | 0.845 | NAPROXENE |  | Autre document PDF | 13 | “anticoagulants”, “SSRIs”, or “SNRIs” increasing doses of NSAIDs older age longer use of NSAIDs poor health smoking advanced liver |
| 4 | 0.843 | AMOXICILLINE |  | Autre document PDF | 28 | attention.56 Pain associated with AOM can be substantial in the first few days of illness and often persists longer in young child |
| 5 | 0.843 | AZITHROMYCINE |  | Notice | 2 | - hot flush - sudden wheeziness, bleeding from the nose - constipation, wind#, impaired digestion (dyspepsia), inflammation of the |

**Hybrid** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.029 | NÉFOPAM |  | Autre document PDF | 7 | clinical effects in patients with persistent and chronic pain. In patients discharged after ambulatory functional surgery, the ora |
| 2 | 0.016 | KETOPROFENE |  | Notice | 1 | type 1%, c'est-à-dire Inhibiteurs Sélectifs de la Recapture de la Sérotonine), des médicaments prévenant la formation de caillots  |
| 3 | 0.016 | NAPROXENE |  | Autre document PDF | 14 | black and sticky like tar diarrhea unusual weight gain itching skin rash or blisters with fever your skin or eyes look yellow swel |
| 4 | 0.016 | MELOXICAM |  | Notice | 4 | généralement au(x) même(s) endroit(s)) après avoir pris du méloxicam ou d’autres oxicams (par exemple piroxicam). Si vous développ |
| 5 | 0.016 | NAPROXENE |  | Autre document PDF | 14 | NSAID but it does not increase the chance of a heart attack. Aspirin can cause bleeding in the brain, stomach, and intestines. Asp |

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
| 1 | 61.856 | TRAMADOL | TRAMEX | Nomenclature | nom commercial TRAMEX | TRAMEX est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature pharmaceutique algé |
| 2 | 32.434 | TRAMADOL | TRAMADOL BEKER | Nomenclature | nom commercial TRAMADOL BEKER | TRAMADOL BEKER est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature pharmaceuti |
| 3 | 32.434 | TRAMADOL | TRAMADOL NOVAGENERICS | Nomenclature | nom commercial TRAMADOL NOVAGENERICS | TRAMADOL NOVAGENERICS est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature phar |
| 4 | 32.337 | TRAMADOL | DOLEX | Nomenclature | nom commercial DOLEX | DOLEX est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature pharmaceutique algér |
| 5 | 32.337 | TRAMADOL | DOLTRAM | Nomenclature | nom commercial DOLTRAM | DOLTRAM est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature pharmaceutique alg |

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
| 4 | 0.031 | TRAMADOL | TRAMAL | Nomenclature | nom commercial TRAMAL | TRAMAL est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature pharmaceutique algé |
| 5 | 0.030 | TRAMADOL | DOLEX | Nomenclature | nom commercial DOLEX | DOLEX est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature pharmaceutique algér |

### Q10 - Niveau 1 — Direct (Dose maximale dans un RCP en français)
**Original question:** Quelle est la dose quotidienne maximale de tramadol chez l’adulte selon le RCP ?
**French question after normalization:** Quelle est la dose quotidienne maximale de tramadol chez l’adulte selon le RCP ?
**English translation:** What is the maximum daily dose of tramadol in adults according to the Summary of Product Characteristics (SmPC)?
**English dictionary terms:** tramadol, tramadol, dose, dosage, posology, how to take, maximum daily dose, maximum dose, not exceed, should not exceed
**BM25 query:** Quelle est la dose quotidienne maximale de tramadol chez l’adulte selon le RCP ? tramadol tramadol dose dosage posology how to take maximum daily dose maximum dose not exceed should not exceed
**Semantic query:** What is the maximum daily dose of tramadol in adults according to the Summary of Product Characteristics (SmPC)? tramadol tramadol dose dosage posology how to take maximum daily dose maximum dose not exceed should not exceed

**BM25** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 48.051 | NAPROXENE |  | Autre document PDF | 1 | total daily dose of naproxen is approximately 10 mg/kg given in 2 divided doses. Dosing with NAPROSYN tablets is not appropriate f |
| 2 | 43.768 | NAPROXENE |  | Autre document PDF | 3 | for children weighing less than 50 kilograms. 2.4 Management of Pain, Primary Dysmenorrhea, and Acute Tendonitis and Bursitis The  |
| 3 | 39.504 | CEFTRIAXONE |  | Notice | 3 | par jour, selon la sévérité et le type d’infection. Si vous avez une infection sévère, votre médecin vous donnera une dose plus él |
| 4 | 36.978 | TRAMADOL | TRAMADOL ARROW | RCP | 15 | essais comprenaient le traitement des douleurs post- chirurgicales (principalement abdominales), des douleurs d’extractions dentai |
| 5 | 36.410 | TRAMADOL | TRAMADOL ARROW | RCP | 4 | dose d’opioïdes utilisée. Chez les patients présentant une ACS, une diminution de la dose totale d’opioïdes doit être envisagée. L |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.883 | AZITHROMYCINE |  | RCP | 1 | experience and to help us understand how our site is used. You can find out more about your options on our Cookies page. Accept al |
| 2 | 0.881 | LÉVOFLOXACINE |  | RCP | 1 | to help us understand how our site is used. You can find out more about your options on our Cookies page. Accept all cookies Rejec |
| 3 | 0.880 | LÉVOFLOXACINE |  | RCP | 4 | Site Maps Delivered to you by We use cookies to improve your experience and to help us understand how our site is used. You can fi |
| 4 | 0.879 | CLARITHROMYCINE |  | RCP | 1 | experience and to help us understand how our site is used. You can find out more about your options on our Cookies page. Accept al |
| 5 | 0.879 | CIPROFLOXACINE |  | RCP | 1 | to improve your experience and to help us understand how our site is used. You can find out more about your options on our Cookies |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.030 | TRAMADOL | TRAMADOL ARROW | Notice | 4 | nécessité de continuer le traitement antalgique. Si les doses dépassent la posologie maximale quotidienne recommandée (400 mg), vo |
| 2 | 0.028 | TRAMADOL | TRAMADOL ARROW | RCP | 15 | essais comprenaient le traitement des douleurs post- chirurgicales (principalement abdominales), des douleurs d’extractions dentai |
| 3 | 0.028 | TRAMADOL | TRAMADOL ARROW | RCP | 16 | Population pédiatrique Les profils pharmacocinétiques du tramadol et de l’O-desméthyltramadol après administration par voie orale  |
| 4 | 0.028 | TRAMADOL | TRAMADOL ALMUS | RCP | 14 | Linéarité Le profil pharmacocinétique du tramadol est linéaire dans la plage de doses thérapeutiques. La relation entre les concen |
| 5 | 0.027 | TRAMADOL | TRAMADOL ALMUS | RCP | 12 | à faible dose. Les essais conduits ont confirmé l'efficacité du tramadol. Le profil de sécurité du tramadol était similaire chez l |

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
| 1 | 77.658 | AMLODIPINE |  | RCP | OCR — pagination non précisée | variable de la concentration minimale de la ciclosporine (de O % a 4o % en moyenne). Le taux de ciclosporine doit etre surveillé c |
| 2 | 74.343 | AMLODIPINE | mibral | RCP | 4 | et l’amlodipine chez des volontaires sains ou d’autres populations, à l’exception des patients ayant bénéficié d’une transplantati |
| 3 | 63.220 | AMLODIPINE | mibral | RCP | 4 | rapport à la simvastatine seule. La dose quotidienne de simvastatine doit être limitée à 20 mg chez les patients traités par amlod |
| 4 | 50.087 | AMLODIPINE | mibral | Autre document PDF | OCR — pagination non précisée | < Medicaments contenant cette substance SUBSTANCE SIMVASTATINE CONDUITE A TENIR RISQUES Ne pas dépasser la posologie de 20 mg/j de |
| 5 | 47.783 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | la rifampicine et apres son arret. via la classeAN/TAGONISTES DES CANAUX CALCIQUESSource : ANSM/ https :/ /www . /med i cament/enr |

**Semantic** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.883 | NIFEDIPINE |  | Autre document PDF | OCR — pagination non précisée | of multiple cimetidine doses on the single or multiple dose pharmacokinetics of nifedipine. Two studies investigated the impact of |
| 2 | 0.876 | AMLODIPINE |  | RCP | OCR — pagination non précisée | variable de la concentration minimale de la ciclosporine (de O % a 4o % en moyenne). Le taux de ciclosporine doit etre surveillé c |
| 3 | 0.873 | NIFEDIPINE |  | Autre document PDF | OCR — pagination non précisée | is not likely to be of clinical relevance. Pantoprazole: In healthy volunteers the exposure to neither drug was changed significan |
| 4 | 0.872 | CÉFIXIME |  | Autre document PDF | 27 | 0.78; 95% CI: 0.63 to 0.95), but this finding was clearly driven by a high rate of gastrointestinal disturbances in the imipenem–c |
| 5 | 0.871 | NIFEDIPINE |  | Autre document PDF | OCR — pagination non précisée | increase in exposure to nifedipine by cimetidine was accompanied by relevant changes in blood pressure or heart rate in normotensi |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.033 | AMLODIPINE |  | RCP | OCR — pagination non précisée | variable de la concentration minimale de la ciclosporine (de O % a 4o % en moyenne). Le taux de ciclosporine doit etre surveillé c |
| 2 | 0.031 | AMLODIPINE | mibral | RCP | 4 | et l’amlodipine chez des volontaires sains ou d’autres populations, à l’exception des patients ayant bénéficié d’une transplantati |
| 3 | 0.031 | AMLODIPINE | mibral | RCP | 4 | rapport à la simvastatine seule. La dose quotidienne de simvastatine doit être limitée à 20 mg chez les patients traités par amlod |
| 4 | 0.027 | AMLODIPINE |  | RCP | OCR — pagination non précisée | Angina and/or Myocardial Infarction - Rarely,patients, particularly those with severe obstructive coronary artery disease, have de |
| 5 | 0.027 | AMLODIPINE |  | RCP | OCR — pagination non précisée | and 100 mg amlodipine/kg in mice and rats, respectively, caused deaths. Single oral amlodipine maleate doses equivalent to ... ### |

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
| 1 | 30.174 | LOSARTAN |  | Autre document PDF | 8 | contient des composants qui inhibent les enzymes CYP450 et peuvent diminuer la concentration du métabolite actif du losartan, ce q |
| 2 | 27.498 | LOSARTAN |  | RCP | 8 | BasedeDonneesPubliquedesMedicaments la concentration du metabolite actif du losartan, ce qui peut réduire I'effet therapeutique. L |
| 3 | 25.941 | LOSARTAN |  | Notice | 5 | BasedeDonnéesPubliquedesMedicaments Si vous prenez un IEC ou I'aliskiren (voir également les rubriques 《 Ne prenez jamais LOSARTAN |
| 4 | 25.838 | LOSARTAN |  | Autre document PDF | 6 | aussi chez les patients présentant une insuffisance cardiaque et une arythmie cardiaque symptomatique menaçant le pronostic vital  |
| 5 | 25.445 | LOSARTAN |  | Autre document PDF | 9 | L'exposition à un traitement par antagoniste de l'angiotensine II pendant les 2ème et 3ème trimestres de la grossesse est connue p |

**Semantic** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.876 | LOSARTAN |  | Autre document PDF | 9 | L'exposition à un traitement par antagoniste de l'angiotensine II pendant les 2ème et 3ème trimestres de la grossesse est connue p |
| 2 | 0.869 | LOSARTAN |  | Autre document PDF | 8 | contient des composants qui inhibent les enzymes CYP450 et peuvent diminuer la concentration du métabolite actif du losartan, ce q |
| 3 | 0.867 | LOSARTAN |  | Autre document PDF | 6 | soit considéré comme essentiel, il est recommandé de modifier le traitement antihypertenseur pour un médicament ayant un profil de |
| 4 | 0.867 | LOSARTAN |  | Autre document PDF | 2 | DailyMed-LOSARTANPOTASSIUM 25 MG-losartan potassium tablet,film coated LOSARTAN POTASSIUM 50 MG-losarta... BOXEDWARNING (WHAT IS T |
| 5 | 0.866 | LOSARTAN |  | Autre document PDF | 8 | conclure. Cependant une petite augmentation du risque de malformation congénitale ne peut être exclue. Il n'existe pas d'études ép |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.033 | LOSARTAN |  | Autre document PDF | 8 | contient des composants qui inhibent les enzymes CYP450 et peuvent diminuer la concentration du métabolite actif du losartan, ce q |
| 2 | 0.032 | LOSARTAN |  | Autre document PDF | 9 | L'exposition à un traitement par antagoniste de l'angiotensine II pendant les 2ème et 3ème trimestres de la grossesse est connue p |
| 3 | 0.031 | LOSARTAN |  | Autre document PDF | 2 | DailyMed-LOSARTANPOTASSIUM 25 MG-losartan potassium tablet,film coated LOSARTAN POTASSIUM 50 MG-losarta... BOXEDWARNING (WHAT IS T |
| 4 | 0.030 | LOSARTAN |  | Autre document PDF | 6 | aussi chez les patients présentant une insuffisance cardiaque et une arythmie cardiaque symptomatique menaçant le pronostic vital  |
| 5 | 0.030 | LOSARTAN |  | RCP | 8 | BasedeDonneesPubliquedesMedicaments la concentration du metabolite actif du losartan, ce qui peut réduire I'effet therapeutique. L |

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
| 1 | 83.154 | NAPROXENE |  | Autre document PDF | 2 | of Fertility 14 CLINICAL STUDIES 16 HOW SUPPLIED/STORAGE AND HANDLING 17 PATIENT COUNSELING INFORMATION * FULL PRESCRIBING INFORMA |
| 2 | 78.857 | NAPROXENE |  | Autre document PDF | 4 | of follow-up. Avoid the use of naproxen sodium in patients with a recent MI unless the benefits are expected to outweigh the risk  |
| 3 | 63.023 | NAPROXENE |  | Autre document PDF | 1 | HIGHLIGHTS OF PRESCRIBING INFORMATION These highlights do not include all the information needed to use NAPROXEN SODIUM TABLETS sa |
| 4 | 57.228 | NAPROXENE |  | Autre document PDF | 12 | that accompanies each prescription dispensed. Inform patients, families, or their caregivers of the following information before i |
| 5 | 57.224 | NAPROXENE |  | Autre document PDF | 2 | an increased risk of serious gastrointestinal (GI) adverse events including bleeding, ulceration, and perforation of the stomach o |

**Semantic** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.931 | NAPROXENE |  | Autre document PDF | 4 | of follow-up. Avoid the use of naproxen sodium in patients with a recent MI unless the benefits are expected to outweigh the risk  |
| 2 | 0.929 | NAPROXENE |  | Autre document PDF | 2 | of Fertility 14 CLINICAL STUDIES 16 HOW SUPPLIED/STORAGE AND HANDLING 17 PATIENT COUNSELING INFORMATION * FULL PRESCRIBING INFORMA |
| 3 | 0.918 | NAPROXENE |  | Autre document PDF | 3 | of previous CV symptoms. Patients should be informed about the symptoms of serious CV events and the steps to take if they occur.  |
| 4 | 0.915 | NAPROXENE |  | Autre document PDF | 1 | graft (CABG) surgery. (4, 5.1) NSAIDs cause an increased risk of serious gastrointestinal (GI) adverse events including bleeding,  |
| 5 | 0.913 | NAPROXENE |  | Autre document PDF | 4 | at a time. Avoid use in patients at higher risk unless benefits are expected to outweigh the increased risk of bleeding. For such  |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.033 | NAPROXENE |  | Autre document PDF | 2 | of Fertility 14 CLINICAL STUDIES 16 HOW SUPPLIED/STORAGE AND HANDLING 17 PATIENT COUNSELING INFORMATION * FULL PRESCRIBING INFORMA |
| 2 | 0.033 | NAPROXENE |  | Autre document PDF | 4 | of follow-up. Avoid the use of naproxen sodium in patients with a recent MI unless the benefits are expected to outweigh the risk  |
| 3 | 0.031 | NAPROXENE |  | Autre document PDF | 1 | graft (CABG) surgery. (4, 5.1) NSAIDs cause an increased risk of serious gastrointestinal (GI) adverse events including bleeding,  |
| 4 | 0.031 | NAPROXENE |  | Autre document PDF | 12 | that accompanies each prescription dispensed. Inform patients, families, or their caregivers of the following information before i |
| 5 | 0.031 | NAPROXENE |  | Autre document PDF | 2 | an increased risk of serious gastrointestinal (GI) adverse events including bleeding, ulceration, and perforation of the stomach o |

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
| 1 | 68.337 | AZITHROMYCINE |  | Notice | 1 | Pregnancy Your doctor will decide if you should take this medicine during pregnancy, only after making sure that the benefits outw |
| 2 | 57.378 | AZITHROMYCINE |  | Notice | 1 | (QT prolongation), such as the following: − Quinidine, procainamide, dofetilide, amiodarone and sotalol(to treat an irregular hear |
| 3 | 55.579 | CIPROFLOXACINE |  | Notice | 1 | meals, do not eat or drink any dairy products (such as milk or yoghurt) or drinks with added calcium when you take the tablets, as |
| 4 | 46.245 | CLARITHROMYCINE |  | Notice | 1 | Please tell your doctor if you are taking oral contraceptive pills and diarrhoea or vomiting occurs, as you may need to take extra |
| 5 | 34.005 | NAPROXENE |  | Autre document PDF | 13 | or any other NSAIDs. right before or after heart bypass surgery. Before taking NSAIDs, tell your healthcare provider about all of  |

**Semantic** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.921 | AZITHROMYCINE |  | Notice | 1 | Pregnancy Your doctor will decide if you should take this medicine during pregnancy, only after making sure that the benefits outw |
| 2 | 0.901 | AZITHROMYCINE |  | Notice | 1 | (QT prolongation), such as the following: − Quinidine, procainamide, dofetilide, amiodarone and sotalol(to treat an irregular hear |
| 3 | 0.889 | AZITHROMYCINE |  | Notice | 1 | risk of being infected with organisms that belong to the Mycobacterium avium complex which usually affect people living with HIV w |
| 4 | 0.888 | AZITHROMYCINE |  | Notice | 2 | vomiting, diarrhoea, abdominal pain and nausea. Tell your doctor or contact your nearest hospital emergency department immediately |
| 5 | 0.886 | AZITHROMYCINE |  | Notice | 2 | before a meal may help make it easier on your stomach. Azithromycin 500 mg: This should be taken by mouth as a single daily dose.  |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.033 | AZITHROMYCINE |  | Notice | 1 | Pregnancy Your doctor will decide if you should take this medicine during pregnancy, only after making sure that the benefits outw |
| 2 | 0.032 | AZITHROMYCINE |  | Notice | 1 | (QT prolongation), such as the following: − Quinidine, procainamide, dofetilide, amiodarone and sotalol(to treat an irregular hear |
| 3 | 0.031 | CLARITHROMYCINE |  | Notice | 1 | Please tell your doctor if you are taking oral contraceptive pills and diarrhoea or vomiting occurs, as you may need to take extra |
| 4 | 0.029 | CIPROFLOXACINE |  | Notice | 1 | meals, do not eat or drink any dairy products (such as milk or yoghurt) or drinks with added calcium when you take the tablets, as |
| 5 | 0.028 | NAPROXENE |  | Autre document PDF | 13 | or any other NSAIDs. right before or after heart bypass surgery. Before taking NSAIDs, tell your healthcare provider about all of  |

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
| 1 | 22.258 | CIPROFLOXACINE |  | Notice | 2 | are not sure how many tablets to take and how to take Ciprofloxacin. a. Swallow the tablets with plenty of fluid. Do not chew the  |
| 2 | 21.155 | CLARITHROMYCINE |  | Notice | 2 | than your doctor has told you to, or if a child accidentally swallows some tablets, contact your doctor or nearest hospital emerge |
| 3 | 20.853 | NÉBIVOLOL |  | RCP | 2 | l'effet antihypertenseur n'a été observée que lors de l'association de TEMERIT avec 12,5 mg à 25 mg d'hydrochlorothiazide. Insuffi |
| 4 | 20.223 | NAPROXENE |  | Autre document PDF | 3 | days following CABG surgery found an increased incidence of myocardial infarction and stroke. NSAIDs are contraindicated in the se |
| 5 | 20.109 | LOSARTAN |  | Autre document PDF | 14 | cliniquement significatifs sur la fréquence cardiaque. L'efficacité du losartan est comparable chez l'homme et la femme ainsi que  |

**Semantic** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.856 | AZITHROMYCINE |  | Notice | 1 | (QT prolongation), such as the following: − Quinidine, procainamide, dofetilide, amiodarone and sotalol(to treat an irregular hear |
| 2 | 0.850 | AZITHROMYCINE |  | Notice | 1 | that you tell your doctor if you are using any of the following medicines: • Atorvastatin and other medicines from the statins gro |
| 3 | 0.847 | CLARITHROMYCINE |  | Notice | 2 | doctor or pharmacist. This includes any possible side effects not listed in this leaflet. You can also report side effects directl |
| 4 | 0.847 | AZITHROMYCINE |  | Notice | 2 | of fear and concern (anxiety), acute confusional state (delirium), - hallucination - fainting (syncope) - fits (seizures) - reduce |
| 5 | 0.847 | AZITHROMYCINE |  | Notice | 2 | side effects directly via Yellow Card Scheme Website: www.mhra.gov.uk/yellowcard or search for MHRA Yellow Card in the Google Play |

**Hybrid** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.030 | CLARITHROMYCINE |  | Notice | 2 | than your doctor has told you to, or if a child accidentally swallows some tablets, contact your doctor or nearest hospital emerge |
| 2 | 0.028 | NAPROXENE |  | Autre document PDF | 3 | days following CABG surgery found an increased incidence of myocardial infarction and stroke. NSAIDs are contraindicated in the se |
| 3 | 0.027 | CLARITHROMYCINE |  | Notice | 1 | Clarithromycin; • if you have heart problems (e.g. heart disease, heart failure, an unusually slow heart rate) • if you have any l |
| 4 | 0.024 | CLARITHROMYCINE |  | Notice | 1 | carefully before you start taking this medicine because it contains important information for you. - Keep this leaflet. You may ne |
| 5 | 0.024 | CIPROFLOXACINE |  | Notice | 1 | (for depression, diabetic nerve damage or incontinence) • lidocaine (for heart conditions or anaesthetic use) • sildenafil (e.g. f |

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
| 1 | 40.312 | INDAPAMIDE |  | RCP | 7 | Dans le cas d’une association rationnelle, utile pour certains patients, la survenue d’une hypokaliémie ou d’une hyperkaliémie (en |
| 2 | 34.734 | COTRIMOXAZOLE |  | RCP | 3 | déconseillée (voir rubrique 4.4) + Répaglinide Risque d’augmentation des concentrations plasmatiques du répaglinide par inhibition |
| 3 | 27.507 | INDAPAMIDE |  | Notice | 4 | la raideur musculaire survenant lors de maladie comme la sclérose en plaque), · allopurinol (pour le traitement de la goutte), · d |
| 4 | 18.842 | RAMIPRIL |  | RCP | 21 | de néphropathie diabetique. L'étude ALTITUDE (Aliskiren Trial in Type 2 Diabetes Using Cardiovascular and Renal Disease Endpoints) |
| 5 | 18.774 | RAMIPRIL |  | RCP | 21 | essais randomisés et controlés (ONTARGET (ONgoing Telmisartan Alone and in combination with Ramipril Global Endpoint Trial) etVA N |

**Semantic** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.870 | NIFEDIPINE |  | Autre document PDF | OCR — pagination non précisée | absorption of metformin. Miglitol: No effect of miglitol was observed on the pharmacokinetics and pharmacodynamics of nifedipine.  |
| 2 | 0.859 | NIFEDIPINE |  | Autre document PDF | OCR — pagination non précisée | of 0.83 (0.73-0.95) for C max and 0.88 (0.80-0.96) for AUC relative to nifedipine monotherapy. In view of the high variability of  |
| 3 | 0.855 | AMOXICILLINE |  | Autre document PDF | 55 | 2 doses) Amoxicillin- clavulanatea (90 mg/kg per day of amoxicillin, with 6.4 mg/kg per day of clavulanate in 2 divided doses) Cef |
| 4 | 0.854 | NAPROXENE |  | Autre document PDF | 10 | 87.7%] and minimal when aspirin was administered 30 minutes prior to naproxen [98.7% vs. 95.4%]. Following administration of napro |
| 5 | 0.854 | NÉFOPAM |  | Autre document PDF | 11 | Surg. 2021 Feb;30(2):250–7. doi: 10.1016/j.jse.2020.08.040. [DOI ] [PubMed] [Google Scholar ] 12. Steinmuller L, Bartlomiejczyk S, |

**Hybrid** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.030 | NIFEDIPINE |  | Autre document PDF | OCR — pagination non précisée | of 0.83 (0.73-0.95) for C max and 0.88 (0.80-0.96) for AUC relative to nifedipine monotherapy. In view of the high variability of  |
| 2 | 0.029 | RAMIPRIL |  | RCP | 21 | de néphropathie diabetique. L'étude ALTITUDE (Aliskiren Trial in Type 2 Diabetes Using Cardiovascular and Renal Disease Endpoints) |
| 3 | 0.016 | INDAPAMIDE |  | RCP | 7 | Dans le cas d’une association rationnelle, utile pour certains patients, la survenue d’une hypokaliémie ou d’une hyperkaliémie (en |
| 4 | 0.016 | NIFEDIPINE |  | Autre document PDF | OCR — pagination non précisée | absorption of metformin. Miglitol: No effect of miglitol was observed on the pharmacokinetics and pharmacodynamics of nifedipine.  |
| 5 | 0.016 | COTRIMOXAZOLE |  | RCP | 3 | déconseillée (voir rubrique 4.4) + Répaglinide Risque d’augmentation des concentrations plasmatiques du répaglinide par inhibition |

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
| 1 | 37.326 | AMLODIPINE | mibral | RCP | 4 | 4 Chez l’animal, une fibrillation ventriculaire et un collapsus cardiovasculaire létaux ont été observés en association avec une h |
| 2 | 35.268 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | alC lassificationOMS C08C C08CA01 C08CA c08 amlodipine derives de la dihydropyridine inhibiteurs calciques sélectifs a<effets vasc |
| 3 | 34.783 | AMLODIPINE | mibral | RCP | 4 | mécanisme pharmacocinétique de cette interaction n’est pas entièrement compris. Afin d’éviter une toxicité du tacrolimus, l’admini |
| 4 | 34.059 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | C08CA c08 amlodipine derives de la dihydropyridine inhibiteurs calciques sélectifs a<effets vasculaires inhibiteurs calciques syst |
| 5 | 34.003 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | DCI 9 medicament(s) enregistre(s) contenant AMLODIPINE SOUS FORME BESYLATE ## * Interactions médicamenteuses Interactions de la su |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.860 | NIFEDIPINE |  | Autre document PDF | OCR — pagination non précisée | of 0.83 (0.73-0.95) for C max and 0.88 (0.80-0.96) for AUC relative to nifedipine monotherapy. In view of the high variability of  |
| 2 | 0.858 | AMLODIPINE |  | RCP | OCR — pagination non précisée | recommandé d'éviter I'administration concomitante d'inhibiteurs calciques comme I'amlodipine chez les patients susceptibles de pré |
| 3 | 0.858 | AMOXICILLINE |  | Autre document PDF | 6 | in fewer visits coded for AOM and fewer antibiotic prescriptions written. Despite significant publicity and awareness of the 2004  |
| 4 | 0.856 | NIFEDIPINE |  | Autre document PDF | OCR — pagination non précisée | recommended that digoxin levels be monitored when initiating, adjusting and discontinuing nifedipine extended-release tablet to av |
| 5 | 0.853 | NIFEDIPINE |  | Autre document PDF | OCR — pagination non précisée | Drug Interactions Nifedipine is mainly eliminated by metabolism and is a substrate of CYP3A. Inhibitors and inducers of CYP3A can  |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.031 | AMLODIPINE |  | RCP | OCR — pagination non précisée | recommandé d'éviter I'administration concomitante d'inhibiteurs calciques comme I'amlodipine chez les patients susceptibles de pré |
| 2 | 0.027 | AMLODIPINE |  | RCP | OCR — pagination non précisée | pourront étre nécessaires. ###### +InducteursduCYP3A4 Lors de la co - administration d'inducteurs connus du CYP3A4, la concentrati |
| 3 | 0.026 | NAPROXENE |  | Autre document PDF | 7 | marked during the washout period of naproxen ( see 12.2Pharmacodynamics) . There is reason to expect that the interaction would be |
| 4 | 0.026 | AMLODIPINE |  | RCP | OCR — pagination non précisée | des doses normales.Les changements des concentrations plasmatiques d'amlodipine ne sont pas corréles avec le degre d'insuffisance  |
| 5 | 0.025 | AMLODIPINE | mibral | RCP | 3 | être plus prononcée chez le sujet âgé. Par conséquent, une surveillance clinique et un ajustement de la dose pourront être nécessa |

### Q18 - Interaction et surveillance
**Original question:** Que rapporte la source sur l’association amlodipine–rifampicine, et quelle conduite à tenir indique-t-elle ? Distingue le niveau source de l’effet décrit.
**French question after normalization:** Que rapporte la source sur l’association amlodipine–rifampicine, et quelle conduite à tenir indique-t-elle ? Distingue le niveau source de l’effet décrit.
**English translation:** amlodipine driving
**English dictionary terms:** amlodipine, amlodipine, driving, machines, drowsiness
**BM25 query:** Que rapporte la source sur l’association amlodipine–rifampicine, et quelle conduite à tenir indique-t-elle ? Distingue le niveau source de l’effet décrit. amlodipine amlodipine driving machines drowsiness
**Semantic query:** amlodipine driving amlodipine amlodipine driving machines drowsiness

**BM25** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 33.220 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | la classe ANTAGONISTES DES CANAUX CALCIQUES ##### RIFAMPICINE SUBSTANCE Association deconseillee Precaution d'emploi Aucun medicam |
| 2 | 33.023 | AMLODIPINE | mibral | Autre document PDF | OCR — pagination non précisée | toutes les spécialités qui contiennent cette substance Information, pas une prescription. Ces interactions ne remplacent pas I'avi |
| 3 | 32.737 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | la substance active avec d'autres medicaments, selon le Thesaurus de I'ANSM (France). Elles valent pour toutes les spécialités qui |
| 4 | 32.237 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | antagonistes des canaux calciques. Surveillance clinique et adaptation posologique pendant le traitement par I'inhibiteur enzymati |
| 5 | 32.098 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | substance ou une classe (ex. rifampicine) Par gravité Tri Association déconseillée Aucun medicamentacettesubstancedansla nomenclat |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.867 | AMLODIPINE |  | RCP | OCR — pagination non précisée | Angina and/or Myocardial Infarction - Rarely,patients, particularly those with severe obstructive coronary artery disease, have de |
| 2 | 0.865 | AMLODIPINE |  | Notice | OCR — pagination non précisée | Autres Desinformationsdetailleessurcemedicament sontdisponiblessurlesiteInternet deI'ANsM (France). MINISTERE DU TRAVAIL, DE LA SA |
| 3 | 0.863 | AZITHROMYCINE |  | Notice | 1 | Pregnancy Your doctor will decide if you should take this medicine during pregnancy, only after making sure that the benefits outw |
| 4 | 0.862 | AMLODIPINE |  | RCP | OCR — pagination non précisée | amlodipine has been demonstrated in a total of 15 double -b lind, placebo -c ontrolled, randomized studies involving 800 ... ####  |
| 5 | 0.862 | AMLODIPINE | mibral | RCP | 5 | conduire des véhicules et à utiliser des machines. Si les patients traités par MIBRAL présentent des sensations vertigineuses, des |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.029 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | comprim e- secable# i nteract i ons 2/5 AMLODAL 10 mg : équivalents en Algerie I DwaDZ ### DANTROLENE SUBSTANCE Aucun medicament a |
| 2 | 0.029 | AMLODIPINE | mibral | RCP | 5 | conduire des véhicules et à utiliser des machines. Si les patients traités par MIBRAL présentent des sensations vertigineuses, des |
| 3 | 0.016 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | la classe ANTAGONISTES DES CANAUX CALCIQUES ##### RIFAMPICINE SUBSTANCE Association deconseillee Precaution d'emploi Aucun medicam |
| 4 | 0.016 | AMLODIPINE |  | RCP | OCR — pagination non précisée | Angina and/or Myocardial Infarction - Rarely,patients, particularly those with severe obstructive coronary artery disease, have de |
| 5 | 0.016 | AMLODIPINE | mibral | Autre document PDF | OCR — pagination non précisée | toutes les spécialités qui contiennent cette substance Information, pas une prescription. Ces interactions ne remplacent pas I'avi |

### Q19 - Interaction avec le dantrolène IV
**Original question:** Que dit le passage sur l’association d’un antagoniste calcique avec le dantrolène administré par voie intraveineuse ? Précise à quel type de preuve le passage fait référence.
**French question after normalization:** Que dit le passage sur l’association d’un antagoniste calcique avec le dantrolène administré par voie intraveineuse ? Précise à quel type de preuve le passage fait référence.
**English translation:** method of administration
**English dictionary terms:** method of administration, route of administration
**BM25 query:** Que dit le passage sur l’association d’un antagoniste calcique avec le dantrolène administré par voie intraveineuse ? Précise à quel type de preuve le passage fait référence. method of administration route of administration
**Semantic query:** method of administration method of administration route of administration

**BM25** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 29.662 | DICLOFENAC |  | RCP | 19 | (40 nanomoles/L) peuvent être atteintes en 24 heures (16 heures) après administration de diclofénac sodique, comprimés pelliculés  |
| 2 | 28.876 | DICLOFENAC | biofenac | RCP | 22 | gastro-résistante du comprimé. Les concentrations plasmatiques maximales sont atteintes environ 2 heures après l’administration et |
| 3 | 28.814 | AMLODIPINE | mibral | Autre document PDF | OCR — pagination non précisée | /CONDUITE A TENIR Aucune conduite spécifique indiquée par la .source/RISQUES Avec le dantrolene administré par perfusion : chez I' |
| 4 | 26.772 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | substance ou une classe (ex. rifampicine) Par gravité Tri Association déconseillée Aucun medicamentacettesubstancedansla nomenclat |
| 5 | 26.684 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | gravité Tri Association déconseillée Aucun medicamentacettesubstancedansla nomenclature SUBSTANCE DANTROLENE CONDUITE A TENIR RISQ |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.851 | NÉFOPAM |  | Autre document PDF | 4 | practice, 68% (n=355) responders prescribed nefopam using more than one administration route. The oral route was chosen in 85% of  |
| 2 | 0.848 | CÉFIXIME |  | Autre document PDF | 97 | on behalf of Infectious Diseases Society of America. All rights reserved. For commercial re- use, please contact reprints@oup.com  |
| 3 | 0.839 | NÉFOPAM |  | Autre document PDF | 5 | modality of oral administration. Figure 1 illustrates nefopam prescription patterns in unit dose (A), time interval between prescr |
| 4 | 0.835 | GENTAMICINE |  | Autre document PDF | 9 | host-defense mechanisms. aminoglycosides.Insuchpatientstreatedwithgentamicin,measurementofserumconcentrationsis recommendedasabasi |
| 5 | 0.832 | AMOXICILLINE |  | Autre document PDF | 11 | In preparing for the 2004 AAP guidelines, the Agency for Healthcare Research and Quality (AHRQ) funded and conducted an exhaustive |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.016 | DICLOFENAC |  | RCP | 19 | (40 nanomoles/L) peuvent être atteintes en 24 heures (16 heures) après administration de diclofénac sodique, comprimés pelliculés  |
| 2 | 0.016 | NÉFOPAM |  | Autre document PDF | 4 | practice, 68% (n=355) responders prescribed nefopam using more than one administration route. The oral route was chosen in 85% of  |
| 3 | 0.016 | CÉFIXIME |  | Autre document PDF | 97 | on behalf of Infectious Diseases Society of America. All rights reserved. For commercial re- use, please contact reprints@oup.com  |
| 4 | 0.016 | DICLOFENAC | biofenac | RCP | 22 | gastro-résistante du comprimé. Les concentrations plasmatiques maximales sont atteintes environ 2 heures après l’administration et |
| 5 | 0.016 | AMLODIPINE | mibral | Autre document PDF | OCR — pagination non précisée | /CONDUITE A TENIR Aucune conduite spécifique indiquée par la .source/RISQUES Avec le dantrolene administré par perfusion : chez I' |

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
| 1 | 22.752 | MÉTHYLDOPA |  | RCP | 5 | conduites sur deux espèces. En clinique, l'analyse d'un nombre élevé de grossesses exposées n'a apparemment révélé aucun effet mal |
| 2 | 18.039 | DICLOFENAC |  | RCP | 19 | (40 nanomoles/L) peuvent être atteintes en 24 heures (16 heures) après administration de diclofénac sodique, comprimés pelliculés  |
| 3 | 17.998 | KETOPROFENE | koprofen | RCP | 4 | 4 Autres effets systémiques des AINS : ils sont en fonction du passage transdermique du principe actif et donc de la quantité de g |
| 4 | 16.769 | DICLOFENAC | biofenac | RCP | 22 | du groupe placebo. Dans une seconde étude clinique, d’une durée de 6 semaines menée en groupes parallèles, en double aveugle et ra |
| 5 | 16.541 | DICLOFENAC | biofenac | RCP | 22 | gastro-résistante du comprimé. Les concentrations plasmatiques maximales sont atteintes environ 2 heures après l’administration et |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.842 | NAPROXENE |  | Autre document PDF | 9 | dosing range, and monitor patients for adverse effects [see Warnings and Precautions (5.1, 5.2, 5.3, 5.6, 5.14)]. Studies indicate |
| 2 | 0.839 | CIPROFLOXACINE |  | Notice | 2 | leading to thoughts of suicide, suicide attempts, or completed suicide) (see Section 2: Warnings and precautions) - migraine, dist |
| 3 | 0.839 | CIPROFLOXACINE |  | Notice | 2 | muscle tone and cramping - inflammation of the bowel (colitis) linked to antibiotic use (can be fatal in very rare cases) (see Sec |
| 4 | 0.838 | GENTAMICINE |  | Autre document PDF | 2 | after completion of therapy. Serum concentrations of aminoglycosides should be monitored when feasible to assure adequate levels a |
| 5 | 0.838 | CÉFIXIME |  | Autre document PDF | 48 | that included IEAT in adjusted (multivariate) analysis of mortality, meaning that studies that found IEAT to be statistically insi |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.016 | MÉTHYLDOPA |  | RCP | 5 | conduites sur deux espèces. En clinique, l'analyse d'un nombre élevé de grossesses exposées n'a apparemment révélé aucun effet mal |
| 2 | 0.016 | NAPROXENE |  | Autre document PDF | 9 | dosing range, and monitor patients for adverse effects [see Warnings and Precautions (5.1, 5.2, 5.3, 5.6, 5.14)]. Studies indicate |
| 3 | 0.016 | CIPROFLOXACINE |  | Notice | 2 | leading to thoughts of suicide, suicide attempts, or completed suicide) (see Section 2: Warnings and precautions) - migraine, dist |
| 4 | 0.016 | DICLOFENAC |  | RCP | 19 | (40 nanomoles/L) peuvent être atteintes en 24 heures (16 heures) après administration de diclofénac sodique, comprimés pelliculés  |
| 5 | 0.016 | CIPROFLOXACINE |  | Notice | 2 | muscle tone and cramping - inflammation of the bowel (colitis) linked to antibiotic use (can be fatal in very rare cases) (see Sec |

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
| 1 | 22.752 | MÉTHYLDOPA |  | RCP | 5 | conduites sur deux espèces. En clinique, l'analyse d'un nombre élevé de grossesses exposées n'a apparemment révélé aucun effet mal |
| 2 | 18.039 | DICLOFENAC |  | RCP | 19 | (40 nanomoles/L) peuvent être atteintes en 24 heures (16 heures) après administration de diclofénac sodique, comprimés pelliculés  |
| 3 | 17.998 | KETOPROFENE | koprofen | RCP | 4 | 4 Autres effets systémiques des AINS : ils sont en fonction du passage transdermique du principe actif et donc de la quantité de g |
| 4 | 16.769 | DICLOFENAC | biofenac | RCP | 22 | du groupe placebo. Dans une seconde étude clinique, d’une durée de 6 semaines menée en groupes parallèles, en double aveugle et ra |
| 5 | 16.541 | DICLOFENAC | biofenac | RCP | 22 | gastro-résistante du comprimé. Les concentrations plasmatiques maximales sont atteintes environ 2 heures après l’administration et |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.849 | NIFEDIPINE |  | Autre document PDF | OCR — pagination non précisée | nifedipine. Nifedipine can increase the exposure to tacrolimus. When nifedipine is co-administered with tacrolimus the blood conce |
| 2 | 0.838 | NIFEDIPINE |  | Autre document PDF | OCR — pagination non précisée | lowered the AUC and C max of nifedipine by approximately 70%. Phenobarbital and carbamazepine are also inducers of CYP3A. Alternat |
| 3 | 0.837 | NAPROXENE |  | Autre document PDF | 9 | dosing range, and monitor patients for adverse effects [see Warnings and Precautions (5.1, 5.2, 5.3, 5.6, 5.14)]. Studies indicate |
| 4 | 0.835 | GENTAMICINE |  | Autre document PDF | 2 | after completion of therapy. Serum concentrations of aminoglycosides should be monitored when feasible to assure adequate levels a |
| 5 | 0.834 | CÉFIXIME |  | Autre document PDF | 21 | 95% CI: −0.9% to 3.6%/RR: 1.02; 95% CI: 0.99 to 1.04; moderate CoE). The TOC visit was typically 7 to 10 days after the last dose  |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.028 | NIFEDIPINE |  | Autre document PDF | OCR — pagination non précisée | lowered the AUC and C max of nifedipine by approximately 70%. Phenobarbital and carbamazepine are also inducers of CYP3A. Alternat |
| 2 | 0.016 | MÉTHYLDOPA |  | RCP | 5 | conduites sur deux espèces. En clinique, l'analyse d'un nombre élevé de grossesses exposées n'a apparemment révélé aucun effet mal |
| 3 | 0.016 | NIFEDIPINE |  | Autre document PDF | OCR — pagination non précisée | nifedipine. Nifedipine can increase the exposure to tacrolimus. When nifedipine is co-administered with tacrolimus the blood conce |
| 4 | 0.016 | DICLOFENAC |  | RCP | 19 | (40 nanomoles/L) peuvent être atteintes en 24 heures (16 heures) après administration de diclofénac sodique, comprimés pelliculés  |
| 5 | 0.016 | KETOPROFENE | koprofen | RCP | 4 | 4 Autres effets systémiques des AINS : ils sont en fonction du passage transdermique du principe actif et donc de la quantité de g |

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
| 1 | 42.792 | CLINDAMYCINE | derma-t | Autre document PDF | 5 | augmentation éventuelle de sa I'immunosuppresseur, avec risque de perte de posologie. I'activitéimmunosuppressive. Source : ANSM C |
| 2 | 42.792 | CLINDAMYCINE | derma-t | Autre document PDF | 5 | augmentation éventuelle de sa I'immunosuppresseur, avec risque de perte de posologie. I'activitéimmunosuppressive. Source : ANSM C |
| 3 | 40.536 | CLINDAMYCINE | clinaram | Autre document PDF | 5 | CLINARAM150mggelule:équivalentsenAlgerie/DwaDZ Controle plus fréquent de I'INR. Adaptation AugmentationdeI'effetdeI'antivitamineK  |
| 4 | 38.679 | CLINDAMYCINE | acnestop | Autre document PDF | 5 | CONDUITE A TENIR RISQUES Controlerenforcédesdosagessanguinsde Diminution des concentrations sanguines de tacrolimusetaugmentationé |
| 5 | 37.630 | CLINDAMYCINE | acnestop | Autre document PDF | OCR — pagination non précisée | concentrations sanguines de I'immunosuppresseur avec risque de perte de I'activité immunosuppressive./ //Source : ANSM/ /<Medicame |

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
| 1 | 0.030 | CLINDAMYCINE | CLINARAM | Nomenclature | nom commercial CLINARAM | CLINARAM est un nom commercial de la DCI clindamycine (dénomination commune internationale : clindamycine). Nomenclature pharmaceu |
| 2 | 0.029 | CLINDAMYCINE |  | RCP | 9 | BasedeDonneesPubliquedesMedicaments Corynebacterium jeikeium Enterocoques(autres que Enterococcusfaecium) Listeria Nocardiaasteroi |
| 3 | 0.028 | CLINDAMYCINE | DENACINE | Nomenclature | nom commercial DENACINE | DENACINE est un nom commercial de la DCI clindamycine (dénomination commune internationale : clindamycine). Nomenclature pharmaceu |
| 4 | 0.028 | CLINDAMYCINE | DERMA-T | Nomenclature | nom commercial DERMA-T | DERMA-T est un nom commercial de la DCI clindamycine (dénomination commune internationale : clindamycine). Nomenclature pharmaceut |
| 5 | 0.026 | CLINDAMYCINE |  | Notice | 3 | ou planifiez une grossesse, demandezconseil a votre médecin oupharmacien avant deprendrecemedicament. Ilestpreférabledenepas utili |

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
| 1 | 36.883 | GENTAMICINE | genta_80 | Autre document PDF | 4 | Tout déplier ...Chercher une substance ou une classe (ex. rifampicine) Par gravitév Tri Contre-indication 2 Aucunmedicamentacettes |
| 2 | 34.357 | GENTAMICINE | gentacine | Autre document PDF | 4 | Tout déplier ...Chercher une substance ou une classe (ex. rifampicine) Par gravitév ! Contre-indication 2 Aucunmedicamentacettesub |
| 3 | 30.018 | NAPROXENE |  | Autre document PDF | 13 | Precautions (5.11) and Use in Specific Populations (8.1)] . Avoid Concomitant Use of NSAIDs Inform patients that the concomitant u |
| 4 | 29.564 | NAPROXENE |  | Autre document PDF | 7 | Nervous System:anxiety, asthenia, confusion, nervousness, paresthesia, somnolence, tremors, convulsions, coma, hallucinations Resp |
| 5 | 28.833 | AZITHROMYCINE |  | Notice | 1 | Pregnancy Your doctor will decide if you should take this medicine during pregnancy, only after making sure that the benefits outw |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.858 | CÉFIXIME |  | Autre document PDF | 27 | 0.78; 95% CI: 0.63 to 0.95), but this finding was clearly driven by a high rate of gastrointestinal disturbances in the imipenem–c |
| 2 | 0.858 | CÉFIXIME |  | Autre document PDF | 59 | catheters) are associated with risk of having a multidrug- resistant organism. These factors may all relate to the common pathway  |
| 3 | 0.856 | CÉFIXIME |  | Autre document PDF | 9 | rate (1% or less) compared with the above 5% mortality rates reported in observational studies examining the consequences of inapp |
| 4 | 0.856 | AMOXICILLINE |  | Autre document PDF | 13 | emergency medicine, and guideline methodology. All panel members reviewed the AAP policy on conflict of interest and voluntary dis |
| 5 | 0.853 | AMOXICILLINE |  | Autre document PDF | 14 | questions that are intended to create a more actionable set of key action statements.25 BRIDGE-Wiz also incorporates the quality o |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.029 | AZITHROMYCINE |  | Notice | 1 | Pregnancy Your doctor will decide if you should take this medicine during pregnancy, only after making sure that the benefits outw |
| 2 | 0.025 | NAPROXENE |  | Autre document PDF | 7 | marked during the washout period of naproxen ( see 12.2Pharmacodynamics) . There is reason to expect that the interaction would be |
| 3 | 0.016 | CÉFIXIME |  | Autre document PDF | 27 | 0.78; 95% CI: 0.63 to 0.95), but this finding was clearly driven by a high rate of gastrointestinal disturbances in the imipenem–c |
| 4 | 0.016 | GENTAMICINE | genta_80 | Autre document PDF | 4 | Tout déplier ...Chercher une substance ou une classe (ex. rifampicine) Par gravitév Tri Contre-indication 2 Aucunmedicamentacettes |
| 5 | 0.016 | CÉFIXIME |  | Autre document PDF | 59 | catheters) are associated with risk of having a multidrug- resistant organism. These factors may all relate to the common pathway  |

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
| 1 | 21.016 | GENTAMICINE | genta_80 | Autre document PDF | 5 | GENTA 80 40 mg/ml(80mg/2ml) :équivalents/ DwaDZ A prendre en compte Contre-indication CLASSE AUTRESAMINOSIDES CONDUITE A TENIR RIS |
| 2 | 21.016 | GENTAMICINE | genta_80 | Autre document PDF | 5 | GENTA 80 40 mg/ml(80mg/2ml) :équivalents/ DwaDZ A prendre en compte Contre-indication CLASSE AUTRESAMINOSIDES CONDUITE A TENIR RIS |
| 3 | 18.447 | GENTAMICINE | s_genta | Autre document PDF | 5 | S-GENTA 10 mg/ml : équivalents en Algerie/DwaDZ Aucune conduite spécifique indiquée par la Risque de potentialisation de la toxici |
| 4 | 18.447 | GENTAMICINE | s_genta | Autre document PDF | 5 | S-GENTA 10 mg/ml : équivalents en Algerie/DwaDZ Aucune conduite spécifique indiquée par la Risque de potentialisation de la toxici |
| 5 | 16.054 | GENTAMICINE | genta_80 | RCP | 6 | BasedeDonneesPubliquedesMedicaments ·Cirrhose de grades B et C selon la classification de Child-Pugh, · Myasthénie, d'injection, · |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.873 | CÉFIXIME |  | Autre document PDF | 30 | −0.1%, 95% CI: −0.1% to 0%/adjusted RR: 0.98; 95% CI: 0.97 to 1.00 and RD: 1.3%; 95% CI: −5.4% to 14.4%/OR: 1.14, 95% CI: 0.46 to  |
| 2 | 0.868 | CÉFIXIME |  | Autre document PDF | 31 | of the UTI guidelines on cystitis and pyelonephritis recommended a single dose of aminoglycoside or ceftriaxone at the initiation  |
| 3 | 0.867 | CÉFIXIME |  | Autre document PDF | 28 | emerge during treatment despite optimized (ie, once-daily) dosing. With rising rates of antimicrobial resistance, aminoglycosides  |
| 4 | 0.867 | CÉFIXIME |  | Autre document PDF | 28 | compared systemically administered aminoglycosides as a single drug (monotherapy) versus another systemically administered single  |
| 5 | 0.866 | CÉFIXIME |  | Autre document PDF | 29 | in which aminoglycoside resistance frequently went unreported) suggested similar performance of aminoglycosides versus comparators |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.016 | CÉFIXIME |  | Autre document PDF | 30 | −0.1%, 95% CI: −0.1% to 0%/adjusted RR: 0.98; 95% CI: 0.97 to 1.00 and RD: 1.3%; 95% CI: −5.4% to 14.4%/OR: 1.14, 95% CI: 0.46 to  |
| 2 | 0.016 | GENTAMICINE | genta_80 | Autre document PDF | 5 | GENTA 80 40 mg/ml(80mg/2ml) :équivalents/ DwaDZ A prendre en compte Contre-indication CLASSE AUTRESAMINOSIDES CONDUITE A TENIR RIS |
| 3 | 0.016 | CÉFIXIME |  | Autre document PDF | 31 | of the UTI guidelines on cystitis and pyelonephritis recommended a single dose of aminoglycoside or ceftriaxone at the initiation  |
| 4 | 0.016 | GENTAMICINE | genta_80 | Autre document PDF | 5 | GENTA 80 40 mg/ml(80mg/2ml) :équivalents/ DwaDZ A prendre en compte Contre-indication CLASSE AUTRESAMINOSIDES CONDUITE A TENIR RIS |
| 5 | 0.016 | CÉFIXIME |  | Autre document PDF | 28 | emerge during treatment despite optimized (ie, once-daily) dosing. With rising rates of antimicrobial resistance, aminoglycosides  |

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
| 1 | 30.018 | NAPROXENE |  | Autre document PDF | 13 | Precautions (5.11) and Use in Specific Populations (8.1)] . Avoid Concomitant Use of NSAIDs Inform patients that the concomitant u |
| 2 | 29.564 | NAPROXENE |  | Autre document PDF | 7 | Nervous System:anxiety, asthenia, confusion, nervousness, paresthesia, somnolence, tremors, convulsions, coma, hallucinations Resp |
| 3 | 28.672 | NAPROXENE |  | Autre document PDF | 7 | epidemiological studies showed that concomitant use of drugs that interfere with serotonin reuptake and an NSAID may potentiate th |
| 4 | 28.159 | NAPROXENE |  | Autre document PDF | 8 | Sucralfate Clinical Impact: Concomitant administration of some antacids (magnesium oxide or aluminum hydroxide) and sucralfate can |
| 5 | 27.773 | NAPROXENE |  | Autre document PDF | 7 | increased 15%, and the renal clearance decreased by approximately 20%. This effect has been attributed to NSAID inhibition of rena |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.879 | NÉFOPAM |  | Autre document PDF | 11 | [PMC free article] [PubMed] [Google Scholar ] 18. Aubrun F. Clinicaltrials.gov. Post-operative Analgesic Effect of Oral Nefopam: a |
| 2 | 0.878 | NAPROXENE |  | Autre document PDF | 7 | marked during the washout period of naproxen ( see 12.2Pharmacodynamics) . There is reason to expect that the interaction would be |
| 3 | 0.870 | AMOXICILLINE |  | Autre document PDF | 5 | to level of evidence and benefit-harm relationship. Three of the recommendations—diagnostic criteria, observation, and choice of a |
| 4 | 0.869 | NAPROXENE |  | Autre document PDF | 7 | epidemiological studies showed that concomitant use of drugs that interfere with serotonin reuptake and an NSAID may potentiate th |
| 5 | 0.867 | CÉFIXIME |  | Autre document PDF | 11 | Antibiotics’ effectiveness in these trials related to the prevalence of resistance among uropathogens to each of the 2 study drugs |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.031 | NAPROXENE |  | Autre document PDF | 7 | epidemiological studies showed that concomitant use of drugs that interfere with serotonin reuptake and an NSAID may potentiate th |
| 2 | 0.031 | NAPROXENE |  | Autre document PDF | 7 | marked during the washout period of naproxen ( see 12.2Pharmacodynamics) . There is reason to expect that the interaction would be |
| 3 | 0.029 | NAPROXENE |  | Autre document PDF | 13 | Precautions (5.11) and Use in Specific Populations (8.1)] . Avoid Concomitant Use of NSAIDs Inform patients that the concomitant u |
| 4 | 0.027 | NAPROXENE |  | Autre document PDF | 7 | function. NSAIDs and Salicylates Clinical Impact: Concomitant use of naproxen with other NSAIDs or salicylates (e.g., diflunisal,  |
| 5 | 0.026 | NAPROXENE |  | Autre document PDF | 7 | increased 15%, and the renal clearance decreased by approximately 20%. This effect has been attributed to NSAID inhibition of rena |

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
| 1 | 52.978 | SPIRONOLACTONE |  | RCP | 6 | entraîner une hyperkaliémie cliniquement significative. Associations contre-indiquées + Autres diurétiques épargneurs de potassium |
| 2 | 48.084 | SPIRONOLACTONE |  | Notice | 4 | · médicaments de la même famille que la spironolactone (diurétiques épargneurs de potassium : tels que l’amiloride, le canrénoate  |
| 3 | 47.144 | SPIRONOLACTONE |  | Notice | 2 | 1. QU’EST-CE QUE ALDACTONE 75 mg, comprimé sécable ET DANS QUELS CAS EST-IL UTILISE ? Classe pharmacothérapeutique : Diurétiques é |
| 4 | 46.356 | LOSARTAN |  | Autre document PDF | 7 | a été observé dans une étude clinique que le fluconazole (un inhibiteur du CYP2C9) diminue l'exposition au métabolite actif d'envi |
| 5 | 45.641 | SPIRONOLACTONE |  | Notice | 2 | fonctionnent mal (insuffisance rénale sévère ou aiguë, insuffisance rénale modérée chez l’enfant), · si votre foie fonctionne mal  |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.902 | SPIRONOLACTONE |  | RCP | 7 | une quantité de potassium > à 1 mmol/prise, hyperkaliémie potentiellement létale, notamment chez l'insuffisant rénal (addition des |
| 2 | 0.900 | SPIRONOLACTONE |  | RCP | 6 | c’est-à-dire qu’il est essentiellement « sans sodium ». 4.5. Interactions avec d'autres médicaments et autres formes d'interaction |
| 3 | 0.897 | SPIRONOLACTONE |  | RCP | 6 | sels de potassium, tandis que l’association d’un IEC et d’un AINS, par exemple, est à moindre risque dès l’instant que sont mises  |
| 4 | 0.897 | SPIRONOLACTONE |  | RCP | 4 | de plusieurs médicaments bloquant le système rénine-angiotensine- aldostérone, il faut évaluer soigneusement le rapport bénéfice/r |
| 5 | 0.895 | SPIRONOLACTONE |  | RCP | 13 | indésirables suspectés après autorisation du médicament est importante. Elle permet une surveillance continue du rapport bénéfice/ |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.031 | SPIRONOLACTONE |  | RCP | 6 | sels de potassium, tandis que l’association d’un IEC et d’un AINS, par exemple, est à moindre risque dès l’instant que sont mises  |
| 2 | 0.031 | SPIRONOLACTONE |  | RCP | 6 | c’est-à-dire qu’il est essentiellement « sans sodium ». 4.5. Interactions avec d'autres médicaments et autres formes d'interaction |
| 3 | 0.030 | SPIRONOLACTONE |  | RCP | 6 | entraîner une hyperkaliémie cliniquement significative. Associations contre-indiquées + Autres diurétiques épargneurs de potassium |
| 4 | 0.030 | LOSARTAN |  | Autre document PDF | 4 | qu'ils soient diabétiques ou non. Dans une étude clinique menée chez des patients diabétiques de type 2 présentant une néphropathi |
| 5 | 0.029 | SPIRONOLACTONE |  | RCP | 13 | indésirables suspectés après autorisation du médicament est importante. Elle permet une surveillance continue du rapport bénéfice/ |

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
| 1 | 41.350 | LOSARTAN |  | Autre document PDF | 8 | contient des composants qui inhibent les enzymes CYP450 et peuvent diminuer la concentration du métabolite actif du losartan, ce q |
| 2 | 32.276 | NAPROXENE |  | Autre document PDF | 7 | Nervous System:anxiety, asthenia, confusion, nervousness, paresthesia, somnolence, tremors, convulsions, coma, hallucinations Resp |
| 3 | 32.144 | NAPROXENE |  | Autre document PDF | 13 | Precautions (5.11) and Use in Specific Populations (8.1)] . Avoid Concomitant Use of NSAIDs Inform patients that the concomitant u |
| 4 | 31.829 | NAPROXENE |  | Autre document PDF | 7 | epidemiological studies showed that concomitant use of drugs that interfere with serotonin reuptake and an NSAID may potentiate th |
| 5 | 31.605 | LOSARTAN |  | Autre document PDF | 7 | au galactose, un déficit en lactase de Lapp ou un syndrome de malabsorption du glucose ou du galactose (maladies héréditaires rare |

**Semantic** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.853 | NAPROXENE |  | Autre document PDF | 7 | marked during the washout period of naproxen ( see 12.2Pharmacodynamics) . There is reason to expect that the interaction would be |
| 2 | 0.850 | CÉFIXIME |  | Autre document PDF | 11 | Antibiotics’ effectiveness in these trials related to the prevalence of resistance among uropathogens to each of the 2 study drugs |
| 3 | 0.849 | CÉFIXIME |  | Autre document PDF | 18 | rates of clinical cure with FQs are likely explained by the much higher resistance rates to FQs versus the new drugs among the iso |
| 4 | 0.849 | NIFEDIPINE |  | Autre document PDF | OCR — pagination non précisée | no effect on irbesartan pharmacokinetics. Candesartan: No significant drug interaction has been reported in studies with candesart |
| 5 | 0.848 | NAPROXENE |  | Autre document PDF | 10 | in peripheral tissues. 12.2 Pharmacodynamics In a healthy volunteer study, 10 days of concomitant administration of naproxen 220 m |

**Hybrid** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.030 | NAPROXENE |  | Autre document PDF | 7 | epidemiological studies showed that concomitant use of drugs that interfere with serotonin reuptake and an NSAID may potentiate th |
| 2 | 0.030 | NAPROXENE |  | Autre document PDF | 7 | marked during the washout period of naproxen ( see 12.2Pharmacodynamics) . There is reason to expect that the interaction would be |
| 3 | 0.024 | NIFEDIPINE |  | Autre document PDF | OCR — pagination non précisée | Drug Interactions Nifedipine is mainly eliminated by metabolism and is a substrate of CYP3A. Inhibitors and inducers of CYP3A can  |
| 4 | 0.016 | LOSARTAN |  | Autre document PDF | 8 | contient des composants qui inhibent les enzymes CYP450 et peuvent diminuer la concentration du métabolite actif du losartan, ce q |
| 5 | 0.016 | CÉFIXIME |  | Autre document PDF | 11 | Antibiotics’ effectiveness in these trials related to the prevalence of resistance among uropathogens to each of the 2 study drugs |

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
| 1 | 53.293 | LOSARTAN | COZZAR | Nomenclature | nom commercial COZZAR | COZZAR est un nom commercial de la DCI losartan (dénomination commune internationale : losartan). Nomenclature pharmaceutique algé |
| 2 | 50.341 | LOSARTAN POTASSIUM | COZZAR / COZAAR | Nomenclature | nom commercial COZZAR / COZAAR | COZZAR / COZAAR est un nom commercial de la DCI Losartan potassium (dénomination commune internationale : Losartan potassium). Nom |
| 3 | 38.664 | LOSARTAN |  | Nomenclature | DCI losartan | Nomenclature pharmaceutique algérienne — DCI losartan (code ATC C09CA01, classe Antihypertenseurs). Liste des formes pharmaceutiqu |
| 4 | 37.523 | LOSARTAN POTASSIUM |  | Nomenclature | DCI Losartan potassium | Nomenclature pharmaceutique algérienne — DCI Losartan potassium (code ATC , classe ). Liste des formes pharmaceutiques, dosages et |
| 5 | 35.242 | LOSARTAN | cozzar | Autre document PDF | 1 | COZZAR50mg:équivalentsenAlgerie/DwaDZ DwaDZ — DCI-DENOMINATIONCOMMUNEINTERNATIONALE Medicament actif LOSARTANPOTASSIQUE COZZAR 50  |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.890 | LOSARTAN | LAZARTAN | Nomenclature | nom commercial LAZARTAN | LAZARTAN est un nom commercial de la DCI losartan (dénomination commune internationale : losartan). Nomenclature pharmaceutique al |
| 2 | 0.889 | LOSARTAN | LOZARTAN GEO | Nomenclature | nom commercial LOZARTAN GEO | LOZARTAN GEO est un nom commercial de la DCI losartan (dénomination commune internationale : losartan). Nomenclature pharmaceutiqu |
| 3 | 0.882 | LOSARTAN |  | Autre document PDF | 2 | Posologie Les comprimés de losartan doivent être avalés avec un verre d'eau. LAZARTAN ® peut être pris au cours ou en dehors des r |
| 4 | 0.879 | LOSARTAN |  | Notice | 2 | BasedeDonnéesPubliquedesMedicaments 1.QU'EST-CEQUELOSARTANACCORD10Omg,comprimepelliculéET DANSQUELSCASEST-ILUTILISE? Le losartan ( |
| 5 | 0.878 | LOSARTAN |  | Autre document PDF | 1 | BasedeDonneesPubliquedesMedicaments MINISTERE DUTRAVAIL,DELASANTE, DESSOLIDARITES BasedeDonneesPubliquedesMedicaments ETDESFAMILLE |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.031 | LOSARTAN | LOZARTAN GEO | Nomenclature | nom commercial LOZARTAN GEO | LOZARTAN GEO est un nom commercial de la DCI losartan (dénomination commune internationale : losartan). Nomenclature pharmaceutiqu |
| 2 | 0.031 | LOSARTAN |  | Nomenclature | DCI losartan | Nomenclature pharmaceutique algérienne — DCI losartan (code ATC C09CA01, classe Antihypertenseurs). Liste des formes pharmaceutiqu |
| 3 | 0.030 | LOSARTAN | LAZARTAN | Nomenclature | nom commercial LAZARTAN | LAZARTAN est un nom commercial de la DCI losartan (dénomination commune internationale : losartan). Nomenclature pharmaceutique al |
| 4 | 0.029 | LOSARTAN | COZZAR | Nomenclature | nom commercial COZZAR | COZZAR est un nom commercial de la DCI losartan (dénomination commune internationale : losartan). Nomenclature pharmaceutique algé |
| 5 | 0.028 | LOSARTAN | HYSARTAN | Nomenclature | nom commercial HYSARTAN | HYSARTAN est un nom commercial de la DCI losartan (dénomination commune internationale : losartan). Nomenclature pharmaceutique al |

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
| 1 | 47.510 | CLINDAMYCINE | ACNESTOP | Nomenclature | nom commercial ACNESTOP | ACNESTOP est un nom commercial de la DCI clindamycine (dénomination commune internationale : clindamycine). Nomenclature pharmaceu |
| 2 | 38.174 | CLINDAMYCINE | acnestop | Autre document PDF | OCR — pagination non précisée | ; la substance du médicament est rapprochée automatiquement du thésaurus. Une erreur ? Ecrive <u>z-</u> <u>nous</u> 5/7 https : // |
| 3 | 37.195 | CLINDAMYCINE | acnestop | Autre document PDF | 2 | ACNESTOP1%(10mg/ml):équivalentsenAlgerie/DwaDZ IDENTIFICATION REPERES CLINDAMYCINE DCI (Substance PPA PHOSPHATE EXPRIME active) Pr |
| 4 | 35.142 | CLINDAMYCINE | acnestop | Autre document PDF | 6 | ACNESTOP 1%(10 mg/ml):équivalents enAlgerie/DwaDZ Questions fréquentes ?Quelle est la substance active de ACNESTOP 1% (1oMG/ML) La |
| 5 | 33.985 | CLINDAMYCINE | acnestop | Autre document PDF | OCR — pagination non précisée | :/ /ww w. /me di cament/enre gi strement/1821/acnesto p-1- 10mg - m l- gel -d erm i que#mem e- dc i 1/7 ACNESTOP 1%(10 mg/ml) : éq |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.907 | AMOXICILLINE |  | Autre document PDF | 55 | 2 doses) Amoxicillin- clavulanatea (90 mg/kg per day of amoxicillin, with 6.4 mg/kg per day of clavulanate in 2 divided doses) Cef |
| 2 | 0.895 | CLINDAMYCINE |  | Autre document PDF | 2 | BasedeDonneesPubliquedesMedicaments clindamycine base → 600 mg sous forme de : phosphate de clindamycine Presentations ↑ > 5 ampou |
| 3 | 0.895 | CLINDAMYCINE |  | RCP | 9 | BasedeDonneesPubliquedesMedicaments Corynebacterium jeikeium Enterocoques(autres que Enterococcusfaecium) Listeria Nocardiaasteroi |
| 4 | 0.891 | CLINDAMYCINE |  | RCP | 9 | éventuel état pathologique. Le tableau suivant illustreles pics de concentration atteints chezle sujetsain,apres administration pa |
| 5 | 0.888 | CLINDAMYCINE |  | Autre document PDF | 3 | BasedeDonneesPubliquedesMedicaments Valeur deI'ASMR Avis Motif deI'évaluation Resume de I'avis Absenced'ameliorationdu service med |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.029 | CLINDAMYCINE | acnestop | Autre document PDF | 2 | ACNESTOP1%(10mg/ml):équivalentsenAlgerie/DwaDZ IDENTIFICATION REPERES CLINDAMYCINE DCI (Substance PPA PHOSPHATE EXPRIME active) Pr |
| 2 | 0.028 | CLINDAMYCINE |  | Nomenclature | DCI clindamycine | Nomenclature pharmaceutique algérienne — DCI clindamycine (code ATC J01FF01, classe Antibiotiques). Liste des formes pharmaceutiqu |
| 3 | 0.026 | CLINDAMYCINE | acnestop | Autre document PDF | 4 | ACNESTOP1%(10mg/ml):équivalents enAlgerie/DwaDZ anti-infectieuxpourle préparations anti-acneiques a préparations anti-acnéiques pr |
| 4 | 0.016 | AMOXICILLINE |  | Autre document PDF | 55 | 2 doses) Amoxicillin- clavulanatea (90 mg/kg per day of amoxicillin, with 6.4 mg/kg per day of clavulanate in 2 divided doses) Cef |
| 5 | 0.016 | CLINDAMYCINE | ACNESTOP | Nomenclature | nom commercial ACNESTOP | ACNESTOP est un nom commercial de la DCI clindamycine (dénomination commune internationale : clindamycine). Nomenclature pharmaceu |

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
| 1 | 19.911 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | C08CA c08 amlodipine derives de la dihydropyridine inhibiteurs calciques sélectifs a<effets vasculaires inhibiteurs calciques syst |
| 2 | 19.797 | SPIRONOLACTONE |  | Notice | 5 | fonction du poids de l’enfant. Le comprimé peut être divisé en doses égales. Utilisation chez les adultes La dose recommandée vari |
| 3 | 19.677 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | alC lassificationOMS C08C C08CA01 C08CA c08 amlodipine derives de la dihydropyridine inhibiteurs calciques sélectifs a<effets vasc |
| 4 | 19.567 | IBUPROFENE | gelfen | RCP | 2 | autres formes d’interactions En raison du faible passage systémique lors d'un usage normal du gel, les interactions médicamenteuse |
| 5 | 19.218 | IBUPROFENE | gelfen | RCP | 2 | réservé à l'adulte (plus de 15 ans). • Ne pas appliquer sur les muqueuses, ni sur les yeux. • L'apparition d'une réaction cutanée  |

**Semantic** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.847 | NÉFOPAM |  | Autre document PDF | 3 | from the Ethical approval committee of our institution (Hospices Civils de Lyon); as no patients were involved, no written consent |
| 2 | 0.843 | AMOXICILLINE |  | Autre document PDF | 5 | to level of evidence and benefit-harm relationship. Three of the recommendations—diagnostic criteria, observation, and choice of a |
| 3 | 0.839 | AMOXICILLINE |  | Autre document PDF | 107 | Arch Otolaryngol Head Neck Surg. 2000;126(5):585–592[PubMed] Google Scholar Crossref r privacy policy. Accept cs / American Academ |
| 4 | 0.838 | NÉFOPAM |  | Autre document PDF | 3 | and it was available to responders between January 2019 and March 2019. The questionnaire was sent via professional e-mail to all  |
| 5 | 0.838 | AMOXICILLINE |  | Autre document PDF | 13 | measures. Some of the data for analysis were abstracted by a biostatistician and checked by a physician reviewer. A sequential res |

**Hybrid** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.016 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | C08CA c08 amlodipine derives de la dihydropyridine inhibiteurs calciques sélectifs a<effets vasculaires inhibiteurs calciques syst |
| 2 | 0.016 | NÉFOPAM |  | Autre document PDF | 3 | from the Ethical approval committee of our institution (Hospices Civils de Lyon); as no patients were involved, no written consent |
| 3 | 0.016 | AMOXICILLINE |  | Autre document PDF | 5 | to level of evidence and benefit-harm relationship. Three of the recommendations—diagnostic criteria, observation, and choice of a |
| 4 | 0.016 | SPIRONOLACTONE |  | Notice | 5 | fonction du poids de l’enfant. Le comprimé peut être divisé en doses égales. Utilisation chez les adultes La dose recommandée vari |
| 5 | 0.016 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | alC lassificationOMS C08C C08CA01 C08CA c08 amlodipine derives de la dihydropyridine inhibiteurs calciques sélectifs a<effets vasc |
