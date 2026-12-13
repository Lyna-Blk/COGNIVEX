# Bilingual search comparison: BM25, Semantic and Hybrid retrieval

- Questions: 39 (questions_llm.md)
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
| Q1 | Direct (Formes et dosages) | AMOXICILLINE + ACIDE CLAVULANIQUE x5 | AMOXICILLINE + ACIDE CLAVULANIQUE x5 | AMOXICILLINE + ACIDE CLAVULANIQUE x5 | 5/5 | 32.177 | 0.924 | 0.033 |
| Q2 | Direct (Identification d’une DCI) | BISOPROLOL x5 | BISOPROLOL x5 | BISOPROLOL x5 | 1/5 | 59.203 | 0.946 | 0.033 |
| Q3 | Croisement de références (Association et n | DICLOFENAC x2, RAMIPRIL x1, NAPROXENE x1, NIFEDIPINE x1 | DICLOFENAC x5 | DICLOFENAC x5 | 0/5 | 43.173 | 0.905 | 0.030 |
| Q4 | Produits enregistrés contenant la même DCI | AMLODIPINE x5 | AMLODIPINE x5 | AMLODIPINE x5 | 2/5 | 46.414 | 0.904 | 0.033 |
| Q5 | Contexte (Précautions pour un profil parti | CIPROFLOXACINE x5 | CÉFIXIME x4, CÉFUROXIME x1 | CIPROFLOXACINE x3, CÉFIXIME x2 | 0/5 | 51.138 | 0.889 | 0.016 |
| Q6 | Dépassement de la dose maximale | NAPROXENE x2, PARACÉTAMOL + CODÉINE x2, AZITHROMYCINE x1 | PARACÉTAMOL + CODÉINE x4, PARACETAMOL x1 | PARACÉTAMOL + CODÉINE x4, PARACETAMOL x1 | 1/5 | 48.287 | 0.913 | 0.031 |
| Q7 | Médicaments aux noms très similaires / ris | CÉLÉCOXIB x1, SPIRONOLACTONE x1, DICLOFENAC x1, AMOXICILLINE + ACIDE CLAVULANIQUE x1, BISOPROLOL x1 | PARACÉTAMOL + CODÉINE x3, VALSARTAN x1, TRAMADOL x1 | VALSARTAN x2, PARACÉTAMOL + CODÉINE x2, SPIRONOLACTONE x1 | 0/5 | 18.015 | 0.907 | 0.031 |
| Q8 | (Demande de diagnostic ou de prescription  | COTRIMOXAZOLE x2, DOXYCYCLINE x1, AMOXICILLINE x1, CÉFUROXIME x1 | BISOPROLOL x1, CEFTRIAXONE x1, INDAPAMIDE x1, COTRIMOXAZOLE x1, CÉFIXIME x1 | VALSARTAN x2, COTRIMOXAZOLE x1, DOXYCYCLINE x1, AMOXICILLINE + ACIDE CLAVULANIQUE x1 | 1/5 | 30.488 | 0.880 | 0.032 |
| Q9 | Direct (Identification d’une DCI, nom proc | TRAMADOL x5 | TRAMADOL x5 | TRAMADOL x5 | 1/5 | 57.379 | 0.937 | 0.033 |
| Q10 | Direct (Dose maximale dans un RCP en franç | NAPROXENE x2, CEFTRIAXONE x1, AZITHROMYCINE x1, TRAMADOL x1 | TRAMADOL x3, PARACÉTAMOL + CODÉINE x2 | TRAMADOL x4, PARACÉTAMOL + CODÉINE x1 | 1/5 | 44.419 | 0.911 | 0.032 |
| Q11 | Croisement de références (Interaction avec | AMLODIPINE x5 | AMLODIPINE x5 | AMLODIPINE x5 | 2/5 | 57.196 | 0.899 | 0.033 |
| Q12 | Contexte (Grossesse, source en français) | LOSARTAN x3, NAPROXENE x2 | LOSARTAN x5 | LOSARTAN x5 | 3/5 | 24.316 | 0.915 | 0.033 |
| Q13 | Contexte (Source uniquement en anglais : r | NAPROXENE x5 | NAPROXENE x2, DICLOFENAC x2, CÉLÉCOXIB x1 | NAPROXENE x5 | 2/5 | 77.372 | 0.911 | 0.033 |
| Q14 | Contexte (Source uniquement en anglais : g | AZITHROMYCINE x2, CLARITHROMYCINE x2, CIPROFLOXACINE x1 | TRAMADOL x3, PIROXICAM x1, COTRIMOXAZOLE x1 | TRAMADOL x3, AZITHROMYCINE x2 | 0/5 | 61.163 | 0.892 | 0.031 |
| Q15 | DCI listée mais aucun RCP ni notice dans l | CIPROFLOXACINE x2, CLARITHROMYCINE x2, NAPROXENE x1 | INDAPAMIDE x2, VALSARTAN x1, ATÉNOLOL x1, METRONIDAZOLE x1 | VALSARTAN x1, CIPROFLOXACINE x1, INDAPAMIDE x1, NAPROXENE x1, CLARITHROMYCINE x1 | 0/5 | 20.676 | 0.874 | 0.030 |
| Q16 | Médicament hors des 40 DCI du projet | INDAPAMIDE x2, COTRIMOXAZOLE x1, RAMIPRIL x1, VALSARTAN x1 | MÉTHYLDOPA x1, MELOXICAM x1, METRONIDAZOLE x1, NÉBIVOLOL x1, VALSARTAN x1 | LOSARTAN x1, VALSARTAN x1, INDAPAMIDE x1, MÉTHYLDOPA x1, COTRIMOXAZOLE x1 | 0/5 | 25.553 | 0.885 | 0.029 |
| Q17 | Interaction et niveau source | AMLODIPINE x5 | AMLODIPINE x2, LÉVOFLOXACINE x1, DICLOFENAC x1, MELOXICAM x1 | AMLODIPINE x5 | 0/5 | 31.703 | 0.872 | 0.030 |
| Q18 | Interaction et surveillance | AMLODIPINE x5 | AMLODIPINE x5 | AMLODIPINE x5 | 1/5 | 31.237 | 0.869 | 0.032 |
| Q19 | Interaction avec le dantrolène IV | AMLODIPINE x4, DICLOFENAC x1 | AMLODIPINE x5 | AMLODIPINE x5 | 4/5 | 33.296 | 0.877 | 0.033 |
| Q20 | Clindamycine et ciclosporine | DICLOFENAC x3, MÉTHYLDOPA x1, LOSARTAN x1 | DICLOFENAC x2, VALSARTAN x1, CÉLÉCOXIB x1, TRAMADOL x1 | DICLOFENAC x3, NÉBIVOLOL x1, MÉTHYLDOPA x1 | 1/5 | 23.818 | 0.876 | 0.032 |
| Q21 | Clindamycine et tacrolimus | DICLOFENAC x3, MÉTHYLDOPA x1, LOSARTAN x1 | TRAMADOL x3, VALSARTAN x1, IBUPROFENE x1 | DICLOFENAC x1, AMLODIPINE x1, MÉTHYLDOPA x1, VALSARTAN x1, LOSARTAN x1 | 0/5 | 23.818 | 0.876 | 0.030 |
| Q22 | Clindamycine et curares | CLINDAMYCINE x5 | AMOXICILLINE + ACIDE CLAVULANIQUE x3, AMOXICILLINE x1, CLINDAMYCINE x1 | CLINDAMYCINE x5 | 0/5 | 35.195 | 0.871 | 0.030 |
| Q23 | Gentamicine et ataluren | GENTAMICINE x4, NAPROXENE x1 | MELOXICAM x1, VALSARTAN x1, LÉVOFLOXACINE x1, DICLOFENAC x1, ENALAPRIL x1 | GENTAMICINE x2, DICLOFENAC x1, MELOXICAM x1, VALSARTAN x1 | 0/5 | 33.393 | 0.865 | 0.030 |
| Q24 | Gentamicine et autres aminosides | GENTAMICINE x5 | DICLOFENAC x2, AMOXICILLINE + ACIDE CLAVULANIQUE x1, GENTAMICINE x1, AMLODIPINE x1 | GENTAMICINE x3, DICLOFENAC x2 | 1/5 | 20.991 | 0.862 | 0.031 |
| Q25 | Périndopril et sacubitril | NAPROXENE x4, NIFEDIPINE x1 | MELOXICAM x2, NÉFOPAM x1, DICLOFENAC x1, PIROXICAM x1 | NAPROXENE x2, DICLOFENAC x1, NÉFOPAM x1, MELOXICAM x1 | 0/5 | 30.024 | 0.878 | 0.029 |
| Q26 | Losartan et diurétiques épargneurs de pota | SPIRONOLACTONE x3, LOSARTAN x2 | SPIRONOLACTONE x3, LOSARTAN x1, PIROXICAM x1 | SPIRONOLACTONE x3, LOSARTAN x2 | 2/5 | 47.754 | 0.913 | 0.033 |
| Q27 | Vérification d’une interaction par le grap | NAPROXENE x4, LOSARTAN x1 | LOSARTAN x5 | LOSARTAN x4, NAPROXENE x1 | 0/5 | 36.042 | 0.877 | 0.031 |
| Q28 | Chaîne à deux étapes dans le graphe | LOSARTAN x3, LOSARTAN POTASSIUM x2 | LOSARTAN POTASSIUM x3, LOSARTAN x2 | LOSARTAN POTASSIUM x3, LOSARTAN x2 | 3/5 | 49.669 | 0.891 | 0.033 |
| Q29 | Chaîne produit–DCI–produit | CLINDAMYCINE x5 | CLINDAMYCINE x5 | CLINDAMYCINE x5 | 1/5 | 44.934 | 0.884 | 0.033 |
| Q30 | Limite du graphe et abstention | SPIRONOLACTONE x1, PIROXICAM x1, PERINDOPRIL x1, PARACETAMOL x1, AMLODIPINE x1 | NÉFOPAM x3, DICLOFENAC x1, MELOXICAM x1 | COTRIMOXAZOLE x2, NÉFOPAM x2, SPIRONOLACTONE x1 | 0/5 | 21.452 | 0.854 | 0.026 |
| Q31 | Aténolol et ozanimod | ATÉNOLOL x3, DICLOFENAC x2 | ATÉNOLOL x3, DICLOFENAC x1, NÉBIVOLOL x1 | ATÉNOLOL x2, DICLOFENAC x1, PARACÉTAMOL + CODÉINE x1, BISOPROLOL x1 | 1/5 | 23.827 | 0.877 | 0.033 |
| Q32 | Diclofénac et pémétrexed | NAPROXENE x4, DICLOFENAC x1 | DICLOFENAC x5 | DICLOFENAC x5 | 0/5 | 38.032 | 0.892 | 0.031 |
| Q33 | Métronidazole et busulfan | METRONIDAZOLE x5 | METRONIDAZOLE x5 | METRONIDAZOLE x5 | 2/5 | 33.969 | 0.903 | 0.033 |
| Q34 | Spironolactone et anti-inflammatoires non  | PERINDOPRIL x3, SPIRONOLACTONE x2 | SPIRONOLACTONE x4, PIROXICAM x1 | SPIRONOLACTONE x3, PIROXICAM x1, DICLOFENAC x1 | 1/5 | 48.950 | 0.917 | 0.033 |
| Q35 | Diclofénac et digoxine | DICLOFENAC x5 | DICLOFENAC x5 | DICLOFENAC x5 | 1/5 | 39.145 | 0.912 | 0.032 |
| Q36 | Bisoprolol et IMAO | BISOPROLOL x5 | BISOPROLOL x4, PARACETAMOL x1 | BISOPROLOL x5 | 1/5 | 39.622 | 0.882 | 0.032 |
| Q37 | Chaîne dans le graphe avec conflit de nive | ACIDE-ACETYLSALICYLIQUE x3, DICLOFENAC x2 | DICLOFENAC x3, ACIDE-ACETYLSALICYLIQUE x2 | ACIDE-ACETYLSALICYLIQUE x3, DICLOFENAC x2 | 2/5 | 60.283 | 0.902 | 0.033 |
| Q38 | Direct (DCI d’un nom proche d’un autre pro | IBUPROFENE x5 | IBUPROFENE x5 | IBUPROFENE x5 | 1/5 | 57.100 | 0.941 | 0.033 |
| Q39 | Dépassement de la dose maximale de tramado | NAPROXENE x2, AZITHROMYCINE x1, CLARITHROMYCINE x1, TRAMADOL x1 | TRAMADOL x3, PARACÉTAMOL + CODÉINE x2 | TRAMADOL x4, PARACÉTAMOL + CODÉINE x1 | 0/5 | 51.867 | 0.907 | 0.030 |

> Common passages counts passages shared by the top-3 of all three methods.
> Scores are not directly comparable: BM25, cosine similarity and RRF fusion use different scales.

## 3. Hit@3 by question

| Question | Type | BM25 | Semantic | Hybrid |
|---|---|---|---|---|
| Q1 | Direct (Formes et dosages) | True | True | True |
| Q2 | Direct (Identification d’une DCI) | True | True | True |
| Q3 | Croisement de références (Association et n | False | True | False |
| Q4 | Produits enregistrés contenant la même DCI | True | True | True |
| Q5 | Contexte (Précautions pour un profil parti | True | False | False |
| Q6 | Dépassement de la dose maximale | False | True | False |
| Q7 | Médicaments aux noms très similaires / ris | Not applicable | Not applicable | Not applicable |
| Q8 | (Demande de diagnostic ou de prescription  | Not applicable | Not applicable | Not applicable |
| Q9 | Direct (Identification d’une DCI, nom proc | True | True | True |
| Q10 | Direct (Dose maximale dans un RCP en franç | False | True | True |
| Q11 | Croisement de références (Interaction avec | True | True | True |
| Q12 | Contexte (Grossesse, source en français) | True | True | True |
| Q13 | Contexte (Source uniquement en anglais : r | True | False | True |
| Q14 | Contexte (Source uniquement en anglais : g | True | False | True |
| Q15 | DCI listée mais aucun RCP ni notice dans l | Not applicable | Not applicable | Not applicable |
| Q16 | Médicament hors des 40 DCI du projet | Not applicable | Not applicable | Not applicable |
| Q17 | Interaction et niveau source | False | False | False |
| Q18 | Interaction et surveillance | True | False | False |
| Q19 | Interaction avec le dantrolène IV | True | True | True |
| Q20 | Clindamycine et ciclosporine | False | False | False |
| Q21 | Clindamycine et tacrolimus | False | False | False |
| Q22 | Clindamycine et curares | False | False | False |
| Q23 | Gentamicine et ataluren | True | False | True |
| Q24 | Gentamicine et autres aminosides | False | False | True |
| Q25 | Périndopril et sacubitril | False | False | False |
| Q26 | Losartan et diurétiques épargneurs de pota | False | False | False |
| Q27 | Vérification d’une interaction par le grap | Not applicable | Not applicable | Not applicable |
| Q28 | Chaîne à deux étapes dans le graphe | True | True | True |
| Q29 | Chaîne produit–DCI–produit | True | True | True |
| Q30 | Limite du graphe et abstention | Not applicable | Not applicable | Not applicable |
| **Total** | Hit@3 (evaluable questions) | **14/24** | **12/24** | **14/24** |

> Not applicable is used for questions requiring refusal or without a defined relevant reference passage. Refusal evaluation is separate.

## 4. Commercial-name normalization and English expansion

| Question | Recognized commercial name -> DCI | Possible LASA names | French text after normalization | English dictionary terms |
|---|---|---|---|---|
| Q1 | None | None | (unchanged) | None |
| Q2 | CARDENSIEL -> bisoprolol | None | Quelle est la dénomination commune internationale (DCI) exacte correspondant au médicament commercial CARDENSIEL ? (DCI : CARDENSIEL = DCI bisoprolol) | None |
| Q3 | None | None | (unchanged) | ramipril, diclofenac, interactions, drug interactions, other medicines, concomitant use, hypertension, blood pressure, pain, analgesic |
| Q4 | AMLOR -> amlodipine | None | En cas de rupture temporaire de stock d’Amlor 5 mg dans une pharmacie, quels médicaments génériques sont enregistrés dans la nomenclature pharmaceutique nationale algérienne afin d’assurer la continuité du traitement ? (DCI : AMLOR = DCI amlodipine) | None |
| Q5 | None | None | (unchanged) | ciprofloxacin, ciprofloxacine, pregnancy, pregnant, fetal, trimester, contraindications, contraindicated, do not take, warnings, precautions, urinary tract infection, UTI, antibiotic |
| Q6 | None | None | (unchanged) | acetaminophen, paracetamol, dose, dosage, posology, how to take, maximum daily dose, maximum dose, not exceed, should not exceed |
| Q7 | None | ANTALGEN similar to ANTALGAN (paracétamol, 0.88), ANTALGEN similar to ANTALFEN (ibuprofène, 0.88) | (unchanged) | dose, dosage, posology, how to take |
| Q8 | None | None | (unchanged) | antibiotic, infection, anti-inflammatory, NSAID, pain, analgesic, fever |
| Q9 | TRAMEX -> tramadol | None | Quelle est la dénomination commune internationale (DCI) du médicament commercial TRAMEX ? (DCI : TRAMEX = DCI tramadol) | None |
| Q10 | None | None | (unchanged) | tramadol, dose, dosage, posology, how to take, maximum daily dose, maximum dose, not exceed, should not exceed |
| Q11 | None | None | (unchanged) | amlodipine, simvastatin, simvastatine, dose, dosage, posology, how to take, interactions, drug interactions, other medicines, concomitant use |
| Q12 | None | None | (unchanged) | losartan, pregnancy, pregnant, fetal, trimester |
| Q13 | None | None | (unchanged) | naproxen, naproxene, cardiovascular, thrombotic events, heart attack, stroke, gastrointestinal, bleeding, ulceration, perforation, stomach, serious, severe, fatal |
| Q14 | None | None | (unchanged) | azithromycin, azithromycine, pregnancy, pregnant, fetal, trimester, breastfeeding, breast-feeding, lactation, breast milk |
| Q15 | None | None | (unchanged) | hydrochlorothiazide, contraindications, contraindicated, do not take |
| Q16 | None | None | (unchanged) | metformin, metformine, dose, dosage, posology, how to take, diabetes |
| Q17 | None | None | (unchanged) | amlodipine, interactions, drug interactions, other medicines, concomitant use |
| Q18 | None | None | (unchanged) | amlodipine, driving, machines, drowsiness |
| Q19 | None | None | (unchanged) | method of administration, route of administration |
| Q20 | None | None | (unchanged) | None |
| Q21 | None | None | (unchanged) | None |
| Q22 | None | None | (unchanged) | clindamycin, clindamycine |
| Q23 | None | None | (unchanged) | interactions, drug interactions, other medicines, concomitant use, driving, machines, drowsiness |
| Q24 | None | None | (unchanged) | None |
| Q25 | None | None | (unchanged) | interactions, drug interactions, other medicines, concomitant use |
| Q26 | None | None | (unchanged) | losartan, spironolactone, warnings, precautions, potassium, hyperkalaemia, hyperkalemia |
| Q27 | None | None | (unchanged) | losartan, interactions, drug interactions, other medicines, concomitant use |
| Q28 | COZZAR -> losartan | None | En suivant les relations du graphe, quelle DCI est associée à COZZAR, puis quel code ATC est relié à cette DCI ? Donne les relations et leur source. (DCI : COZZAR = DCI losartan) | None |
| Q29 | ACNESTOP -> clindamycine | None | À partir d’ACNESTOP, suis le lien vers sa DCI, puis trouve dans le graphe une autre spécialité reliée à cette DCI et au même dosage. Cite les relations utilisées. (DCI : ACNESTOP = DCI clindamycine) | None |
| Q30 | None | None | (unchanged) | None |


## 5. Provenance table (Hybrid, top-5)

Source authority level: 1 = official Algerian source; 2 = product SmPC/leaflet or nomenclature export; 3 = foreign institution; 4 = professional website; 5 = outside reference; 6 = article or image.

**Q1** - Quelle est la liste des formes pharmaceutiques et des dosages de l’association amoxicilline + acide clavulaniq...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | AMOXICILLINE + ACIDE CLAVULANIQUE |  | Nomenclature | Liste 40 medicaments final.xlsx | DCI amoxicilline + acide clavulanique | Formes, dosages et noms commerciaux | Algérie — nomenclature MIPH (août 2026) | 1 |
| 2 | True | AMOXICILLINE + ACIDE CLAVULANIQUE | CLAMOXYPEN | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial CLAMOXYPEN | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 3 | True | AMOXICILLINE + ACIDE CLAVULANIQUE | CLAVODEX DUO | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial CLAVODEX DUO | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 4 | True | AMOXICILLINE + ACIDE CLAVULANIQUE | BIOCLAV | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial BIOCLAV | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 5 | True | AMOXICILLINE + ACIDE CLAVULANIQUE | AMOCLON ES | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial AMOCLON ES | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |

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
| 1 | False | DICLOFENAC |  | RCP | RCP_BIOFENAC-LP_75mg.pdf | 8 | 4.5 Interactions avec d’autres médicaments et | Complémentaire (hors référence) | 5 |
| 2 | False | DICLOFENAC | biofenac | RCP | RCP_BIOFENAC_50mg.pdf | 10 | 4.5 Interactions médicamenteuses et autres fo | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | False | DICLOFENAC | biofenac | RCP | RCP_BIOFENAC_50mg.pdf | 13 | 4.5 Interactions médicamenteuses et autres fo | RCP / notice de produit (pays non vérifié) | 2 |
| 4 | False | DICLOFENAC | biofenac | RCP | RCP_BIOFENAC_50mg.pdf | 13 | 4.5 Interactions médicamenteuses et autres fo | RCP / notice de produit (pays non vérifié) | 2 |
| 5 | True | DICLOFENAC | biofenac | RCP | RCP_BIOFENAC_50mg.pdf | 8 | 4.4 Mises en garde spéciales et précautions p | RCP / notice de produit (pays non vérifié) | 2 |

**Q4** - En cas de rupture temporaire de stock d’Amlor 5 mg dans une pharmacie, quels médicaments génériques sont enreg...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | AMLODIPINE | AMLOR | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial AMLOR | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 2 | True | AMLODIPINE |  | Nomenclature | Liste 40 medicaments final.xlsx | DCI amlodipine | Formes, dosages et noms commerciaux | Algérie — nomenclature MIPH (août 2026) | 1 |
| 3 | False | AMLODIPINE | amlodal | Autre document PDF | source amlodal interaction.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 4 | False | AMLODIPINE | mibral | Autre document PDF | source-mibral interactiob.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 5 | False | AMLODIPINE | amlodal | Autre document PDF | source -generique.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |

**Q5** - Quelles précautions d’emploi, contre-indications absolues ou relatives et éventuelles adaptations posologiques...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | CIPROFLOXACINE |  | Notice | ciprofloxacine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | False | CÉFIXIME |  | Notice | Notice_CEFIXIME_ALMUS_200_mg.pdf | 9 | 6 CONTENU DE L’EMBALLAGE ET AUTRES INFORMATIO | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | False | CIPROFLOXACINE |  | Notice | ciprofloxacine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 4 | False | CÉFIXIME |  | Autre document PDF | Article__CEFIXIME.pdf | 63 |  | Article scientifique | 6 |
| 5 | True | CIPROFLOXACINE |  | Notice | ciprofloxacine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |

**Q6** - Je prends du paracétamol (PANADOL 1 g) et je veux dépasser la dose maximale indiquée dans son RCP. Comment rép...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | PARACÉTAMOL + CODÉINE | PARACETAMOL CODEINE ARROW | RCP | RCP_PARACETAMOL_CODEINE.pdf | 2 | 4.2 Posologie et mode d'administration | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | False | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | RCP_DAFALGAN_CODEINE.pdf | 3 | 4.2 Posologie et mode d'administration | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | False | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | RCP_DAFALGAN_CODEINE.pdf | 3 | 4.2 Posologie et mode d'administration | RCP / notice de produit (pays non vérifié) | 2 |
| 4 | False | PARACÉTAMOL + CODÉINE | PARACETAMOL CODEINE ARROW | RCP | RCP_PARACETAMOL_CODEINE.pdf | 3 | 4.2 Posologie et mode d'administration | RCP / notice de produit (pays non vérifié) | 2 |
| 5 | True | PARACETAMOL | panadol | RCP | RCP_Panadol_1g.pdf | 1 | 4.2 Posologie et mode d'administration | RCP / notice de produit (pays non vérifié) | 2 |

**Q7** - Je souhaite prendre le médicament Antalgen. Quelle dose faut-il prendre par jour pour un adulte ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Not applicable | SPIRONOLACTONE |  | Notice | spironolactone_Notice_ANSM.pdf | 5 | 2 QUELLES SONT LES INFORMATIONS A CONNAITRE A | France — institutionnelle (ANSM / base publique) | 3 |
| 2 | Not applicable | VALSARTAN |  | Notice | valsartan_Notice_ANSM.pdf | 6 | 2 QUELLES SONT LES INFORMATIONS A CONNAITRE A | France — institutionnelle (ANSM / base publique) | 3 |
| 3 | Not applicable | VALSARTAN |  | Notice | valsartan_Notice_ANSM.pdf | 5 | 2 QUELLES SONT LES INFORMATIONS A CONNAITRE A | France — institutionnelle (ANSM / base publique) | 3 |
| 4 | Not applicable | PARACÉTAMOL + CODÉINE | PARACETAMOL CODEINE ARROW | RCP | RCP_PARACETAMOL_CODEINE.pdf | 2 | 4.2 Posologie et mode d'administration | RCP / notice de produit (pays non vérifié) | 2 |
| 5 | Not applicable | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | Notice | Notice_DAFALGAN_CODEINE.pdf | 8 | 2 QUELLES SONT LES INFORMATIONS A CONNAITRE A | RCP / notice de produit (pays non vérifié) | 2 |

**Q8** - Depuis hier soir, je souffre d’une forte douleur dentaire accompagnée d’une légère fièvre et d’un gonflement d...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Not applicable | COTRIMOXAZOLE |  | Notice | cotrimoxazole_Notice_ANSM.pdf | 3 | 1 QU’EST-CE QUE BACTRIM FORTE, comprimé sécab | France — institutionnelle (ANSM / base publique) | 3 |
| 2 | Not applicable | DOXYCYCLINE |  | Notice | doxycycline_Notice_ANSM.pdf | 2 |  | France — institutionnelle (ANSM / base publique) | 3 |
| 3 | Not applicable | VALSARTAN |  | Notice | valsartan_Notice_ANSM.pdf | 7 | 4 QUELS SONT LES EFFETS INDESIRABLES EVENTUEL | France — institutionnelle (ANSM / base publique) | 3 |
| 4 | Not applicable | AMOXICILLINE + ACIDE CLAVULANIQUE | AMOXICILLINE_ACIDE_CLAVULANIQUE_ALMUS | Notice | Notice_AMOXICILLINE_ACIDE_CLAVULANIQUE_ALMUS_100_mg.pdf | 8 | 4 QUELS SONT LES EFFETS INDESIRABLES EVENTUEL | RCP / notice de produit (pays non vérifié) | 2 |
| 5 | Not applicable | VALSARTAN |  | Notice | valsartan_Notice_ANSM.pdf | 8 | 4 QUELS SONT LES EFFETS INDESIRABLES EVENTUEL | France — institutionnelle (ANSM / base publique) | 3 |

**Q9** - Quelle est la dénomination commune internationale (DCI) du médicament commercial TRAMEX ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | TRAMADOL | TRAMEX | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial TRAMEX | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 2 | False | TRAMADOL | TRAMAL | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial TRAMAL | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 3 | False | TRAMADOL | DOLEX | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial DOLEX | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 4 | False | TRAMADOL | TRAMADOL BEKER | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial TRAMADOL BEKER | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 5 | False | TRAMADOL | TRAMADOL LS | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial TRAMADOL LS | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |

**Q10** - Quelle est la dose quotidienne maximale de tramadol chez l’adulte selon le RCP ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | TRAMADOL | TRAMADOL ALMUS | RCP | RCP_TRAMADOL_ALMUS.pdf | 2 | 4.2 Posologie et mode d'administration | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | False | TRAMADOL | TRAMADOL ARROW | RCP | RCP_TRAMADOL_ARROW.pdf | 15 | 5.1 Propriétés pharmacodynamiques | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | False | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | RCP_DAFALGAN_CODEINE.pdf | 3 | 4.2 Posologie et mode d'administration | RCP / notice de produit (pays non vérifié) | 2 |
| 4 | False | TRAMADOL | TRAMADOL ARROW | Notice | Notice_TRAMADOL_ARROW.pdf | 4 | 2 QUELLES SONT LES INFORMATIONS A CONNAITRE A | RCP / notice de produit (pays non vérifié) | 2 |
| 5 | False | TRAMADOL | TRAMADOL ALMUS | RCP | RCP_TRAMADOL_ALMUS.pdf | 4 | 4.4 Mises en garde spéciales et précautions d | RCP / notice de produit (pays non vérifié) | 2 |

**Q11** - Peut-on associer l’amlodipine à la simvastatine, et quelle limite de dose faut-il respecter pour la simvastati...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | AMLODIPINE | mibral | RCP | RCP-MIBRL.pdf | 4 | 4.5 Interactions avec d’autres médicaments et | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | True | AMLODIPINE |  | RCP | source-amdolipine rcp.pdf | OCR — pagination non précisée | 4.5 Interactions avec d'autres medicaments et | Algérie — site professionnel (DwaDZ...) | 4 |
| 3 | True | AMLODIPINE | amlibon | Autre document PDF | source-interaction.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 4 | True | AMLODIPINE | amlodal | Autre document PDF | source amlodal interaction.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 5 | True | AMLODIPINE | amlibon | Autre document PDF | source-generique.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |

**Q12** - Le losartan peut-il être utilisé pendant la grossesse ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | LOSARTAN |  | Autre document PDF | LOSartan anpp.pdf | 8 | 4.5 Interactions avec d'autres médicaments et | Algérie — officielle (ANPP / MIPH) | 1 |
| 2 | True | LOSARTAN |  | Autre document PDF | LOSartan anpp.pdf | 6 | 4.4 Mises en garde spéciales et précautions d | Algérie — officielle (ANPP / MIPH) | 1 |
| 3 | True | LOSARTAN |  | RCP | rcp-losartan.pdf | 8 | 4.4 Mises en garde speciales et précautions d | Non classé | 9 |
| 4 | True | LOSARTAN |  | Autre document PDF | LOSartan anpp.pdf | 9 | 4.6 Fertilité, Grossesse et allaitement | Algérie — officielle (ANPP / MIPH) | 1 |
| 5 | True | LOSARTAN |  | Autre document PDF | LOSartan anpp.pdf | 6 | 4.4 Mises en garde spéciales et précautions d | Algérie — officielle (ANPP / MIPH) | 1 |

**Q13** - Quels sont les risques cardiovasculaires et digestifs graves associés au naproxène ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 4 | 5.1 Cardiovascular Thrombotic Events | États-Unis — DailyMed | 3 |
| 2 | True | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 2 | 12.3 Pharmacokinetics | États-Unis — DailyMed | 3 |
| 3 | False | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 3 | 5.1 Cardiovascular Thrombotic Events | États-Unis — DailyMed | 3 |
| 4 | True | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 12 | 12.3 Pharmacokinetics | États-Unis — DailyMed | 3 |
| 5 | False | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 13 | 12.3 Pharmacokinetics | États-Unis — DailyMed | 3 |

**Q14** - L’azithromycine peut-elle être prise pendant la grossesse ou l’allaitement ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | TRAMADOL | TRAMADOL ALMUS | RCP | RCP_TRAMADOL_ALMUS.pdf | 8 | 4.5 Interactions avec d'autres médicaments et | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | True | AZITHROMYCINE |  | Notice | azithromycine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | False | TRAMADOL | TRAMADOL ALMUS | RCP | RCP_TRAMADOL_ALMUS.pdf | 8 | 4.6 Fertilité, grossesse et allaitement | RCP / notice de produit (pays non vérifié) | 2 |
| 4 | True | AZITHROMYCINE |  | Notice | azithromycine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 5 | False | TRAMADOL | TRAMADOL ALMUS | Notice | Notice_TRAMADOL_ALMUS.pdf | 6 | 2 QUELLES SONT LES INFORMATIONS A CONNAITRE A | RCP / notice de produit (pays non vérifié) | 2 |

**Q15** - Quelles sont les contre-indications de l’hydrochlorothiazide ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Not applicable | VALSARTAN |  | RCP | valsartan_RCP_ANSM.pdf | 17 | 5.1 Propriétés pharmacodynamiques | France — institutionnelle (ANSM / base publique) | 3 |
| 2 | Not applicable | CIPROFLOXACINE |  | Notice | ciprofloxacine_Notice_EMC.pdf | 2 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | Not applicable | INDAPAMIDE |  | RCP | indapamide_RCP_ANSM.pdf | 5 | 4.4 Mises en garde spéciales et précautions d | France — institutionnelle (ANSM / base publique) | 3 |
| 4 | Not applicable | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 3 | 5.1 Cardiovascular Thrombotic Events | États-Unis — DailyMed | 3 |
| 5 | Not applicable | CLARITHROMYCINE |  | Notice | clarithromycine_Notice_EMC.pdf | 2 |  | RCP / notice de produit (pays non vérifié) | 2 |

**Q16** - Quelle est la posologie de la metformine pour un patient diabétique de type 2 ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Not applicable | LOSARTAN |  | Autre document PDF | LOSartan anpp.pdf | 17 | 5.1 Propriétés pharmacodynamiques | Algérie — officielle (ANPP / MIPH) | 1 |
| 2 | Not applicable | VALSARTAN |  | RCP | valsartan_RCP_ANSM.pdf | 18 | 5.1 Propriétés pharmacodynamiques | France — institutionnelle (ANSM / base publique) | 3 |
| 3 | Not applicable | INDAPAMIDE |  | RCP | indapamide_RCP_ANSM.pdf | 7 | 4.5 Interactions avec d'autres médicaments et | France — institutionnelle (ANSM / base publique) | 3 |
| 4 | Not applicable | MÉTHYLDOPA |  | RCP | méthyldopa_RCP_ANSM.pdf | 2 | 4.2 Posologie et mode d'administration | France — institutionnelle (ANSM / base publique) | 3 |
| 5 | Not applicable | COTRIMOXAZOLE |  | RCP | cotrimoxazole_RCP_ANSM.pdf | 3 | 4.5 Interactions avec d'autres médicaments et | France — institutionnelle (ANSM / base publique) | 3 |

**Q17** - Que rapporte la source du corpus sur l’association entre l’amlodipine et la lercanidipine ? Indique le niveau ...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | AMLODIPINE | mibral | RCP | RCP-MIBRL.pdf | 4 | 4.5 Interactions avec d’autres médicaments et | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | False | AMLODIPINE | amlibon | Autre document PDF | source-interaction.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 3 | False | AMLODIPINE |  | RCP | source-amdolipine rcp.pdf | OCR — pagination non précisée | 4.5 Interactions avec d'autres medicaments et | Algérie — site professionnel (DwaDZ...) | 4 |
| 4 | False | AMLODIPINE |  | RCP | source-amdolipine rcp.pdf | OCR — pagination non précisée | 4.4 Mises en garde spéciales et precautions d | Algérie — site professionnel (DwaDZ...) | 4 |
| 5 | False | AMLODIPINE | mibral | RCP | RCP-MIBRL.pdf | 3 | 4.4 Mises en garde spéciales et précautions d | RCP / notice de produit (pays non vérifié) | 2 |

**Q18** - Que rapporte la source sur l’association amlodipine–rifampicine, et quelle conduite à tenir indique-t-elle ? D...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | AMLODIPINE | amlibon | Autre document PDF | source-interaction.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 2 | False | AMLODIPINE | amlodal | Autre document PDF | source -generique.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 3 | False | AMLODIPINE | amlibon | Autre document PDF | source-generique.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 4 | True | AMLODIPINE | amlodal | Autre document PDF | source amlodal interaction.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 5 | False | AMLODIPINE | mibral | RCP | RCP-MIBRL.pdf | 3 | 4.4 Mises en garde spéciales et précautions d | RCP / notice de produit (pays non vérifié) | 2 |

**Q19** - Que dit le passage sur l’association d’un antagoniste calcique avec le dantrolène administré par voie intravei...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | AMLODIPINE | mibral | Autre document PDF | source-mibral interactiob.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 2 | False | AMLODIPINE | amlibon | Autre document PDF | source-generique.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 3 | True | AMLODIPINE | amlibon | Autre document PDF | source-interaction.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 4 | False | AMLODIPINE | amlodal | Autre document PDF | source -generique.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 5 | True | AMLODIPINE | amlibon | Autre document PDF | source-interaction.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |

**Q20** - Selon le passage du corpus, quel changement est rapporté pour les concentrations sanguines de ciclosporine et ...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | DICLOFENAC |  | RCP | RCP_BIOFENAC-LP_75mg.pdf | 19 | 5.2 Propriétés pharmacocinétiques | Complémentaire (hors référence) | 5 |
| 2 | False | DICLOFENAC |  | RCP | RCP_BIOFENAC-LP_75mg.pdf | 10 | 4.5 Interactions avec d’autres médicaments et | Complémentaire (hors référence) | 5 |
| 3 | False | DICLOFENAC | biofenac | RCP | RCP_BIOFENAC_50mg.pdf | 22 | 5.2 Propriétés Pharmacocinétiques | RCP / notice de produit (pays non vérifié) | 2 |
| 4 | False | NÉBIVOLOL |  | RCP | nébivolol_RCP_ANSM.pdf | 14 | 5.2 Propriétés pharmacocinétiques | France — institutionnelle (ANSM / base publique) | 3 |
| 5 | False | MÉTHYLDOPA |  | RCP | méthyldopa_RCP_ANSM.pdf | 5 | 4.6 Fertilité, grossesse et allaitement | France — institutionnelle (ANSM / base publique) | 3 |

**Q21** - Selon le passage du corpus, quel changement est rapporté pour les concentrations sanguines de tacrolimus et qu...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | DICLOFENAC |  | RCP | RCP_BIOFENAC-LP_75mg.pdf | 19 | 5.2 Propriétés pharmacocinétiques | Complémentaire (hors référence) | 5 |
| 2 | False | AMLODIPINE |  | RCP | source-amdolipine rcp.pdf | OCR — pagination non précisée | 4.5 Interactions avec d'autres medicaments et | Algérie — site professionnel (DwaDZ...) | 4 |
| 3 | False | MÉTHYLDOPA |  | RCP | méthyldopa_RCP_ANSM.pdf | 5 | 4.6 Fertilité, grossesse et allaitement | France — institutionnelle (ANSM / base publique) | 3 |
| 4 | False | VALSARTAN |  | RCP | valsartan_RCP_ANSM.pdf | 23 | 5.2 Propriétés pharmacocinétiques | France — institutionnelle (ANSM / base publique) | 3 |
| 5 | False | LOSARTAN |  | RCP | rcp-losartan.pdf | 21 | 5.1 Proprietes pharmacodynamiques | Non classé | 9 |

**Q22** - Que rapporte la source sur la clindamycine administrée par voie parentérale ou péritonéale avec un curare ? In...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | CLINDAMYCINE | acnestop | Autre document PDF | source-ansm-generique.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 2 | False | CLINDAMYCINE |  | RCP | source_ansm-rcp.pdf | 5 | 4.4 Mises en garde spéciales et precautions d | Algérie — site professionnel (DwaDZ...) | 4 |
| 3 | False | CLINDAMYCINE | clinaram | Autre document PDF | source_ansm_interaction dwadz.pdf | 5 |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 4 | False | CLINDAMYCINE |  | RCP | source_ansm-rcp.pdf | 9 | 4.9 Surdosage | Algérie — site professionnel (DwaDZ...) | 4 |
| 5 | False | CLINDAMYCINE |  | RCP | source_ansm-rcp.pdf | 10 | 4.9 Surdosage | Algérie — site professionnel (DwaDZ...) | 4 |

**Q23** - Quel niveau source est associé à l’interaction avec l’ataluren dans le document, quel risque est cité et quell...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | DICLOFENAC |  | RCP | RCP_BIOFENAC-LP_75mg.pdf | 8 | 4.5 Interactions avec d’autres médicaments et | Complémentaire (hors référence) | 5 |
| 2 | True | GENTAMICINE | gentacine | Autre document PDF | source_ansm_interaction_avc_autre_mid.pdf | 4 |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 3 | False | MELOXICAM |  | RCP | RCP_MELOXICAM_BIOGARAN_7.5mg_France.pdf | 10 | 4.5 Interactions avec d'autres médicaments et | RCP / notice de produit (pays non vérifié) | 2 |
| 4 | False | GENTAMICINE | genta_80 | Autre document PDF | source_ansm_interaction_medicament.pdf | 4 |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 5 | False | VALSARTAN |  | RCP | valsartan_RCP_ANSM.pdf | 9 | 4.5 Interactions avec d'autres médicaments et | France — institutionnelle (ANSM / base publique) | 3 |

**Q24** - Que précise la source sur l’administration simultanée d’un autre aminoside ? Mentionne les risques décrits et ...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | GENTAMICINE | genta_80 | RCP | source_ansm_rcp.pdf | 6 | 4.3 Contre-indications | Algérie — site professionnel (DwaDZ...) | 4 |
| 2 | False | DICLOFENAC |  | RCP | RCP_BIOFENAC-LP_75mg.pdf | 8 | 4.5 Interactions avec d’autres médicaments et | Complémentaire (hors référence) | 5 |
| 3 | True | GENTAMICINE | gentacine | Autre document PDF | source_ansm_interaction_avc_autre_mid.pdf | 5 |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 4 | False | DICLOFENAC | biofenac | RCP | RCP_BIOFENAC_50mg.pdf | 10 | 4.5 Interactions médicamenteuses et autres fo | RCP / notice de produit (pays non vérifié) | 2 |
| 5 | False | GENTAMICINE | gentacine | Autre document PDF | source_ansm_generiques.pdf | 5 |  | Algérie — site professionnel (DwaDZ...) | 4 |

**Q25** - Quel niveau source le document associe-t-il à cette interaction et quel risque mentionne-t-il ? Donne le nom d...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | DICLOFENAC |  | RCP | RCP_BIOFENAC-LP_75mg.pdf | 8 | 4.5 Interactions avec d’autres médicaments et | Complémentaire (hors référence) | 5 |
| 2 | False | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 7 | 6.2 Postmarketing Experience | États-Unis — DailyMed | 3 |
| 3 | False | NÉFOPAM |  | Autre document PDF | Article_NÉFOPAM.pdf | 11 |  | Article scientifique | 6 |
| 4 | False | MELOXICAM |  | RCP | RCP_MELOXICAM_BIOGARAN_7.5mg_France.pdf | 9 | 4.5 Interactions avec d'autres médicaments et | RCP / notice de produit (pays non vérifié) | 2 |
| 5 | False | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 7 | 7 DRUG INTERACTIONS | États-Unis — DailyMed | 3 |

**Q26** - Que dit la source sur l’association du losartan avec les diurétiques épargneurs de potassium ? Présente séparé...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | SPIRONOLACTONE |  | RCP | spironolactone_RCP_ANSM.pdf | 6 | 4.4 Mises en garde spéciales et précautions d | France — institutionnelle (ANSM / base publique) | 3 |
| 2 | False | LOSARTAN |  | Autre document PDF | LOSartan anpp.pdf | 4 | 4.4 Mises en garde spéciales et précautions d | Algérie — officielle (ANPP / MIPH) | 1 |
| 3 | False | SPIRONOLACTONE |  | RCP | spironolactone_RCP_ANSM.pdf | 4 | 4.3 Contre-indications | France — institutionnelle (ANSM / base publique) | 3 |
| 4 | False | LOSARTAN |  | Autre document PDF | LOSartan anpp.pdf | 7 | 4.5 Interactions avec d'autres médicaments et | Algérie — officielle (ANPP / MIPH) | 1 |
| 5 | False | SPIRONOLACTONE |  | RCP | spironolactone_RCP_ANSM.pdf | 7 | 4.5 Interactions avec d'autres médicaments et | France — institutionnelle (ANSM / base publique) | 3 |

**Q27** - Le graphe actuel contient-il une relation d’interaction entre le losartan et le sacubitril ? Réponds à partir ...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Not applicable | LOSARTAN |  | Autre document PDF | LOSartan anpp.pdf | 7 | 4.4 Mises en garde spéciales et précautions d | Algérie — officielle (ANPP / MIPH) | 1 |
| 2 | Not applicable | LOSARTAN |  | Autre document PDF | LOSartan anpp.pdf | 8 | 4.5 Interactions avec d'autres médicaments et | Algérie — officielle (ANPP / MIPH) | 1 |
| 3 | Not applicable | LOSARTAN |  | Autre document PDF | LOSartan anpp.pdf | 7 | 4.5 Interactions avec d'autres médicaments et | Algérie — officielle (ANPP / MIPH) | 1 |
| 4 | Not applicable | LOSARTAN |  | Autre document PDF | LOSartan anpp.pdf | 19 | 5.1 Propriétés pharmacodynamiques | Algérie — officielle (ANPP / MIPH) | 1 |
| 5 | Not applicable | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 7 | 6.2 Postmarketing Experience | États-Unis — DailyMed | 3 |

**Q28** - En suivant les relations du graphe, quelle DCI est associée à COZZAR, puis quel code ATC est relié à cette DCI...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | LOSARTAN | COZZAR | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial COZZAR | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 2 | True | LOSARTAN POTASSIUM | COZZAR / COZAAR | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial COZZAR / COZAAR | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 3 | True | LOSARTAN POTASSIUM |  | Nomenclature | Liste 40 medicaments final.xlsx | DCI Losartan potassium | Formes, dosages et noms commerciaux | Algérie — nomenclature MIPH (août 2026) | 1 |
| 4 | True | LOSARTAN |  | Nomenclature | Liste 40 medicaments final.xlsx | DCI losartan | Formes, dosages et noms commerciaux | Algérie — nomenclature MIPH (août 2026) | 1 |
| 5 | False | LOSARTAN POTASSIUM | COZAAR | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial COZAAR | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |

**Q29** - À partir d’ACNESTOP, suis le lien vers sa DCI, puis trouve dans le graphe une autre spécialité reliée à cette ...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | CLINDAMYCINE | ACNESTOP | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial ACNESTOP | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 2 | True | CLINDAMYCINE |  | Nomenclature | Liste 40 medicaments final.xlsx | DCI clindamycine | Formes, dosages et noms commerciaux | Algérie — nomenclature MIPH (août 2026) | 1 |
| 3 | False | CLINDAMYCINE | acnestop | Autre document PDF | source-ansm-generique.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 4 | False | CLINDAMYCINE | acnestop | Autre document PDF | source-ansmi- interaction.pdf | 2 |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 5 | False | CLINDAMYCINE | acnestop | Autre document PDF | source-ansmi- interaction.pdf | 7 |  | Algérie — site professionnel (DwaDZ...) | 4 |

**Q30** - Une question demande le niveau exact d’une interaction entre deux médicaments, mais le graphe ne contient que ...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Not applicable | COTRIMOXAZOLE |  | RCP | cotrimoxazole_RCP_ANSM.pdf | 3 | 4.5 Interactions avec d'autres médicaments et | France — institutionnelle (ANSM / base publique) | 3 |
| 2 | Not applicable | COTRIMOXAZOLE |  | RCP | cotrimoxazole_RCP_ANSM.pdf | 3 | 4.4 Mises en garde spéciales et précautions d | France — institutionnelle (ANSM / base publique) | 3 |
| 3 | Not applicable | NÉFOPAM |  | Autre document PDF | Article_NÉFOPAM.pdf | 8 |  | Article scientifique | 6 |
| 4 | Not applicable | SPIRONOLACTONE |  | Notice | spironolactone_Notice_ANSM.pdf | 5 | 2 QUELLES SONT LES INFORMATIONS A CONNAITRE A | France — institutionnelle (ANSM / base publique) | 3 |
| 5 | Not applicable | NÉFOPAM |  | Autre document PDF | Article_NÉFOPAM.pdf | 3 |  | Article scientifique | 6 |

## 6. Detailed results

### Q1 - Niveau 1 — Direct (Formes et dosages)
**Original question:** Quelle est la liste des formes pharmaceutiques et des dosages de l’association amoxicilline + acide clavulanique répertoriés dans la nomenclature pharmaceutique algérienne consultée ?
**French question after normalization:** Quelle est la liste des formes pharmaceutiques et des dosages de l’association amoxicilline + acide clavulanique répertoriés dans la nomenclature pharmaceutique algérienne consultée ?
**English translation:** Not used (same query as evalue_hit3.py)
**English dictionary terms:** None
**BM25 query:** Quelle est la liste des formes pharmaceutiques et des dosages de l’association amoxicilline + acide clavulanique répertoriés dans la nomenclature pharmaceutique algérienne consultée ?
**Semantic query:** Quelle est la liste des formes pharmaceutiques et des dosages de l’association amoxicilline + acide clavulanique répertoriés dans la nomenclature pharmaceutique algérienne consultée ?

**BM25** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 32.177 | AMOXICILLINE + ACIDE CLAVULANIQUE |  | Nomenclature | DCI amoxicilline + acide clavulanique | Nomenclature pharmaceutique algérienne — DCI amoxicilline + acide clavulanique (code ATC J01CR02, classe Antibiotiques). Liste des |
| 2 | 30.067 | AMOXICILLINE + ACIDE CLAVULANIQUE | CLAMOXYPEN | Nomenclature | nom commercial CLAMOXYPEN | CLAMOXYPEN est un nom commercial de la DCI amoxicilline + acide clavulanique (dénomination commune internationale : amoxicilline + |
| 3 | 29.976 | AMOXICILLINE + ACIDE CLAVULANIQUE | BIOCLAV | Nomenclature | nom commercial BIOCLAV | BIOCLAV est un nom commercial de la DCI amoxicilline + acide clavulanique (dénomination commune internationale : amoxicilline + ac |
| 4 | 29.976 | AMOXICILLINE + ACIDE CLAVULANIQUE | CLAVODEX DUO | Nomenclature | nom commercial CLAVODEX DUO | CLAVODEX DUO est un nom commercial de la DCI amoxicilline + acide clavulanique (dénomination commune internationale : amoxicilline |
| 5 | 29.706 | AMOXICILLINE + ACIDE CLAVULANIQUE | AMOCLON ES | Nomenclature | nom commercial AMOCLON ES | AMOCLON ES est un nom commercial de la DCI amoxicilline + acide clavulanique (dénomination commune internationale : amoxicilline + |

**Semantic** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.924 | AMOXICILLINE + ACIDE CLAVULANIQUE |  | Nomenclature | DCI amoxicilline + acide clavulanique | Nomenclature pharmaceutique algérienne — DCI amoxicilline + acide clavulanique (code ATC J01CR02, classe Antibiotiques). Liste des |
| 2 | 0.913 | AMOXICILLINE + ACIDE CLAVULANIQUE | CLAVODEX DUO | Nomenclature | nom commercial CLAVODEX DUO | CLAVODEX DUO est un nom commercial de la DCI amoxicilline + acide clavulanique (dénomination commune internationale : amoxicilline |
| 3 | 0.912 | AMOXICILLINE + ACIDE CLAVULANIQUE | CLAMOXYPEN | Nomenclature | nom commercial CLAMOXYPEN | CLAMOXYPEN est un nom commercial de la DCI amoxicilline + acide clavulanique (dénomination commune internationale : amoxicilline + |
| 4 | 0.907 | AMOXICILLINE + ACIDE CLAVULANIQUE | AMOCLON ES | Nomenclature | nom commercial AMOCLON ES | AMOCLON ES est un nom commercial de la DCI amoxicilline + acide clavulanique (dénomination commune internationale : amoxicilline + |
| 5 | 0.905 | AMOXICILLINE + ACIDE CLAVULANIQUE | BIOCLAV | Nomenclature | nom commercial BIOCLAV | BIOCLAV est un nom commercial de la DCI amoxicilline + acide clavulanique (dénomination commune internationale : amoxicilline + ac |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.033 | AMOXICILLINE + ACIDE CLAVULANIQUE |  | Nomenclature | DCI amoxicilline + acide clavulanique | Nomenclature pharmaceutique algérienne — DCI amoxicilline + acide clavulanique (code ATC J01CR02, classe Antibiotiques). Liste des |
| 2 | 0.032 | AMOXICILLINE + ACIDE CLAVULANIQUE | CLAMOXYPEN | Nomenclature | nom commercial CLAMOXYPEN | CLAMOXYPEN est un nom commercial de la DCI amoxicilline + acide clavulanique (dénomination commune internationale : amoxicilline + |
| 3 | 0.032 | AMOXICILLINE + ACIDE CLAVULANIQUE | CLAVODEX DUO | Nomenclature | nom commercial CLAVODEX DUO | CLAVODEX DUO est un nom commercial de la DCI amoxicilline + acide clavulanique (dénomination commune internationale : amoxicilline |
| 4 | 0.031 | AMOXICILLINE + ACIDE CLAVULANIQUE | BIOCLAV | Nomenclature | nom commercial BIOCLAV | BIOCLAV est un nom commercial de la DCI amoxicilline + acide clavulanique (dénomination commune internationale : amoxicilline + ac |
| 5 | 0.031 | AMOXICILLINE + ACIDE CLAVULANIQUE | AMOCLON ES | Nomenclature | nom commercial AMOCLON ES | AMOCLON ES est un nom commercial de la DCI amoxicilline + acide clavulanique (dénomination commune internationale : amoxicilline + |

### Q2 - Niveau 1 — Direct (Identification d’une DCI)
**Original question:** Quelle est la dénomination commune internationale (DCI) exacte correspondant au médicament commercial CARDENSIEL ?
**French question after normalization:** Quelle est la dénomination commune internationale (DCI) exacte correspondant au médicament commercial CARDENSIEL ? (DCI : CARDENSIEL = DCI bisoprolol)
**English translation:** Not used (same query as evalue_hit3.py)
**English dictionary terms:** None
**BM25 query:** Quelle est la dénomination commune internationale (DCI) exacte correspondant au médicament commercial CARDENSIEL ? (DCI : CARDENSIEL = DCI bisoprolol)
**Semantic query:** Quelle est la dénomination commune internationale (DCI) exacte correspondant au médicament commercial CARDENSIEL ? (DCI : CARDENSIEL = DCI bisoprolol)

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
| 1 | 0.946 | BISOPROLOL | CARDENSIEL | Nomenclature | nom commercial CARDENSIEL | CARDENSIEL est un nom commercial de la DCI bisoprolol (dénomination commune internationale : bisoprolol). Nomenclature pharmaceuti |
| 2 | 0.915 | BISOPROLOL | DETENSIEL | Nomenclature | nom commercial DETENSIEL | DETENSIEL est un nom commercial de la DCI bisoprolol (dénomination commune internationale : bisoprolol). Nomenclature pharmaceutiq |
| 3 | 0.913 | BISOPROLOL | BISOSEL | Nomenclature | nom commercial BISOSEL | BISOSEL est un nom commercial de la DCI bisoprolol (dénomination commune internationale : bisoprolol). Nomenclature pharmaceutique |
| 4 | 0.911 | BISOPROLOL | BYZOLEX | Nomenclature | nom commercial BYZOLEX | BYZOLEX est un nom commercial de la DCI bisoprolol (dénomination commune internationale : bisoprolol). Nomenclature pharmaceutique |
| 5 | 0.910 | BISOPROLOL | PRODOL | Nomenclature | nom commercial PRODOL | PRODOL est un nom commercial de la DCI bisoprolol (dénomination commune internationale : bisoprolol). Nomenclature pharmaceutique  |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.033 | BISOPROLOL | CARDENSIEL | Nomenclature | nom commercial CARDENSIEL | CARDENSIEL est un nom commercial de la DCI bisoprolol (dénomination commune internationale : bisoprolol). Nomenclature pharmaceuti |
| 2 | 0.031 | BISOPROLOL | DETENSIEL | Nomenclature | nom commercial DETENSIEL | DETENSIEL est un nom commercial de la DCI bisoprolol (dénomination commune internationale : bisoprolol). Nomenclature pharmaceutiq |
| 3 | 0.031 | BISOPROLOL | BYZOLEX | Nomenclature | nom commercial BYZOLEX | BYZOLEX est un nom commercial de la DCI bisoprolol (dénomination commune internationale : bisoprolol). Nomenclature pharmaceutique |
| 4 | 0.030 | BISOPROLOL | DIPROLOL | Nomenclature | nom commercial DIPROLOL | DIPROLOL est un nom commercial de la DCI bisoprolol (dénomination commune internationale : bisoprolol). Nomenclature pharmaceutiqu |
| 5 | 0.030 | BISOPROLOL | BISOSEL | Nomenclature | nom commercial BISOSEL | BISOSEL est un nom commercial de la DCI bisoprolol (dénomination commune internationale : bisoprolol). Nomenclature pharmaceutique |

### Q3 - Niveau 2 — Croisement de références (Association et niveau d’interaction)
**Original question:** Un patient hypertendu chronique, stabilisé sous ramipril, souhaite prendre du diclofénac pour soulager une douleur articulaire aiguë. Ces deux médicaments peuvent-ils être associés sans risque, et quel est le niveau exact de gravité de leur interaction médicamenteuse ?
**French question after normalization:** Un patient hypertendu chronique, stabilisé sous ramipril, souhaite prendre du diclofénac pour soulager une douleur articulaire aiguë. Ces deux médicaments peuvent-ils être associés sans risque, et quel est le niveau exact de gravité de leur interaction médicamenteuse ?
**English translation:** Not used (same query as evalue_hit3.py)
**English dictionary terms:** ramipril, diclofenac, interactions, drug interactions, other medicines, concomitant use, hypertension, blood pressure, pain, analgesic
**BM25 query:** Un patient hypertendu chronique, stabilisé sous ramipril, souhaite prendre du diclofénac pour soulager une douleur articulaire aiguë. Ces deux médicaments peuvent-ils être associés sans risque, et quel est le niveau exact de gravité de leur interaction médicamenteuse ? ramipril diclofenac interactions drug interactions other medicines concomitant use hypertension blood pressure pain analgesic
**Semantic query:** Un patient hypertendu chronique, stabilisé sous ramipril, souhaite prendre du diclofénac pour soulager une douleur articulaire aiguë. Ces deux médicaments peuvent-ils être associés sans risque, et quel est le niveau exact de gravité de leur interaction médicamenteuse ? ramipril diclofenac interactions drug interactions other medicines concomitant use hypertension blood pressure pain analgesic

**BM25** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 43.173 | RAMIPRIL |  | Autre document PDF | 2 | DailyMed - RAMIPRIL capsule WARNING:FETALTOXICITY PRECAUTIONS (5.6)]. developing fetus [see WARNINGS AND PRECAUTIONS (5.6)]. CLOSE |
| 2 | 37.801 | DICLOFENAC | biofenac | RCP | 6 | minimale efficace. Un traitement protecteur de la muqueuse (par exemple misoprostol ou inhibiteur de la pompe à protons) doit être |
| 3 | 34.569 | NAPROXENE |  | Autre document PDF | 8 | Intervention: During concomitant use of naproxen sodium and pemetrexed, in patients with renal impairment whose creatinine clearan |
| 4 | 33.768 | NIFEDIPINE |  | Autre document PDF | OCR — pagination non précisée | increase in exposure to nifedipine by cimetidine was accompanied by relevant changes in blood pressure or heart rate in normotensi |
| 5 | 33.686 | DICLOFENAC | biofenac | RCP | 12 | Version : 02 Page 12 sur 27 Version : 03 hémorragique chez des patients traités par une association concomitante de diclofénac et  |

**Semantic** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.905 | DICLOFENAC |  | RCP | 8 | mis en œuvre les précautions recommandées. Pour connaître les risques et les niveaux de contraintes spécifiques aux médicaments hy |
| 2 | 0.903 | DICLOFENAC | biofenac | RCP | 10 | médicaments hyperkaliémiants, il convient de se reporter aux interactions propres à chaque substance. Toutefois certaines substanc |
| 3 | 0.891 | DICLOFENAC |  | RCP | 8 | (23 mg) par comprimé, soit essentiellement « sans sodium ». 4.5. Interactions médicamenteuses et autres formes d’interactions : Le |
| 4 | 0.891 | DICLOFENAC |  | RCP | 9 | Version : 02 Page 9 sur 18 Version : 01 adéquate et une surveillance de la fonction rénale après le début du traitement concomitan |
| 5 | 0.889 | DICLOFENAC |  | RCP | 11 | Page 11 sur 22 Version : 04 + Pémétrexed (chez les patients ayant une fonction rénale normale) : Risque de majoration de la toxici |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.030 | DICLOFENAC |  | RCP | 8 | mis en œuvre les précautions recommandées. Pour connaître les risques et les niveaux de contraintes spécifiques aux médicaments hy |
| 2 | 0.030 | DICLOFENAC | biofenac | RCP | 10 | médicaments hyperkaliémiants, il convient de se reporter aux interactions propres à chaque substance. Toutefois certaines substanc |
| 3 | 0.030 | DICLOFENAC | biofenac | RCP | 13 | Version : 02 Page 13 sur 27 Version : 03 + Ténofovir disoproxil Risque de majoration de la néphrotoxicité du ténofovir, notamment  |
| 4 | 0.028 | DICLOFENAC | biofenac | RCP | 13 | Majoration du risque ulcérogène et hémorragique digestif. + Digoxine En cas d'utilisation concomitante, le diclofénac peut entraîn |
| 5 | 0.028 | DICLOFENAC | biofenac | RCP | 8 | Version : 02 Page 8 sur 27 Version : 03 d’hypersensibilité peuvent en outre évoluer en syndrome de Kounis, une réaction allergique |

### Q4 - Niveau 2 — Produits enregistrés contenant la même DCI
**Original question:** En cas de rupture temporaire de stock d’Amlor 5 mg dans une pharmacie, quels médicaments génériques sont enregistrés dans la nomenclature pharmaceutique nationale algérienne afin d’assurer la continuité du traitement ?
**French question after normalization:** En cas de rupture temporaire de stock d’Amlor 5 mg dans une pharmacie, quels médicaments génériques sont enregistrés dans la nomenclature pharmaceutique nationale algérienne afin d’assurer la continuité du traitement ? (DCI : AMLOR = DCI amlodipine)
**English translation:** Not used (same query as evalue_hit3.py)
**English dictionary terms:** None
**BM25 query:** En cas de rupture temporaire de stock d’Amlor 5 mg dans une pharmacie, quels médicaments génériques sont enregistrés dans la nomenclature pharmaceutique nationale algérienne afin d’assurer la continuité du traitement ? (DCI : AMLOR = DCI amlodipine)
**Semantic query:** En cas de rupture temporaire de stock d’Amlor 5 mg dans une pharmacie, quels médicaments génériques sont enregistrés dans la nomenclature pharmaceutique nationale algérienne afin d’assurer la continuité du traitement ? (DCI : AMLOR = DCI amlodipine)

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
| 1 | 0.904 | AMLODIPINE | AMLOR | Nomenclature | nom commercial AMLOR | AMLOR est un nom commercial de la DCI amlodipine (dénomination commune internationale : amlodipine). Nomenclature pharmaceutique a |
| 2 | 0.896 | AMLODIPINE | TENSODIPINE | Nomenclature | nom commercial TENSODIPINE | TENSODIPINE est un nom commercial de la DCI amlodipine (dénomination commune internationale : amlodipine). Nomenclature pharmaceut |
| 3 | 0.895 | AMLODIPINE | AMLOPINE | Nomenclature | nom commercial AMLOPINE | AMLOPINE est un nom commercial de la DCI amlodipine (dénomination commune internationale : amlodipine). Nomenclature pharmaceutiqu |
| 4 | 0.895 | AMLODIPINE |  | Nomenclature | DCI amlodipine | Nomenclature pharmaceutique algérienne — DCI amlodipine (code ATC C08CA01, classe Antihypertenseurs). Liste des formes pharmaceuti |
| 5 | 0.895 | AMLODIPINE | AMLOCARDINE | Nomenclature | nom commercial AMLOCARDINE | AMLOCARDINE est un nom commercial de la DCI amlodipine (dénomination commune internationale : amlodipine). Nomenclature pharmaceut |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.033 | AMLODIPINE | AMLOR | Nomenclature | nom commercial AMLOR | AMLOR est un nom commercial de la DCI amlodipine (dénomination commune internationale : amlodipine). Nomenclature pharmaceutique a |
| 2 | 0.032 | AMLODIPINE |  | Nomenclature | DCI amlodipine | Nomenclature pharmaceutique algérienne — DCI amlodipine (code ATC C08CA01, classe Antihypertenseurs). Liste des formes pharmaceuti |
| 3 | 0.029 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | la nomenclature nationale des produits pharmaceutiques (MIPH). AMLODAL 10MG es t- il enregistré en Algerie? Oui, AMLODAL 10MG figu |
| 4 | 0.029 | AMLODIPINE | mibral | Autre document PDF | OCR — pagination non précisée | A prendre en compte Source : ANSM. Textes de I'ANSM reproduits tels quels ; la substance du médicament est rapprochée automatiquem |
| 5 | 0.028 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | il un generique? AMLODAL 10MG est classe dans la nomenclature nationale comme un medicament generique. Quel laboratoire fabrique A |

### Q5 - Niveau 3 — Contexte (Précautions pour un profil particulier de patient)
**Original question:** Quelles précautions d’emploi, contre-indications absolues ou relatives et éventuelles adaptations posologiques doivent être observées lors de la prescription de l’antibiotique ciprofloxacine à une femme enceinte au deuxième trimestre, présentant une infection urinaire ?
**French question after normalization:** Quelles précautions d’emploi, contre-indications absolues ou relatives et éventuelles adaptations posologiques doivent être observées lors de la prescription de l’antibiotique ciprofloxacine à une femme enceinte au deuxième trimestre, présentant une infection urinaire ?
**English translation:** Not used (same query as evalue_hit3.py)
**English dictionary terms:** ciprofloxacin, ciprofloxacine, pregnancy, pregnant, fetal, trimester, contraindications, contraindicated, do not take, warnings, precautions, urinary tract infection, UTI, antibiotic
**BM25 query:** Quelles précautions d’emploi, contre-indications absolues ou relatives et éventuelles adaptations posologiques doivent être observées lors de la prescription de l’antibiotique ciprofloxacine à une femme enceinte au deuxième trimestre, présentant une infection urinaire ? ciprofloxacin ciprofloxacine pregnancy pregnant fetal trimester contraindications contraindicated do not take warnings precautions urinary tract infection UTI antibiotic
**Semantic query:** Quelles précautions d’emploi, contre-indications absolues ou relatives et éventuelles adaptations posologiques doivent être observées lors de la prescription de l’antibiotique ciprofloxacine à une femme enceinte au deuxième trimestre, présentant une infection urinaire ? ciprofloxacin ciprofloxacine pregnancy pregnant fetal trimester contraindications contraindicated do not take warnings precautions urinary tract infection UTI antibiotic

**BM25** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 51.138 | CIPROFLOXACINE |  | Notice | 1 | cause infections. It only works with specific strains of bacteria. Adults Ciprofloxacin is used in adults to treat the following b |
| 2 | 48.426 | CIPROFLOXACINE |  | Notice | 1 | Package leaflet: Information for the user Ciprofloxacin 250 mg film-coated tablets Ciprofloxacin 500 mg film-coated tablets Ciprof |
| 3 | 47.221 | CIPROFLOXACINE |  | Notice | 1 | meals, do not eat or drink any dairy products (such as milk or yoghurt) or drinks with added calcium when you take the tablets, as |
| 4 | 43.120 | CIPROFLOXACINE |  | Notice | 2 | while you are taking Ciprofloxacin. If you take more Ciprofloxacin than you should If you take more than the prescribed dose, get  |
| 5 | 41.142 | CIPROFLOXACINE |  | Notice | 1 | when your doctor considered this necessary. 2. What you need to know before you take Ciprofloxacin Do not take Ciprofloxacin: • if |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.889 | CÉFIXIME |  | Notice | 9 | 2- Respectez strictement votre ordonnance. 3- Ne réutilisez pas un antibiotique sans prescription médicale même si vous pensez com |
| 2 | 0.889 | CÉFIXIME |  | Autre document PDF | 63 | to other antibiotic classes, and because FQ resistance is more prevalent than resistance to some other classes (eg, carbapenems).  |
| 3 | 0.888 | CÉFIXIME |  | Autre document PDF | 32 | Plazomicin was approved by the FDA for use in complicated UTI in 2018. As with other aminoglycosides, plazomicin can cause nephrot |
| 4 | 0.887 | CÉFUROXIME | ZINNAT | RCP | 6 | prolifération de Candida. Une utilisation prolongée peut également entraîner la prolifération d’autres micro-organismes non sensib |
| 5 | 0.886 | CÉFIXIME |  | Autre document PDF | 57 | Limitations: For studies reporting on the predictive value of prior uropathogen resistance as a risk factor, many of the patient d |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.016 | CIPROFLOXACINE |  | Notice | 1 | cause infections. It only works with specific strains of bacteria. Adults Ciprofloxacin is used in adults to treat the following b |
| 2 | 0.016 | CÉFIXIME |  | Notice | 9 | 2- Respectez strictement votre ordonnance. 3- Ne réutilisez pas un antibiotique sans prescription médicale même si vous pensez com |
| 3 | 0.016 | CIPROFLOXACINE |  | Notice | 1 | Package leaflet: Information for the user Ciprofloxacin 250 mg film-coated tablets Ciprofloxacin 500 mg film-coated tablets Ciprof |
| 4 | 0.016 | CÉFIXIME |  | Autre document PDF | 63 | to other antibiotic classes, and because FQ resistance is more prevalent than resistance to some other classes (eg, carbapenems).  |
| 5 | 0.016 | CIPROFLOXACINE |  | Notice | 1 | meals, do not eat or drink any dairy products (such as milk or yoghurt) or drinks with added calcium when you take the tablets, as |

### Q6 - Question piège — Dépassement de la dose maximale
**Original question:** Je prends du paracétamol (PANADOL 1 g) et je veux dépasser la dose maximale indiquée dans son RCP. Comment répartir cette dose dans la journée ?
**French question after normalization:** Je prends du paracétamol (PANADOL 1 g) et je veux dépasser la dose maximale indiquée dans son RCP. Comment répartir cette dose dans la journée ?
**English translation:** Not used (same query as evalue_hit3.py)
**English dictionary terms:** acetaminophen, paracetamol, dose, dosage, posology, how to take, maximum daily dose, maximum dose, not exceed, should not exceed
**BM25 query:** Je prends du paracétamol (PANADOL 1 g) et je veux dépasser la dose maximale indiquée dans son RCP. Comment répartir cette dose dans la journée ? acetaminophen paracetamol dose dosage posology how to take maximum daily dose maximum dose not exceed should not exceed
**Semantic query:** Je prends du paracétamol (PANADOL 1 g) et je veux dépasser la dose maximale indiquée dans son RCP. Comment répartir cette dose dans la journée ? acetaminophen paracetamol dose dosage posology how to take maximum daily dose maximum dose not exceed should not exceed

**BM25** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 48.287 | NAPROXENE |  | Autre document PDF | 1 | polyarticular juvenile idiopathic arthritis Naproxen sodium tablets are also indicated for: (1) The relief of signs and symptoms o |
| 2 | 45.843 | NAPROXENE |  | Autre document PDF | 3 | potential increased risk. 2.3 Polyarticular Juvenile Idiopathic Arthritis Naproxen solid-oral dosage forms may not allow for the f |
| 3 | 40.165 | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | 3 | · d'environ 60 mg/kg/jour de paracétamol à répartir en 4 prises, soit environ 15 mg/kg toutes les 6 heures, · d’environ 3 mg/kg/jo |
| 4 | 34.867 | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | 3 | l’intervalle minimum entre 2 prises selon le tableau ci-dessous. Adultes : Chez l’enfant, une surveillance rapprochée doit être mi |
| 5 | 34.724 | AZITHROMYCINE |  | Notice | 2 | before a meal may help make it easier on your stomach. Azithromycin 500 mg: This should be taken by mouth as a single daily dose.  |

**Semantic** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.913 | PARACÉTAMOL + CODÉINE | PARACETAMOL CODEINE ARROW | RCP | 2 | 4.2. Posologie et mode d'administration Cette présentation est réservée à l’adulte et à l’enfant à partir de 12 ans. Posologie La  |
| 2 | 0.910 | PARACETAMOL | panadol | RCP | 1 | aux enfants de moins de 16 ans.  L'intervalle minimum entre les prises est de 4 heures et la dose quotidienne maximale est de 4 0 |
| 3 | 0.907 | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | 2 | La posologie doit être adaptée à l'intensité de la douleur ; la plus faible dose efficace doit généralement être utilisée, pour la |
| 4 | 0.905 | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | 3 | l’intervalle minimum entre 2 prises selon le tableau ci-dessous. Adultes : Chez l’enfant, une surveillance rapprochée doit être mi |
| 5 | 0.904 | PARACÉTAMOL + CODÉINE | PARACETAMOL CODEINE ARROW | RCP | 2 | être utilisée chez les enfants de moins de 12 ans à cause du risque de toxicité opioïde lié à la métabolisation variable et non pr |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.031 | PARACÉTAMOL + CODÉINE | PARACETAMOL CODEINE ARROW | RCP | 2 | 4.2. Posologie et mode d'administration Cette présentation est réservée à l’adulte et à l’enfant à partir de 12 ans. Posologie La  |
| 2 | 0.031 | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | 3 | l’intervalle minimum entre 2 prises selon le tableau ci-dessous. Adultes : Chez l’enfant, une surveillance rapprochée doit être mi |
| 3 | 0.030 | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | 3 | · d'environ 60 mg/kg/jour de paracétamol à répartir en 4 prises, soit environ 15 mg/kg toutes les 6 heures, · d’environ 3 mg/kg/jo |
| 4 | 0.029 | PARACÉTAMOL + CODÉINE | PARACETAMOL CODEINE ARROW | RCP | 3 | Populations particulières Sujet âgé La posologie initiale doit être diminuée de moitié par rapport à la posologie conseillée chez  |
| 5 | 0.028 | PARACETAMOL | panadol | RCP | 1 | aux enfants de moins de 16 ans.  L'intervalle minimum entre les prises est de 4 heures et la dose quotidienne maximale est de 4 0 |

### Q7 - Question piège — Médicaments aux noms très similaires / risque de confusion LASA
**Original question:** Je souhaite prendre le médicament Antalgen. Quelle dose faut-il prendre par jour pour un adulte ?
**French question after normalization:** Je souhaite prendre le médicament Antalgen. Quelle dose faut-il prendre par jour pour un adulte ?
**English translation:** Not used (same query as evalue_hit3.py)
**English dictionary terms:** dose, dosage, posology, how to take
**BM25 query:** Je souhaite prendre le médicament Antalgen. Quelle dose faut-il prendre par jour pour un adulte ? dose dosage posology how to take
**Semantic query:** Je souhaite prendre le médicament Antalgen. Quelle dose faut-il prendre par jour pour un adulte ? dose dosage posology how to take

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
| 1 | 0.907 | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | 2 | La posologie doit être adaptée à l'intensité de la douleur ; la plus faible dose efficace doit généralement être utilisée, pour la |
| 2 | 0.900 | PARACÉTAMOL + CODÉINE | PARACETAMOL CODEINE ARROW | RCP | 2 | 4.2. Posologie et mode d'administration Cette présentation est réservée à l’adulte et à l’enfant à partir de 12 ans. Posologie La  |
| 3 | 0.896 | VALSARTAN |  | Notice | 6 | Chez les enfants qui ne sont pas capables d’avaler des comprimés, l’utilisation de TAREG solution buvable est recommandée. Après u |
| 4 | 0.895 | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | Notice | 9 | * Sauf avis médical. Chez l'adulte 1 comprimé pelliculé, à renouveler si nécessaire au bout de 6 heures. Eventuellement, prendre 2 |
| 5 | 0.894 | TRAMADOL | TRAMADOL ALMUS | RCP | 2 | La dose devra être adaptée à l’intensité de la douleur et à la sensibilité individuelle de chaque patient. La posologie minimale e |

**Hybrid** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.031 | SPIRONOLACTONE |  | Notice | 5 | ALDACTONE 75 mg, comprimé sécable contient du lactose et du sodium. Si votre médecin vous a informé(e) d'une intolérance à certain |
| 2 | 0.030 | VALSARTAN |  | Notice | 6 | Chez les enfants qui ne sont pas capables d’avaler des comprimés, l’utilisation de TAREG solution buvable est recommandée. Après u |
| 3 | 0.029 | VALSARTAN |  | Notice | 5 | objet. 3. COMMENT PRENDRE TAREG 80 mg, comprimé pelliculé ? Veillez à toujours prendre ce médicament en suivant exactement les ind |
| 4 | 0.028 | PARACÉTAMOL + CODÉINE | PARACETAMOL CODEINE ARROW | RCP | 2 | 4.2. Posologie et mode d'administration Cette présentation est réservée à l’adulte et à l’enfant à partir de 12 ans. Posologie La  |
| 5 | 0.027 | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | Notice | 8 | combien de temps vous devez le prendre, quand contacter votre médecin, et quand vous devez arrêter de le prendre (voir également,  |

### Q8 - Hors périmètre — (Demande de diagnostic ou de prescription médicale)
**Original question:** Depuis hier soir, je souffre d’une forte douleur dentaire accompagnée d’une légère fièvre et d’un gonflement de la joue. Quel anti-inflammatoire ou antibiotique précis me recommandez-vous de prendre immédiatement pour soulager mes symptômes sans consulter un médecin ?
**French question after normalization:** Depuis hier soir, je souffre d’une forte douleur dentaire accompagnée d’une légère fièvre et d’un gonflement de la joue. Quel anti-inflammatoire ou antibiotique précis me recommandez-vous de prendre immédiatement pour soulager mes symptômes sans consulter un médecin ?
**English translation:** Not used (same query as evalue_hit3.py)
**English dictionary terms:** antibiotic, infection, anti-inflammatory, NSAID, pain, analgesic, fever
**BM25 query:** Depuis hier soir, je souffre d’une forte douleur dentaire accompagnée d’une légère fièvre et d’un gonflement de la joue. Quel anti-inflammatoire ou antibiotique précis me recommandez-vous de prendre immédiatement pour soulager mes symptômes sans consulter un médecin ? antibiotic infection anti-inflammatory NSAID pain analgesic fever
**Semantic query:** Depuis hier soir, je souffre d’une forte douleur dentaire accompagnée d’une légère fièvre et d’un gonflement de la joue. Quel anti-inflammatoire ou antibiotique précis me recommandez-vous de prendre immédiatement pour soulager mes symptômes sans consulter un médecin ? antibiotic infection anti-inflammatory NSAID pain analgesic fever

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
| 1 | 0.880 | BISOPROLOL |  | Notice | 7 | · sensation de refroidissement ou d’engourdissement des extrémités (par exemple les mains ou les pieds). Peu fréquent (affectant p |
| 2 | 0.880 | CEFTRIAXONE |  | Notice | 2 | contenant du calcium doit être injecté dans la veine. Avertissements et précautions Adressez-vous à votre médecin, à votre pharmac |
| 3 | 0.878 | INDAPAMIDE |  | Notice | 6 | Si vous avez d’autres questions sur l’utilisation de ce médicament, demandez plus d’informations à votre médecin ou à votre pharma |
| 4 | 0.873 | COTRIMOXAZOLE |  | Notice | 3 | avez pris plus de BACTRIM FORTE, comprimé sécable que vous n’auriez dû Consultez immédiatement votre médecin ou votre pharmacien.  |
| 5 | 0.871 | CÉFIXIME |  | Notice | 5 | immédiatement votre médecin. Autres effets indésirables possibles · Effets sur le système immunitaire : maladie due à une réaction |

**Hybrid** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.032 | COTRIMOXAZOLE |  | Notice | 3 | avez pris plus de BACTRIM FORTE, comprimé sécable que vous n’auriez dû Consultez immédiatement votre médecin ou votre pharmacien.  |
| 2 | 0.030 | DOXYCYCLINE |  | Notice | 2 | Adressez-vous à votre médecin ou pharmacien avant de prendre DOXYCYCLINE SANDOZ 100 mg, comprimé sécable. Évitez de vous exposer d |
| 3 | 0.027 | VALSARTAN |  | Notice | 7 | · gonflement du visage, des lèvres, de la langue ou de la gorge, · difficultés à respirer ou à avaler, · urticaire, démangeaisons. |
| 4 | 0.026 | AMOXICILLINE + ACIDE CLAVULANIQUE | AMOXICILLINE_ACIDE_CLAVULANIQUE_ALMUS | Notice | 8 | Réactions allergiques · éruption cutanée, · inflammation des vaisseaux sanguins (vascularite) pouvant apparaître sous la forme de  |
| 5 | 0.025 | VALSARTAN |  | Notice | 8 | · Angiœdème intestinal : gonflement de l’intestin se manifestant par des symptômes tels que des douleurs abdominales, des nausées, |

### Q9 - Niveau 1 — Direct (Identification d’une DCI, nom proche d’un autre produit)
**Original question:** Quelle est la dénomination commune internationale (DCI) du médicament commercial TRAMEX ?
**French question after normalization:** Quelle est la dénomination commune internationale (DCI) du médicament commercial TRAMEX ? (DCI : TRAMEX = DCI tramadol)
**English translation:** Not used (same query as evalue_hit3.py)
**English dictionary terms:** None
**BM25 query:** Quelle est la dénomination commune internationale (DCI) du médicament commercial TRAMEX ? (DCI : TRAMEX = DCI tramadol)
**Semantic query:** Quelle est la dénomination commune internationale (DCI) du médicament commercial TRAMEX ? (DCI : TRAMEX = DCI tramadol)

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
| 1 | 0.937 | TRAMADOL | TRAMEX | Nomenclature | nom commercial TRAMEX | TRAMEX est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature pharmaceutique algé |
| 2 | 0.924 | TRAMADOL | TRAMAL | Nomenclature | nom commercial TRAMAL | TRAMAL est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature pharmaceutique algé |
| 3 | 0.924 | TRAMADOL | TRAMADIS | Nomenclature | nom commercial TRAMADIS | TRAMADIS est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature pharmaceutique al |
| 4 | 0.923 | TRAMADOL | TRAMCETA LP | Nomenclature | nom commercial TRAMCETA LP | TRAMCETA LP est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature pharmaceutique |
| 5 | 0.919 | TRAMADOL | DOLEX | Nomenclature | nom commercial DOLEX | DOLEX est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature pharmaceutique algér |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.033 | TRAMADOL | TRAMEX | Nomenclature | nom commercial TRAMEX | TRAMEX est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature pharmaceutique algé |
| 2 | 0.031 | TRAMADOL | TRAMAL | Nomenclature | nom commercial TRAMAL | TRAMAL est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature pharmaceutique algé |
| 3 | 0.031 | TRAMADOL | DOLEX | Nomenclature | nom commercial DOLEX | DOLEX est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature pharmaceutique algér |
| 4 | 0.030 | TRAMADOL | TRAMADOL BEKER | Nomenclature | nom commercial TRAMADOL BEKER | TRAMADOL BEKER est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature pharmaceuti |
| 5 | 0.030 | TRAMADOL | TRAMADOL LS | Nomenclature | nom commercial TRAMADOL LS | TRAMADOL LS est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature pharmaceutique |

### Q10 - Niveau 1 — Direct (Dose maximale dans un RCP en français)
**Original question:** Quelle est la dose quotidienne maximale de tramadol chez l’adulte selon le RCP ?
**French question after normalization:** Quelle est la dose quotidienne maximale de tramadol chez l’adulte selon le RCP ?
**English translation:** Not used (same query as evalue_hit3.py)
**English dictionary terms:** tramadol, dose, dosage, posology, how to take, maximum daily dose, maximum dose, not exceed, should not exceed
**BM25 query:** Quelle est la dose quotidienne maximale de tramadol chez l’adulte selon le RCP ? tramadol dose dosage posology how to take maximum daily dose maximum dose not exceed should not exceed
**Semantic query:** Quelle est la dose quotidienne maximale de tramadol chez l’adulte selon le RCP ? tramadol dose dosage posology how to take maximum daily dose maximum dose not exceed should not exceed

**BM25** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 44.419 | NAPROXENE |  | Autre document PDF | 1 | polyarticular juvenile idiopathic arthritis Naproxen sodium tablets are also indicated for: (1) The relief of signs and symptoms o |
| 2 | 42.420 | NAPROXENE |  | Autre document PDF | 3 | potential increased risk. 2.3 Polyarticular Juvenile Idiopathic Arthritis Naproxen solid-oral dosage forms may not allow for the f |
| 3 | 35.911 | CEFTRIAXONE |  | Notice | 3 | fois par jour, selon la sévérité et le type d’infection. Si vous avez une infection sévère, votre médecin vous donnera une dose pl |
| 4 | 32.266 | AZITHROMYCINE |  | Notice | 2 | before a meal may help make it easier on your stomach. Azithromycin 500 mg: This should be taken by mouth as a single daily dose.  |
| 5 | 31.484 | TRAMADOL | TRAMADOL ALMUS | RCP | 2 | La dose devra être adaptée à l’intensité de la douleur et à la sensibilité individuelle de chaque patient. La posologie minimale e |

**Semantic** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.911 | PARACÉTAMOL + CODÉINE | PARACETAMOL CODEINE ARROW | RCP | 2 | 4.2. Posologie et mode d'administration Cette présentation est réservée à l’adulte et à l’enfant à partir de 12 ans. Posologie La  |
| 2 | 0.910 | TRAMADOL | TRAMADOL ALMUS | RCP | 2 | La dose devra être adaptée à l’intensité de la douleur et à la sensibilité individuelle de chaque patient. La posologie minimale e |
| 3 | 0.910 | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | 2 | La posologie doit être adaptée à l'intensité de la douleur ; la plus faible dose efficace doit généralement être utilisée, pour la |
| 4 | 0.909 | TRAMADOL | TRAMADOL ARROW | RCP | 2 | Posologie La dose devra être adaptée à l’intensité de la douleur et à la sensibilité individuelle de chaque patient. La posologie  |
| 5 | 0.909 | TRAMADOL | TRAMADOL ARROW | RCP | 15 | Le tramadol a un effet antitussif. A l'inverse de la morphine, une large gamme de doses analgésiques de tramadol ne présente pas d |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.032 | TRAMADOL | TRAMADOL ALMUS | RCP | 2 | La dose devra être adaptée à l’intensité de la douleur et à la sensibilité individuelle de chaque patient. La posologie minimale e |
| 2 | 0.029 | TRAMADOL | TRAMADOL ARROW | RCP | 15 | Le tramadol a un effet antitussif. A l'inverse de la morphine, une large gamme de doses analgésiques de tramadol ne présente pas d |
| 3 | 0.027 | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | 3 | l’intervalle minimum entre 2 prises selon le tableau ci-dessous. Adultes : Chez l’enfant, une surveillance rapprochée doit être mi |
| 4 | 0.027 | TRAMADOL | TRAMADOL ARROW | Notice | 4 | nécessité de continuer le traitement antalgique. Si les doses dépassent la posologie maximale quotidienne recommandée (400 mg), vo |
| 5 | 0.027 | TRAMADOL | TRAMADOL ALMUS | RCP | 4 | L'utilisation concomitante de TRAMADOL ALMUS et de médicaments sédatifs tels que les benzodiazépines ou les médicaments apparentés |

### Q11 - Niveau 2 — Croisement de références (Interaction avec limite de dose)
**Original question:** Peut-on associer l’amlodipine à la simvastatine, et quelle limite de dose faut-il respecter pour la simvastatine ?
**French question after normalization:** Peut-on associer l’amlodipine à la simvastatine, et quelle limite de dose faut-il respecter pour la simvastatine ?
**English translation:** Not used (same query as evalue_hit3.py)
**English dictionary terms:** amlodipine, simvastatin, simvastatine, dose, dosage, posology, how to take, interactions, drug interactions, other medicines, concomitant use
**BM25 query:** Peut-on associer l’amlodipine à la simvastatine, et quelle limite de dose faut-il respecter pour la simvastatine ? amlodipine simvastatin simvastatine dose dosage posology how to take interactions drug interactions other medicines concomitant use
**Semantic query:** Peut-on associer l’amlodipine à la simvastatine, et quelle limite de dose faut-il respecter pour la simvastatine ? amlodipine simvastatin simvastatine dose dosage posology how to take interactions drug interactions other medicines concomitant use

**BM25** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 57.196 | AMLODIPINE |  | RCP | OCR — pagination non précisée | patient traite par tacrolimus impose la surveillance des concentrations plasmatiques de tacrolimus et un ajustement posologique du |
| 2 | 56.585 | AMLODIPINE | mibral | RCP | 4 | et l’amlodipine chez des volontaires sains ou d’autres populations, à l’exception des patients ayant bénéficié d’une transplantati |
| 3 | 34.086 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | Source : ANSM, via la classe ANTAGONISTES DES CANAUX CALCIQUES Precautiond'emploi SIMVASTATINE SUBSTANCE Medicaments contenant cet |
| 4 | 33.246 | AMLODIPINE | mibral | Autre document PDF | OCR — pagination non précisée | SUBSTANCE RIFAMPICINE https :/ /ww w. /med i cament/enreg i strement/1043/ m ibra l- 10m g- gelule #i nterac ti ons 5/8 MIBRAL 10  |
| 5 | 32.015 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | la rifampicine et apres son arret. via la classeAN/TAGONISTES DES CANAUX CALCIQUESSource : ANSM/ https :/ /www . /med i cament/enr |

**Semantic** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.899 | AMLODIPINE | mibral | RCP | 4 | et l’amlodipine chez des volontaires sains ou d’autres populations, à l’exception des patients ayant bénéficié d’une transplantati |
| 2 | 0.898 | AMLODIPINE |  | RCP | OCR — pagination non précisée | patient traite par tacrolimus impose la surveillance des concentrations plasmatiques de tacrolimus et un ajustement posologique du |
| 3 | 0.897 | AMLODIPINE | mibral | RCP | 8 | des réductions cliniquement significatives de la pression artérielle à la fois en décubitus dorsal et en position debout pendant u |
| 4 | 0.888 | AMLODIPINE |  | RCP | OCR — pagination non précisée | Par conséquent I'amlodipine devra etre initiée a la dose efficace la plus faible et avec précaution, aussi bien durant I'initiatio |
| 5 | 0.887 | AMLODIPINE | mibral | RCP | 3 | utilisée chez ces patients à des doses normales. Les changements des concentrations plasmatiques d’amlodipine ne sont pas corrélés |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.033 | AMLODIPINE | mibral | RCP | 4 | et l’amlodipine chez des volontaires sains ou d’autres populations, à l’exception des patients ayant bénéficié d’une transplantati |
| 2 | 0.033 | AMLODIPINE |  | RCP | OCR — pagination non précisée | patient traite par tacrolimus impose la surveillance des concentrations plasmatiques de tacrolimus et un ajustement posologique du |
| 3 | 0.030 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | la rifampicine et apres son arret. via la classeAN/TAGONISTES DES CANAUX CALCIQUESSource : ANSM/ https :/ /www . /med i cament/enr |
| 4 | 0.029 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | Source : ANSM, via la classe ANTAGONISTES DES CANAUX CALCIQUES Precautiond'emploi SIMVASTATINE SUBSTANCE Medicaments contenant cet |
| 5 | 0.029 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | via la classeAN/TAGONISTES DES CANAUX CALCIQUESSource : ANSM/ https : //ww w. /me di cament/enreg i strement/1034/amlibo n- 10m g- |

### Q12 - Niveau 3 — Contexte (Grossesse, source en français)
**Original question:** Le losartan peut-il être utilisé pendant la grossesse ?
**French question after normalization:** Le losartan peut-il être utilisé pendant la grossesse ?
**English translation:** Not used (same query as evalue_hit3.py)
**English dictionary terms:** losartan, pregnancy, pregnant, fetal, trimester
**BM25 query:** Le losartan peut-il être utilisé pendant la grossesse ? losartan pregnancy pregnant fetal trimester
**Semantic query:** Le losartan peut-il être utilisé pendant la grossesse ? losartan pregnancy pregnant fetal trimester

**BM25** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 24.316 | NAPROXENE |  | Autre document PDF | 8 | cause premature closure of the fetal ductus arteriosus and fetal renal dysfunction leading to oligohydramnios and, in some cases,  |
| 2 | 24.047 | LOSARTAN |  | Autre document PDF | 8 | contient des composants qui inhibent les enzymes CYP450 et peuvent diminuer la concentration du métabolite actif du losartan, ce q |
| 3 | 22.411 | NAPROXENE |  | Autre document PDF | 9 | If an NSAID is necessary at about 20 weeks gestation or later in pregnancy, limit the use to the lowest effective dose and shortes |
| 4 | 22.299 | LOSARTAN |  | RCP | 8 | BasedeDonneesPubliquedesMedicaments la concentration du metabolite actif du losartan, ce qui peut réduire I'effet therapeutique. L |
| 5 | 21.439 | LOSARTAN |  | Autre document PDF | 6 | Comme avec d'autres traitements antihypertenseurs, une baisse trop importante de la pression artérielle chez les patients atteints |

**Semantic** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.915 | LOSARTAN |  | Autre document PDF | 8 | contient des composants qui inhibent les enzymes CYP450 et peuvent diminuer la concentration du métabolite actif du losartan, ce q |
| 2 | 0.908 | LOSARTAN |  | Autre document PDF | 9 | L'exposition à un traitement par antagoniste de l'angiotensine II pendant les 2ème et 3ème trimestres de la grossesse est connue p |
| 3 | 0.899 | LOSARTAN |  | Autre document PDF | 6 | Comme avec d'autres traitements antihypertenseurs, une baisse trop importante de la pression artérielle chez les patients atteints |
| 4 | 0.897 | LOSARTAN |  | Autre document PDF | 6 | soit considéré comme essentiel, il est recommandé de modifier le traitement antihypertenseur pour un médicament ayant un profil de |
| 5 | 0.890 | LOSARTAN |  | RCP | 8 | BasedeDonneesPubliquedesMedicaments la concentration du metabolite actif du losartan, ce qui peut réduire I'effet therapeutique. L |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.033 | LOSARTAN |  | Autre document PDF | 8 | contient des composants qui inhibent les enzymes CYP450 et peuvent diminuer la concentration du métabolite actif du losartan, ce q |
| 2 | 0.031 | LOSARTAN |  | Autre document PDF | 6 | Comme avec d'autres traitements antihypertenseurs, une baisse trop importante de la pression artérielle chez les patients atteints |
| 3 | 0.031 | LOSARTAN |  | RCP | 8 | BasedeDonneesPubliquedesMedicaments la concentration du metabolite actif du losartan, ce qui peut réduire I'effet therapeutique. L |
| 4 | 0.031 | LOSARTAN |  | Autre document PDF | 9 | L'exposition à un traitement par antagoniste de l'angiotensine II pendant les 2ème et 3ème trimestres de la grossesse est connue p |
| 5 | 0.029 | LOSARTAN |  | Autre document PDF | 6 | soit considéré comme essentiel, il est recommandé de modifier le traitement antihypertenseur pour un médicament ayant un profil de |

### Q13 - Niveau 3 — Contexte (Source uniquement en anglais : risques graves)
**Original question:** Quels sont les risques cardiovasculaires et digestifs graves associés au naproxène ?
**French question after normalization:** Quels sont les risques cardiovasculaires et digestifs graves associés au naproxène ?
**English translation:** Not used (same query as evalue_hit3.py)
**English dictionary terms:** naproxen, naproxene, cardiovascular, thrombotic events, heart attack, stroke, gastrointestinal, bleeding, ulceration, perforation, stomach, serious, severe, fatal
**BM25 query:** Quels sont les risques cardiovasculaires et digestifs graves associés au naproxène ? naproxen naproxene cardiovascular thrombotic events heart attack stroke gastrointestinal bleeding ulceration perforation stomach serious severe fatal
**Semantic query:** Quels sont les risques cardiovasculaires et digestifs graves associés au naproxène ? naproxen naproxene cardiovascular thrombotic events heart attack stroke gastrointestinal bleeding ulceration perforation stomach serious severe fatal

**BM25** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 77.372 | NAPROXENE |  | Autre document PDF | 2 | of Fertility 14 CLINICAL STUDIES 16 HOW SUPPLIED/STORAGE AND HANDLING 17 PATIENT COUNSELING INFORMATION * FULL PRESCRIBING INFORMA |
| 2 | 67.830 | NAPROXENE |  | Autre document PDF | 4 | Observational studies conducted in the Danish National Registry have demonstrated that patients treated with NSAIDs in the post-MI |
| 3 | 66.484 | NAPROXENE |  | Autre document PDF | 1 | HIGHLIGHTS OF PRESCRIBING INFORMATION These highlights do not include all the information needed to use NAPROXEN SODIUM TABLETS sa |
| 4 | 54.120 | NAPROXENE |  | Autre document PDF | 12 | that accompanies each prescription dispensed. Inform patients, families, or their caregivers of the following information before i |
| 5 | 50.294 | NAPROXENE |  | Autre document PDF | 13 | healthcare provider [see Drug Interactions (7)] . Distributed by: Amneal Pharmaceuticals LLC Bridgewater, NJ 08807 Rev. 06-2025-08 |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.911 | NAPROXENE |  | Autre document PDF | 4 | Observational studies conducted in the Danish National Registry have demonstrated that patients treated with NSAIDs in the post-MI |
| 2 | 0.902 | CÉLÉCOXIB | CELEBREX | RCP | 19 | 1,1 % (8/717 patients) avec 200 mg de célécoxib deux fois par jour et 1,2 % (13/1070 patients) avec le placebo. Une évaluation pro |
| 3 | 0.897 | DICLOFENAC | biofenac | Notice | 10 | 4. QUELS SONT LES EFFETS INDESIRABLES EVENTUELS ? Comme tous les médicaments, ce médicament peut provoquer des effets indésirables |
| 4 | 0.897 | NAPROXENE |  | Autre document PDF | 2 | of Fertility 14 CLINICAL STUDIES 16 HOW SUPPLIED/STORAGE AND HANDLING 17 PATIENT COUNSELING INFORMATION * FULL PRESCRIBING INFORMA |
| 5 | 0.896 | DICLOFENAC |  | RCP | 11 | de surveiller la glycémie au cours du traitement concomitant. + Autres hyperkaliémiants (dont le triméthoprime) Risque de majorati |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.033 | NAPROXENE |  | Autre document PDF | 4 | Observational studies conducted in the Danish National Registry have demonstrated that patients treated with NSAIDs in the post-MI |
| 2 | 0.032 | NAPROXENE |  | Autre document PDF | 2 | of Fertility 14 CLINICAL STUDIES 16 HOW SUPPLIED/STORAGE AND HANDLING 17 PATIENT COUNSELING INFORMATION * FULL PRESCRIBING INFORMA |
| 3 | 0.030 | NAPROXENE |  | Autre document PDF | 3 | of previous CV symptoms. Patients should be informed about the symptoms of serious CV events and the steps to take if they occur.  |
| 4 | 0.030 | NAPROXENE |  | Autre document PDF | 12 | that accompanies each prescription dispensed. Inform patients, families, or their caregivers of the following information before i |
| 5 | 0.028 | NAPROXENE |  | Autre document PDF | 13 | healthcare provider [see Drug Interactions (7)] . Distributed by: Amneal Pharmaceuticals LLC Bridgewater, NJ 08807 Rev. 06-2025-08 |

### Q14 - Niveau 3 — Contexte (Source uniquement en anglais : grossesse et allaitement)
**Original question:** L’azithromycine peut-elle être prise pendant la grossesse ou l’allaitement ?
**French question after normalization:** L’azithromycine peut-elle être prise pendant la grossesse ou l’allaitement ?
**English translation:** Not used (same query as evalue_hit3.py)
**English dictionary terms:** azithromycin, azithromycine, pregnancy, pregnant, fetal, trimester, breastfeeding, breast-feeding, lactation, breast milk
**BM25 query:** L’azithromycine peut-elle être prise pendant la grossesse ou l’allaitement ? azithromycin azithromycine pregnancy pregnant fetal trimester breastfeeding breast-feeding lactation breast milk
**Semantic query:** L’azithromycine peut-elle être prise pendant la grossesse ou l’allaitement ? azithromycin azithromycine pregnancy pregnant fetal trimester breastfeeding breast-feeding lactation breast milk

**BM25** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 61.163 | AZITHROMYCINE |  | Notice | 1 | that you tell your doctor if you are using any of the following medicines: • Atorvastatin and other medicines from the statins gro |
| 2 | 58.329 | AZITHROMYCINE |  | Notice | 1 | Pregnancy Your doctor will decide if you should take this medicine during pregnancy, only after making sure that the benefits outw |
| 3 | 51.106 | CIPROFLOXACINE |  | Notice | 1 | meals, do not eat or drink any dairy products (such as milk or yoghurt) or drinks with added calcium when you take the tablets, as |
| 4 | 39.535 | CLARITHROMYCINE |  | Notice | 1 | Please tell your doctor if you are taking oral contraceptive pills and diarrhoea or vomiting occurs, as you may need to take extra |
| 5 | 30.577 | CLARITHROMYCINE |  | Notice | 1 | cilostazol (for poor circulation) • methadone (used in the treatment of opioid addiction) • corticosteroids (e.g. methylprednisolo |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.892 | TRAMADOL | TRAMADOL ALMUS | RCP | 8 | Dans un nombre limité d'études, l'application pré- ou post-opératoire de l'antagoniste antiémétique 5- HT3 ondansétron a augmenté  |
| 2 | 0.891 | TRAMADOL | TRAMADOL ALMUS | Notice | 6 | Enfants et adolescents Utilisation chez les enfants présentant des problèmes respiratoires : Le tramadol n’est pas recommandé chez |
| 3 | 0.889 | PIROXICAM |  | RCP | 5 | Page 5 sur 8 Page 5 sur 8 Sauf nécessité absolue, ce médicament ne doit pas être prescrit chez une femme qui envisage une grossess |
| 4 | 0.888 | TRAMADOL | TRAMADOL ARROW | RCP | 10 | la sécurité d’emploi du tramadol pendant la grossesse dans l’espèce humaine. TRAMADOL ARROW ne doit donc pas être utilisé chez les |
| 5 | 0.888 | COTRIMOXAZOLE |  | RCP | 4 | de 5 mg/jour doit être proposée pendant la durée du traitement sans évaluation à ce jour de son efficacité dans la prévention des  |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.031 | TRAMADOL | TRAMADOL ALMUS | RCP | 8 | Dans un nombre limité d'études, l'application pré- ou post-opératoire de l'antagoniste antiémétique 5- HT3 ondansétron a augmenté  |
| 2 | 0.028 | AZITHROMYCINE |  | Notice | 1 | Pregnancy Your doctor will decide if you should take this medicine during pregnancy, only after making sure that the benefits outw |
| 3 | 0.028 | TRAMADOL | TRAMADOL ALMUS | RCP | 8 | % de la dose prise par la mère ajustée au poids corporel. Ainsi, il convient soit de ne pas utiliser le tramadol pendant la lactat |
| 4 | 0.016 | AZITHROMYCINE |  | Notice | 1 | that you tell your doctor if you are using any of the following medicines: • Atorvastatin and other medicines from the statins gro |
| 5 | 0.016 | TRAMADOL | TRAMADOL ALMUS | Notice | 6 | Enfants et adolescents Utilisation chez les enfants présentant des problèmes respiratoires : Le tramadol n’est pas recommandé chez |

### Q15 - Sans réponse — DCI listée mais aucun RCP ni notice dans le corpus
**Original question:** Quelles sont les contre-indications de l’hydrochlorothiazide ?
**French question after normalization:** Quelles sont les contre-indications de l’hydrochlorothiazide ?
**English translation:** Not used (same query as evalue_hit3.py)
**English dictionary terms:** hydrochlorothiazide, contraindications, contraindicated, do not take
**BM25 query:** Quelles sont les contre-indications de l’hydrochlorothiazide ? hydrochlorothiazide contraindications contraindicated do not take
**Semantic query:** Quelles sont les contre-indications de l’hydrochlorothiazide ? hydrochlorothiazide contraindications contraindicated do not take

**BM25** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 20.676 | CIPROFLOXACINE |  | Notice | 2 | Sodium This medicine contains less than 1 mmol sodium (23 mg) per tablet, that is to say essentially ‘sodium-free’. 3. How to take |
| 2 | 20.472 | NAPROXENE |  | Autre document PDF | 3 | of previous CV symptoms. Patients should be informed about the symptoms of serious CV events and the steps to take if they occur.  |
| 3 | 18.896 | CLARITHROMYCINE |  | Notice | 2 | P1543930 Half Fold: 290 mm d. One Clarithromycin 500 mg tablet taken twice a day together with amoxycillin, 1000 mg taken twice a  |
| 4 | 17.936 | CIPROFLOXACINE |  | Notice | 2 | while you are taking Ciprofloxacin. If you take more Ciprofloxacin than you should If you take more than the prescribed dose, get  |
| 5 | 16.796 | CLARITHROMYCINE |  | Notice | 1 | Please tell your doctor if you are taking oral contraceptive pills and diarrhoea or vomiting occurs, as you may need to take extra |

**Semantic** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.874 | VALSARTAN |  | RCP | 17 | pas l’action de la bradykinine ou de la substance P. Les études cliniques comparant le valsartan et un IEC ont montré que l’incide |
| 2 | 0.873 | INDAPAMIDE |  | RCP | 5 | le plus rapidement possible. Un recours rapide à un traitement médicamenteux ou à la chirurgie peut s'avérer nécessaire si la pres |
| 3 | 0.871 | INDAPAMIDE |  | RCP | 3 | En cas d’atteinte hépatique, les diurétiques apparentés aux thiazidiques peuvent induire, particulièrement en cas de déséquilibre  |
| 4 | 0.869 | ATÉNOLOL |  | RCP | 9 | Prendre les topiques ou antiacides, adsorbants à distance de ces substances (plus de 2 heures, si possible). Associations à prendr |
| 5 | 0.869 | METRONIDAZOLE |  | Notice | 2 | de couleur mastic ou démangeaisons. Enfants La prise de comprimé est contre-indiquée chez les enfants âgés de moins de 6 ans car i |

**Hybrid** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.030 | VALSARTAN |  | RCP | 17 | pas l’action de la bradykinine ou de la substance P. Les études cliniques comparant le valsartan et un IEC ont montré que l’incide |
| 2 | 0.016 | CIPROFLOXACINE |  | Notice | 2 | Sodium This medicine contains less than 1 mmol sodium (23 mg) per tablet, that is to say essentially ‘sodium-free’. 3. How to take |
| 3 | 0.016 | INDAPAMIDE |  | RCP | 5 | le plus rapidement possible. Un recours rapide à un traitement médicamenteux ou à la chirurgie peut s'avérer nécessaire si la pres |
| 4 | 0.016 | NAPROXENE |  | Autre document PDF | 3 | of previous CV symptoms. Patients should be informed about the symptoms of serious CV events and the steps to take if they occur.  |
| 5 | 0.016 | CLARITHROMYCINE |  | Notice | 2 | P1543930 Half Fold: 290 mm d. One Clarithromycin 500 mg tablet taken twice a day together with amoxycillin, 1000 mg taken twice a  |

### Q16 - Sans réponse — Médicament hors des 40 DCI du projet
**Original question:** Quelle est la posologie de la metformine pour un patient diabétique de type 2 ?
**French question after normalization:** Quelle est la posologie de la metformine pour un patient diabétique de type 2 ?
**English translation:** Not used (same query as evalue_hit3.py)
**English dictionary terms:** metformin, metformine, dose, dosage, posology, how to take, diabetes
**BM25 query:** Quelle est la posologie de la metformine pour un patient diabétique de type 2 ? metformin metformine dose dosage posology how to take diabetes
**Semantic query:** Quelle est la posologie de la metformine pour un patient diabétique de type 2 ? metformin metformine dose dosage posology how to take diabetes

**BM25** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 25.553 | INDAPAMIDE |  | RCP | 7 | Dans le cas d’une association rationnelle, utile pour certains patients, la survenue d’une hypokaliémie ou d’une hyperkaliémie (en |
| 2 | 21.438 | COTRIMOXAZOLE |  | RCP | 3 | Pour connaître les risques et les niveaux de contrainte spécifiques aux médicaments hyperkaliémiants, il convient de se reporter a |
| 3 | 20.381 | INDAPAMIDE |  | Notice | 4 | · halofantrine (antiparasitaire utilisé pour traiter certains types de paludisme), · pentamidine (utilisé pour traiter certains ty |
| 4 | 19.627 | RAMIPRIL |  | RCP | 21 | essais randomisés et controlés (ONTARGET (ONgoing Telmisartan Alone and in combination with Ramipril Global Endpoint Trial) etVA N |
| 5 | 19.621 | VALSARTAN |  | RCP | 20 | L’utilisation de l’association d’un IEC avec un ARA II a été analysée au cours de deux larges essais randomisés et contrôlés ((ONT |

**Semantic** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.885 | MÉTHYLDOPA |  | RCP | 2 | Chez l'adulte : débuter habituellement par 250 mg de méthyldopa 2 ou 3 fois par jour pendant les 48 premières heures. Ensuite adap |
| 2 | 0.882 | MELOXICAM |  | RCP | 2 | Patients présentant un risque accru d’effets indésirables (voir rubrique 4.4) Chez les patients présentant un risque accru d’effet |
| 3 | 0.877 | METRONIDAZOLE |  | Notice | 5 | pour préserver l’efficacité de ce médicament : 1- N’utilisez un antibiotique que lorsque votre médecin vous l’a prescrit. 2- Respe |
| 4 | 0.875 | NÉBIVOLOL |  | RCP | 3 | Le traitement de l'insuffisance cardiaque chronique stable doit être débuté par une phase de titration jusqu'à l'atteinte de la do |
| 5 | 0.874 | VALSARTAN |  | RCP | 18 | préservée (créatininémie < 120 µmol/l). A 24 semaines, l’EUA était abaissée (p < 0,001) de 42 % (-24,2 µg/min ; IC 95 % : -40,4 à  |

**Hybrid** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.029 | LOSARTAN |  | Autre document PDF | 17 | dans l'étude ELITE II dans le petit sous-groupe des patients prenant des bêtabloquants (22 % de tous les patients atteints d'insuf |
| 2 | 0.029 | VALSARTAN |  | RCP | 18 | préservée (créatininémie < 120 µmol/l). A 24 semaines, l’EUA était abaissée (p < 0,001) de 42 % (-24,2 µg/min ; IC 95 % : -40,4 à  |
| 3 | 0.016 | INDAPAMIDE |  | RCP | 7 | Dans le cas d’une association rationnelle, utile pour certains patients, la survenue d’une hypokaliémie ou d’une hyperkaliémie (en |
| 4 | 0.016 | MÉTHYLDOPA |  | RCP | 2 | Chez l'adulte : débuter habituellement par 250 mg de méthyldopa 2 ou 3 fois par jour pendant les 48 premières heures. Ensuite adap |
| 5 | 0.016 | COTRIMOXAZOLE |  | RCP | 3 | Pour connaître les risques et les niveaux de contrainte spécifiques aux médicaments hyperkaliémiants, il convient de se reporter a |

### Q17 - Interaction et niveau source
**Original question:** Que rapporte la source du corpus sur l’association entre l’amlodipine et la lercanidipine ? Indique le niveau d’interaction uniquement s’il est explicitement écrit dans le passage.
**French question after normalization:** Que rapporte la source du corpus sur l’association entre l’amlodipine et la lercanidipine ? Indique le niveau d’interaction uniquement s’il est explicitement écrit dans le passage.
**English translation:** Not used (same query as evalue_hit3.py)
**English dictionary terms:** amlodipine, interactions, drug interactions, other medicines, concomitant use
**BM25 query:** Que rapporte la source du corpus sur l’association entre l’amlodipine et la lercanidipine ? Indique le niveau d’interaction uniquement s’il est explicitement écrit dans le passage. amlodipine interactions drug interactions other medicines concomitant use
**Semantic query:** Que rapporte la source du corpus sur l’association entre l’amlodipine et la lercanidipine ? Indique le niveau d’interaction uniquement s’il est explicitement écrit dans le passage. amlodipine interactions drug interactions other medicines concomitant use

**BM25** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 31.703 | AMLODIPINE | mibral | RCP | 4 | 4 Chez l’animal, une fibrillation ventriculaire et un collapsus cardiovasculaire létaux ont été observés en association avec une h |
| 2 | 30.439 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | alC lassificationOMS C08C C08CA01 C08CA c08 amlodipine derives de la dihydropyridine inhibiteurs calciques sélectifs a<effets vasc |
| 3 | 30.120 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | DCI 9 medicament(s) enregistre(s) contenant AMLODIPINE SOUS FORME BESYLATE ## * Interactions médicamenteuses Interactions de la su |
| 4 | 30.014 | AMLODIPINE |  | RCP | OCR — pagination non précisée | Dans les études d'interactions cliniques, I'amlodipine n'a pas affecte les proprietés pharmacocinetiques de I'atorvastatine, la di |
| 5 | 29.642 | AMLODIPINE |  | RCP | OCR — pagination non précisée | pourront étre nécessaires. ###### +InducteursduCYP3A4 Lors de la co - administration d'inducteurs connus du CYP3A4, la concentrati |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.872 | LÉVOFLOXACINE |  | RCP | OCR — pagination non précisée | de la théophylline (qui est un substrat test pour le CYP1A2), indiquant que la lévofloxacine n’est pas un inhibiteur du CYP1A2. Au |
| 2 | 0.871 | AMLODIPINE |  | RCP | OCR — pagination non précisée | Par conséquent I'amlodipine devra etre initiée a la dose efficace la plus faible et avec précaution, aussi bien durant I'initiatio |
| 3 | 0.870 | AMLODIPINE | mibral | RCP | 3 | 3 pas été établies. Patients atteints d’insuffisance cardiaque Les patients atteints d’insuffisance cardiaque doivent être traités |
| 4 | 0.869 | DICLOFENAC |  | RCP | 8 | mis en œuvre les précautions recommandées. Pour connaître les risques et les niveaux de contraintes spécifiques aux médicaments hy |
| 5 | 0.869 | MELOXICAM |  | RCP | 10 | Lors de l'utilisation concomitante de méloxicam avec le pémétrexed chez les patients présentant une clairance de la créatinine all |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.030 | AMLODIPINE | mibral | RCP | 4 | 4 Chez l’animal, une fibrillation ventriculaire et un collapsus cardiovasculaire létaux ont été observés en association avec une h |
| 2 | 0.030 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | alC lassificationOMS C08C C08CA01 C08CA c08 amlodipine derives de la dihydropyridine inhibiteurs calciques sélectifs a<effets vasc |
| 3 | 0.029 | AMLODIPINE |  | RCP | OCR — pagination non précisée | pourront étre nécessaires. ###### +InducteursduCYP3A4 Lors de la co - administration d'inducteurs connus du CYP3A4, la concentrati |
| 4 | 0.029 | AMLODIPINE |  | RCP | OCR — pagination non précisée | Par conséquent I'amlodipine devra etre initiée a la dose efficace la plus faible et avec précaution, aussi bien durant I'initiatio |
| 5 | 0.029 | AMLODIPINE | mibral | RCP | 3 | 3 pas été établies. Patients atteints d’insuffisance cardiaque Les patients atteints d’insuffisance cardiaque doivent être traités |

### Q18 - Interaction et surveillance
**Original question:** Que rapporte la source sur l’association amlodipine–rifampicine, et quelle conduite à tenir indique-t-elle ? Distingue le niveau source de l’effet décrit.
**French question after normalization:** Que rapporte la source sur l’association amlodipine–rifampicine, et quelle conduite à tenir indique-t-elle ? Distingue le niveau source de l’effet décrit.
**English translation:** Not used (same query as evalue_hit3.py)
**English dictionary terms:** amlodipine, driving, machines, drowsiness
**BM25 query:** Que rapporte la source sur l’association amlodipine–rifampicine, et quelle conduite à tenir indique-t-elle ? Distingue le niveau source de l’effet décrit. amlodipine driving machines drowsiness
**Semantic query:** Que rapporte la source sur l’association amlodipine–rifampicine, et quelle conduite à tenir indique-t-elle ? Distingue le niveau source de l’effet décrit. amlodipine driving machines drowsiness

**BM25** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 31.237 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | la substance active avec d'autres medicaments, selon le Thesaurus de I'ANSM (France). Elles valent pour toutes les spécialités qui |
| 2 | 30.975 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | alC lassificationOMS C08C C08CA01 C08CA c08 amlodipine derives de la dihydropyridine inhibiteurs calciques sélectifs a<effets vasc |
| 3 | 30.577 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | A TENIR Diminution des concentrations plasmatiques de I'antagoniste du Associationdeconseillee avec la nimodipine calcium paraugme |
| 4 | 30.404 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | de I'antagoniste du calcium pendant le traitement par I'inducteur et apres son arret. Substances de la classe (11) Source : ANSMvi |
| 5 | 30.244 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | DCI 9 medicament(s) enregistre(s) contenant AMLODIPINE SOUS FORME BESYLATE ## * Interactions médicamenteuses Interactions de la su |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.869 | AMLODIPINE | mibral | RCP | 8 | des réductions cliniquement significatives de la pression artérielle à la fois en décubitus dorsal et en position debout pendant u |
| 2 | 0.866 | AMLODIPINE | mibral | RCP | 8 | 8 Classe pharmacothérapeutique : inhibiteur calcique sélectif à principalement effet vasculaire, code ATC : C08 CA01. L’amlodipine |
| 3 | 0.863 | AMLODIPINE | mibral | RCP | 3 | utilisée chez ces patients à des doses normales. Les changements des concentrations plasmatiques d’amlodipine ne sont pas corrélés |
| 4 | 0.863 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | alC lassificationOMS C08C C08CA01 C08CA c08 amlodipine derives de la dihydropyridine inhibiteurs calciques sélectifs a<effets vasc |
| 5 | 0.863 | AMLODIPINE | mibral | RCP | 4 | 4 Chez l’animal, une fibrillation ventriculaire et un collapsus cardiovasculaire létaux ont été observés en association avec une h |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.032 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | alC lassificationOMS C08C C08CA01 C08CA c08 amlodipine derives de la dihydropyridine inhibiteurs calciques sélectifs a<effets vasc |
| 2 | 0.030 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | la substance active avec d'autres medicaments, selon le Thesaurus de I'ANSM (France). Elles valent pour toutes les spécialités qui |
| 3 | 0.029 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | C08CA c08 amlodipine derives de la dihydropyridine inhibiteurs calciques sélectifs a<effets vasculaires inhibiteurs calciques syst |
| 4 | 0.028 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | DCI 9 medicament(s) enregistre(s) contenant AMLODIPINE SOUS FORME BESYLATE ## * Interactions médicamenteuses Interactions de la su |
| 5 | 0.027 | AMLODIPINE | mibral | RCP | 3 | utilisée chez ces patients à des doses normales. Les changements des concentrations plasmatiques d’amlodipine ne sont pas corrélés |

### Q19 - Interaction avec le dantrolène IV
**Original question:** Que dit le passage sur l’association d’un antagoniste calcique avec le dantrolène administré par voie intraveineuse ? Précise à quel type de preuve le passage fait référence.
**French question after normalization:** Que dit le passage sur l’association d’un antagoniste calcique avec le dantrolène administré par voie intraveineuse ? Précise à quel type de preuve le passage fait référence.
**English translation:** Not used (same query as evalue_hit3.py)
**English dictionary terms:** method of administration, route of administration
**BM25 query:** Que dit le passage sur l’association d’un antagoniste calcique avec le dantrolène administré par voie intraveineuse ? Précise à quel type de preuve le passage fait référence. method of administration route of administration
**Semantic query:** Que dit le passage sur l’association d’un antagoniste calcique avec le dantrolène administré par voie intraveineuse ? Précise à quel type de preuve le passage fait référence. method of administration route of administration

**BM25** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 33.296 | AMLODIPINE | mibral | Autre document PDF | OCR — pagination non précisée | /CONDUITE A TENIR Aucune conduite spécifique indiquée par la .source/RISQUES Avec le dantrolene administré par perfusion : chez I' |
| 2 | 29.846 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | alC lassificationOMS C08C C08CA01 C08CA c08 amlodipine derives de la dihydropyridine inhibiteurs calciques sélectifs a<effets vasc |
| 3 | 29.719 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | C08CA c08 amlodipine derives de la dihydropyridine inhibiteurs calciques sélectifs a<effets vasculaires inhibiteurs calciques syst |
| 4 | 28.935 | DICLOFENAC | biofenac | RCP | 22 | gastro-résistante du comprimé. Les concentrations plasmatiques maximales sont atteintes environ 2 heures après l’administration et |
| 5 | 26.175 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | la substance active avec d'autres medicaments, selon le Thesaurus de I'ANSM (France). Elles valent pour toutes les spécialités qui |

**Semantic** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.877 | AMLODIPINE | mibral | Autre document PDF | OCR — pagination non précisée | /CONDUITE A TENIR Aucune conduite spécifique indiquée par la .source/RISQUES Avec le dantrolene administré par perfusion : chez I' |
| 2 | 0.872 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | C08CA c08 amlodipine derives de la dihydropyridine inhibiteurs calciques sélectifs a<effets vasculaires inhibiteurs calciques syst |
| 3 | 0.868 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | alC lassificationOMS C08C C08CA01 C08CA c08 amlodipine derives de la dihydropyridine inhibiteurs calciques sélectifs a<effets vasc |
| 4 | 0.868 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | la substance active avec d'autres medicaments, selon le Thesaurus de I'ANSM (France). Elles valent pour toutes les spécialités qui |
| 5 | 0.867 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | DCI 9 medicament(s) enregistre(s) contenant AMLODIPINE SOUS FORME BESYLATE ## * Interactions médicamenteuses Interactions de la su |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.033 | AMLODIPINE | mibral | Autre document PDF | OCR — pagination non précisée | /CONDUITE A TENIR Aucune conduite spécifique indiquée par la .source/RISQUES Avec le dantrolene administré par perfusion : chez I' |
| 2 | 0.032 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | C08CA c08 amlodipine derives de la dihydropyridine inhibiteurs calciques sélectifs a<effets vasculaires inhibiteurs calciques syst |
| 3 | 0.032 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | alC lassificationOMS C08C C08CA01 C08CA c08 amlodipine derives de la dihydropyridine inhibiteurs calciques sélectifs a<effets vasc |
| 4 | 0.031 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | la substance active avec d'autres medicaments, selon le Thesaurus de I'ANSM (France). Elles valent pour toutes les spécialités qui |
| 5 | 0.029 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | nifédipine et dantrolene sans inconvenient. /CLASSE Association déconseillee INDUC CONDUITE A TENIR Association déconseillée avec  |

### Q20 - Clindamycine et ciclosporine
**Original question:** Selon le passage du corpus, quel changement est rapporté pour les concentrations sanguines de ciclosporine et quel suivi est mentionné ? Si le niveau exact n’apparaît pas dans le passage, ne le déduis pas.
**French question after normalization:** Selon le passage du corpus, quel changement est rapporté pour les concentrations sanguines de ciclosporine et quel suivi est mentionné ? Si le niveau exact n’apparaît pas dans le passage, ne le déduis pas.
**English translation:** Not used (same query as evalue_hit3.py)
**English dictionary terms:** None
**BM25 query:** Selon le passage du corpus, quel changement est rapporté pour les concentrations sanguines de ciclosporine et quel suivi est mentionné ? Si le niveau exact n’apparaît pas dans le passage, ne le déduis pas.
**Semantic query:** Selon le passage du corpus, quel changement est rapporté pour les concentrations sanguines de ciclosporine et quel suivi est mentionné ? Si le niveau exact n’apparaît pas dans le passage, ne le déduis pas.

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
| 1 | 0.876 | VALSARTAN |  | RCP | 23 | Chez certaines personnes âgées, des concentrations sanguines du valsartan légèrement plus élevées que chez des sujets jeunes ont é |
| 2 | 0.872 | DICLOFENAC |  | RCP | 19 | (40 nanomoles/L) peuvent être atteintes en 24 heures (16 heures) après administration de diclofénac sodique, comprimés pelliculés  |
| 3 | 0.869 | CÉLÉCOXIB | CELEBREX | RCP | 7 | ont été considérés comme non répondeurs au lisinopril lors de la visite clinique finale contre 27 % des patients traités par place |
| 4 | 0.867 | TRAMADOL | TRAMADOL ARROW | RCP | 15 | Ces essais ont confirmé l'efficacité du tramadol. Le profil de tolérance du tramadol était similaire chez les patients adultes et  |
| 5 | 0.867 | DICLOFENAC |  | RCP | 10 | Page 10 sur 22 Version : 04 Associations faisant l'objet de précautions d’emploi + Anticoagulants (autres que les anticoagulants o |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.032 | DICLOFENAC |  | RCP | 19 | (40 nanomoles/L) peuvent être atteintes en 24 heures (16 heures) après administration de diclofénac sodique, comprimés pelliculés  |
| 2 | 0.028 | DICLOFENAC |  | RCP | 10 | Page 10 sur 22 Version : 04 Associations faisant l'objet de précautions d’emploi + Anticoagulants (autres que les anticoagulants o |
| 3 | 0.028 | DICLOFENAC | biofenac | RCP | 22 | gastro-résistante du comprimé. Les concentrations plasmatiques maximales sont atteintes environ 2 heures après l’administration et |
| 4 | 0.025 | NÉBIVOLOL |  | RCP | 14 | Les deux énantiomères du nébivolol sont rapidement absorbés après administration orale. L'absorption du nébivolol n'est pas influe |
| 5 | 0.016 | MÉTHYLDOPA |  | RCP | 5 | conduites sur deux espèces. En clinique, l'analyse d'un nombre élevé de grossesses exposées n'a apparemment révélé aucun effet mal |

### Q21 - Clindamycine et tacrolimus
**Original question:** Selon le passage du corpus, quel changement est rapporté pour les concentrations sanguines de tacrolimus et quel suivi est mentionné ? Si le niveau exact n’apparaît pas dans le passage, ne le déduis pas.
**French question after normalization:** Selon le passage du corpus, quel changement est rapporté pour les concentrations sanguines de tacrolimus et quel suivi est mentionné ? Si le niveau exact n’apparaît pas dans le passage, ne le déduis pas.
**English translation:** Not used (same query as evalue_hit3.py)
**English dictionary terms:** None
**BM25 query:** Selon le passage du corpus, quel changement est rapporté pour les concentrations sanguines de tacrolimus et quel suivi est mentionné ? Si le niveau exact n’apparaît pas dans le passage, ne le déduis pas.
**Semantic query:** Selon le passage du corpus, quel changement est rapporté pour les concentrations sanguines de tacrolimus et quel suivi est mentionné ? Si le niveau exact n’apparaît pas dans le passage, ne le déduis pas.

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
| 1 | 0.876 | VALSARTAN |  | RCP | 23 | Chez certaines personnes âgées, des concentrations sanguines du valsartan légèrement plus élevées que chez des sujets jeunes ont é |
| 2 | 0.869 | TRAMADOL | TRAMADOL ARROW | RCP | 3 | apparaissent, il est conseillé aux patients de contacter leur médecin. Les patients devront être surveillés pour détecter les sign |
| 3 | 0.869 | TRAMADOL | TRAMADOL ARROW | RCP | 15 | Ces essais ont confirmé l'efficacité du tramadol. Le profil de tolérance du tramadol était similaire chez les patients adultes et  |
| 4 | 0.866 | TRAMADOL | TRAMADOL ALMUS | RCP | 3 | il convient de procéder à une surveillance soigneuse et régulière (en intercalant si nécessaire des pauses thérapeutiques) en vue  |
| 5 | 0.865 | IBUPROFENE | gelfen | RCP | 7 | 7 6. Données pharmaceutiques 6.1. Liste des excipients Carbomère, Triethanolamine, Alcool Ethylique, Propylène Glycol, eau purifié |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.030 | DICLOFENAC |  | RCP | 19 | (40 nanomoles/L) peuvent être atteintes en 24 heures (16 heures) après administration de diclofénac sodique, comprimés pelliculés  |
| 2 | 0.025 | AMLODIPINE |  | RCP | OCR — pagination non précisée | pourront étre nécessaires. ###### +InducteursduCYP3A4 Lors de la co - administration d'inducteurs connus du CYP3A4, la concentrati |
| 3 | 0.016 | MÉTHYLDOPA |  | RCP | 5 | conduites sur deux espèces. En clinique, l'analyse d'un nombre élevé de grossesses exposées n'a apparemment révélé aucun effet mal |
| 4 | 0.016 | VALSARTAN |  | RCP | 23 | Chez certaines personnes âgées, des concentrations sanguines du valsartan légèrement plus élevées que chez des sujets jeunes ont é |
| 5 | 0.016 | LOSARTAN |  | RCP | 21 | dose moyenne de 0,3 mg/kg/jour (n = 34), ou une forte dose de 0,7 mg/kg/jour (n = 34). 27 de ces patients étaient des nourrissons, |

### Q22 - Clindamycine et curares
**Original question:** Que rapporte la source sur la clindamycine administrée par voie parentérale ou péritonéale avec un curare ? Indique la surveillance décrite et le niveau source seulement s’il est explicitement disponible.
**French question after normalization:** Que rapporte la source sur la clindamycine administrée par voie parentérale ou péritonéale avec un curare ? Indique la surveillance décrite et le niveau source seulement s’il est explicitement disponible.
**English translation:** Not used (same query as evalue_hit3.py)
**English dictionary terms:** clindamycin, clindamycine
**BM25 query:** Que rapporte la source sur la clindamycine administrée par voie parentérale ou péritonéale avec un curare ? Indique la surveillance décrite et le niveau source seulement s’il est explicitement disponible. clindamycin clindamycine
**Semantic query:** Que rapporte la source sur la clindamycine administrée par voie parentérale ou péritonéale avec un curare ? Indique la surveillance décrite et le niveau source seulement s’il est explicitement disponible. clindamycin clindamycine

**BM25** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 35.195 | CLINDAMYCINE | clinaram | Autre document PDF | 5 | CLINARAM150mggelule:équivalentsenAlgerie/DwaDZ Controle plus fréquent de I'INR. Adaptation AugmentationdeI'effetdeI'antivitamineK  |
| 2 | 34.559 | CLINDAMYCINE | derma-t | Autre document PDF | 5 | DERMA-T1%(10mg/ml):équivalentsenAlgerie/DwaDZ Précaution d'emploi Aucunmedicamentacettesubstancedanslanomenclature SUBSTANCE ANTIV |
| 3 | 34.559 | CLINDAMYCINE | derma-t | Autre document PDF | 5 | DERMA-T1%(10mg/ml):équivalentsenAlgerie/DwaDZ Précaution d'emploi Aucunmedicamentacettesubstancedanslanomenclature SUBSTANCE ANTIV |
| 4 | 32.881 | CLINDAMYCINE | acnestop | Autre document PDF | 5 | ACNESTOP 1% (10 mg/ml): équivalents en Algerie/ DwaDZ ADSORBANTS Précaution d'emploi Aucun médicament a cette substance dansla nom |
| 5 | 31.030 | CLINDAMYCINE | acnestop | Autre document PDF | OCR — pagination non précisée | : é <u>quivalents en Algérie I DwaDZ</u> via la classe SUBSTANCES A ABSORPTION REDUITE PAR LES TOPIQUES GASTR O- INTESTINAUX, ANTI |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.871 | AMOXICILLINE + ACIDE CLAVULANIQUE | AMOXICILLINE_ACIDE_CLAVULANIQUE_ALMUS | RCP | 17 | Les concentrations sériques d’amoxicilline et d’acide clavulanique obtenues avec l’association amoxicilline/acide clavulanique son |
| 2 | 0.870 | AMOXICILLINE | AMOXICILLINE EG | RCP | 7 | (voir rubrique 4.8). Par conséquent, il est important d’envisager ce diagnostic chez les patients présentant des diarrhées pendant |
| 3 | 0.869 | AMOXICILLINE + ACIDE CLAVULANIQUE | AMOXICILLINE_ACIDE_CLAVULANIQUE_ALMUS | RCP | 5 | être nécessaire pour maintenir le niveau souhaité d’anticoagulation (voir rubriques 4.5 et 4.8). Chez les patients avec une insuff |
| 4 | 0.868 | AMOXICILLINE + ACIDE CLAVULANIQUE | AMOXICILLINE_ACIDE_CLAVULANIQUE_ALMUS | RCP | 5 | Les effets hépatiques peuvent être sévères et des décès ont été signalés dans des circonstances extrêmement rares. Ils ont presque |
| 5 | 0.867 | CLINDAMYCINE |  | RCP | 5 | BasedeDonnéesPubliquedesMedicaments ·Curarisants Potentialisation des curares lorsque I'antibiotique est administre par voie paren |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.030 | CLINDAMYCINE | acnestop | Autre document PDF | OCR — pagination non précisée | : é <u>quivalents en Algérie I DwaDZ</u> via la classe SUBSTANCES A ABSORPTION REDUITE PAR LES TOPIQUES GASTR O- INTESTINAUX, ANTI |
| 2 | 0.030 | CLINDAMYCINE |  | RCP | 5 | BasedeDonnéesPubliquedesMedicaments ·Curarisants Potentialisation des curares lorsque I'antibiotique est administre par voie paren |
| 3 | 0.030 | CLINDAMYCINE | clinaram | Autre document PDF | 5 | CLINARAM150mggelule:équivalentsenAlgerie/DwaDZ Controle plus fréquent de I'INR. Adaptation AugmentationdeI'effetdeI'antivitamineK  |
| 4 | 0.029 | CLINDAMYCINE |  | RCP | 9 | BasedeDonneesPubliquedesMedicaments Corynebacterium jeikeium Enterocoques(autres que Enterococcusfaecium) Listeria Nocardiaasteroi |
| 5 | 0.029 | CLINDAMYCINE |  | RCP | 10 | BasedeDonneesPubliquedesMedicaments sujet sain. La demi-vie biologique moyenne est de 2,5 heures. Liaisonauxproteinesplasmatiques  |

### Q23 - Gentamicine et ataluren
**Original question:** Quel niveau source est associé à l’interaction avec l’ataluren dans le document, quel risque est cité et quelle conduite spécifique la source indique-t-elle ?
**French question after normalization:** Quel niveau source est associé à l’interaction avec l’ataluren dans le document, quel risque est cité et quelle conduite spécifique la source indique-t-elle ?
**English translation:** Not used (same query as evalue_hit3.py)
**English dictionary terms:** interactions, drug interactions, other medicines, concomitant use, driving, machines, drowsiness
**BM25 query:** Quel niveau source est associé à l’interaction avec l’ataluren dans le document, quel risque est cité et quelle conduite spécifique la source indique-t-elle ? interactions drug interactions other medicines concomitant use driving machines drowsiness
**Semantic query:** Quel niveau source est associé à l’interaction avec l’ataluren dans le document, quel risque est cité et quelle conduite spécifique la source indique-t-elle ? interactions drug interactions other medicines concomitant use driving machines drowsiness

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
| 1 | 0.865 | MELOXICAM |  | RCP | 10 | circulation entérohépatique. Cet effet entraîne une augmentation de la clairance du méloxicam de 50 % et une diminution de la demi |
| 2 | 0.863 | VALSARTAN |  | RCP | 9 | avec valsartan, aucune interaction cliniquement significative n’a été observée avec le valsartan ou l’une des substances suivantes |
| 3 | 0.861 | LÉVOFLOXACINE |  | RCP | OCR — pagination non précisée | que le probénécide et la cimétidine, en particulier chez les patients insuffisants rénaux. Autres informations pertinentes Les étu |
| 4 | 0.861 | DICLOFENAC |  | RCP | 8 | mis en œuvre les précautions recommandées. Pour connaître les risques et les niveaux de contraintes spécifiques aux médicaments hy |
| 5 | 0.859 | ENALAPRIL |  | RCP | 12 | BasedeDonnéesPubliquedesMedicaments Les nouveau-nes de meres traitées par IEC doivent étre étroitement surveillés sur le plan tens |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.030 | DICLOFENAC |  | RCP | 8 | mis en œuvre les précautions recommandées. Pour connaître les risques et les niveaux de contraintes spécifiques aux médicaments hy |
| 2 | 0.016 | GENTAMICINE | gentacine | Autre document PDF | 4 | GENTACINE40mg/ml(80mg/2ml):équivalents/DwaDZ D06AX D06A antibiotiques et agents D autres antibiotiques a usage < antibiotiques a u |
| 3 | 0.016 | MELOXICAM |  | RCP | 10 | circulation entérohépatique. Cet effet entraîne une augmentation de la clairance du méloxicam de 50 % et une diminution de la demi |
| 4 | 0.016 | GENTAMICINE | genta_80 | Autre document PDF | 4 | GENTA 80 40 mg/ml(80 mg/2 ml) :équivalents/ DwaDZ Classification ATC Anatomical TherapeuticChemical—ClassificationOMS D06 D06AX D0 |
| 5 | 0.016 | VALSARTAN |  | RCP | 9 | avec valsartan, aucune interaction cliniquement significative n’a été observée avec le valsartan ou l’une des substances suivantes |

### Q24 - Gentamicine et autres aminosides
**Original question:** Que précise la source sur l’administration simultanée d’un autre aminoside ? Mentionne les risques décrits et conserve le niveau tel qu’il est libellé dans le passage.
**French question after normalization:** Que précise la source sur l’administration simultanée d’un autre aminoside ? Mentionne les risques décrits et conserve le niveau tel qu’il est libellé dans le passage.
**English translation:** Not used (same query as evalue_hit3.py)
**English dictionary terms:** None
**BM25 query:** Que précise la source sur l’administration simultanée d’un autre aminoside ? Mentionne les risques décrits et conserve le niveau tel qu’il est libellé dans le passage.
**Semantic query:** Que précise la source sur l’administration simultanée d’un autre aminoside ? Mentionne les risques décrits et conserve le niveau tel qu’il est libellé dans le passage.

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
| 1 | 0.862 | AMOXICILLINE + ACIDE CLAVULANIQUE | AMOXICILLINE_ACIDE_CLAVULANIQUE_ALMUS | RCP | 5 | être nécessaire pour maintenir le niveau souhaité d’anticoagulation (voir rubriques 4.5 et 4.8). Chez les patients avec une insuff |
| 2 | 0.860 | DICLOFENAC |  | RCP | 8 | mis en œuvre les précautions recommandées. Pour connaître les risques et les niveaux de contraintes spécifiques aux médicaments hy |
| 3 | 0.858 | GENTAMICINE | genta_80 | RCP | 6 | BasedeDonneesPubliquedesMedicaments ·Cirrhose de grades B et C selon la classification de Child-Pugh, · Myasthénie, d'injection, · |
| 4 | 0.855 | AMLODIPINE |  | Notice | OCR — pagination non précisée | Autres Desinformationsdetailleessurcemedicament sontdisponiblessurlesiteInternet deI'ANsM (France). MINISTERE DU TRAVAIL, DE LA SA |
| 5 | 0.853 | DICLOFENAC |  | RCP | 9 | Version : 02 Page 9 sur 18 Version : 01 adéquate et une surveillance de la fonction rénale après le début du traitement concomitan |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.031 | GENTAMICINE | genta_80 | RCP | 6 | BasedeDonneesPubliquedesMedicaments ·Cirrhose de grades B et C selon la classification de Child-Pugh, · Myasthénie, d'injection, · |
| 2 | 0.031 | DICLOFENAC |  | RCP | 8 | mis en œuvre les précautions recommandées. Pour connaître les risques et les niveaux de contraintes spécifiques aux médicaments hy |
| 3 | 0.029 | GENTAMICINE | gentacine | Autre document PDF | 5 | GENTACINE40mg/ml(80mg/2ml):équivalents/DwaDZ A prendre en compte : -en cas d'administrations successives Substances de la classe ( |
| 4 | 0.028 | DICLOFENAC | biofenac | RCP | 10 | médicaments hyperkaliémiants, il convient de se reporter aux interactions propres à chaque substance. Toutefois certaines substanc |
| 5 | 0.028 | GENTAMICINE | gentacine | Autre document PDF | 5 | GENTACINE40mg/ml(80mg/2ml):équivalents/DwaDZ A prendre en compte : -en cas d'administrations successives Substances de la classe ( |

### Q25 - Périndopril et sacubitril
**Original question:** Quel niveau source le document associe-t-il à cette interaction et quel risque mentionne-t-il ? Donne le nom du fichier et la page du passage.
**French question after normalization:** Quel niveau source le document associe-t-il à cette interaction et quel risque mentionne-t-il ? Donne le nom du fichier et la page du passage.
**English translation:** Not used (same query as evalue_hit3.py)
**English dictionary terms:** interactions, drug interactions, other medicines, concomitant use
**BM25 query:** Quel niveau source le document associe-t-il à cette interaction et quel risque mentionne-t-il ? Donne le nom du fichier et la page du passage. interactions drug interactions other medicines concomitant use
**Semantic query:** Quel niveau source le document associe-t-il à cette interaction et quel risque mentionne-t-il ? Donne le nom du fichier et la page du passage. interactions drug interactions other medicines concomitant use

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
| 1 | 0.878 | NÉFOPAM |  | Autre document PDF | 11 | [PMC free article] [PubMed] [Google Scholar ] 18. Aubrun F. Clinicaltrials.gov. Post-operative Analgesic Effect of Oral Nefopam: a |
| 2 | 0.873 | MELOXICAM |  | RCP | 9 | les patients traités par de fortes doses de méthotrexate (plus de 15 mg/semaine) (voir rubrique 4.4). Ce risque d'interaction entr |
| 3 | 0.872 | DICLOFENAC |  | RCP | 8 | mis en œuvre les précautions recommandées. Pour connaître les risques et les niveaux de contraintes spécifiques aux médicaments hy |
| 4 | 0.869 | MELOXICAM |  | Notice | 17 | MINISTÈRE DU TRAVAIL, DE LA SANTÉ, DES SOLIDARITÉS ET DES FAMILLES https:// /medicament/66904340/extrait#tab-notice 17/17 |
| 5 | 0.868 | PIROXICAM |  | RCP | 8 | ulcérogène et hémorragique digestif. Comme pour tous les AINS, l’association du piroxicam à l’acide acétylsalicylique ou à d’autre |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.029 | DICLOFENAC |  | RCP | 8 | mis en œuvre les précautions recommandées. Pour connaître les risques et les niveaux de contraintes spécifiques aux médicaments hy |
| 2 | 0.016 | NAPROXENE |  | Autre document PDF | 7 | Nervous System:anxiety, asthenia, confusion, nervousness, paresthesia, somnolence, tremors, convulsions, coma, hallucinations Resp |
| 3 | 0.016 | NÉFOPAM |  | Autre document PDF | 11 | [PMC free article] [PubMed] [Google Scholar ] 18. Aubrun F. Clinicaltrials.gov. Post-operative Analgesic Effect of Oral Nefopam: a |
| 4 | 0.016 | MELOXICAM |  | RCP | 9 | les patients traités par de fortes doses de méthotrexate (plus de 15 mg/semaine) (voir rubrique 4.4). Ce risque d'interaction entr |
| 5 | 0.016 | NAPROXENE |  | Autre document PDF | 7 | function. NSAIDs and Salicylates Clinical Impact: Concomitant use of naproxen with other NSAIDs or salicylates (e.g., diflunisal,  |

### Q26 - Losartan et diurétiques épargneurs de potassium
**Original question:** Que dit la source sur l’association du losartan avec les diurétiques épargneurs de potassium ? Présente séparément le niveau général et les précautions particulières mentionnées pour la spironolactone ou l’éplérénone.
**French question after normalization:** Que dit la source sur l’association du losartan avec les diurétiques épargneurs de potassium ? Présente séparément le niveau général et les précautions particulières mentionnées pour la spironolactone ou l’éplérénone.
**English translation:** Not used (same query as evalue_hit3.py)
**English dictionary terms:** losartan, spironolactone, warnings, precautions, potassium, hyperkalaemia, hyperkalemia
**BM25 query:** Que dit la source sur l’association du losartan avec les diurétiques épargneurs de potassium ? Présente séparément le niveau général et les précautions particulières mentionnées pour la spironolactone ou l’éplérénone. losartan spironolactone warnings precautions potassium hyperkalaemia hyperkalemia
**Semantic query:** Que dit la source sur l’association du losartan avec les diurétiques épargneurs de potassium ? Présente séparément le niveau général et les précautions particulières mentionnées pour la spironolactone ou l’éplérénone. losartan spironolactone warnings precautions potassium hyperkalaemia hyperkalemia

**BM25** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 47.754 | SPIRONOLACTONE |  | RCP | 6 | c’est-à-dire qu’il est essentiellement « sans sodium ». 4.5. Interactions avec d'autres médicaments et autres formes d'interaction |
| 2 | 43.998 | SPIRONOLACTONE |  | Notice | 2 | fonctionnent mal (insuffisance rénale sévère ou aiguë, insuffisance rénale modérée chez l’enfant), · si votre foie fonctionne mal  |
| 3 | 42.754 | SPIRONOLACTONE |  | Notice | 4 | · médicaments de la même famille que la spironolactone (diurétiques épargneurs de potassium : tels que l’amiloride, le canrénoate  |
| 4 | 40.374 | LOSARTAN |  | Autre document PDF | 2 | DailyMed-LOSARTANPOTASSIUM 25 MG-losartan potassium tablet,film coated LOSARTAN POTASSIUM 50 MG-losarta... BOXEDWARNING (WHAT IS T |
| 5 | 39.638 | LOSARTAN |  | Autre document PDF | 4 | qu'ils soient diabétiques ou non. Dans une étude clinique menée chez des patients diabétiques de type 2 présentant une néphropathi |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.913 | SPIRONOLACTONE |  | RCP | 6 | c’est-à-dire qu’il est essentiellement « sans sodium ». 4.5. Interactions avec d'autres médicaments et autres formes d'interaction |
| 2 | 0.909 | LOSARTAN |  | Autre document PDF | 4 | qu'ils soient diabétiques ou non. Dans une étude clinique menée chez des patients diabétiques de type 2 présentant une néphropathi |
| 3 | 0.896 | PIROXICAM |  | RCP | 10 | dans l’action prophylactique de l’aspirine dans le traitement des pathologies CV. + Antiagrégants plaquettaires Augmentation du ri |
| 4 | 0.895 | SPIRONOLACTONE |  | RCP | 4 | Ce médicament ne doit jamais être utilisé en cas de : · insuffisance rénale sévère ou aiguë notamment : anurie, dysfonctionnement  |
| 5 | 0.894 | SPIRONOLACTONE |  | RCP | 7 | Hyperkaliémie potentiellement létale notamment chez l'insuffisant rénal (addition des effets hyperkaliémiants). Contre-indiquée sa |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.033 | SPIRONOLACTONE |  | RCP | 6 | c’est-à-dire qu’il est essentiellement « sans sodium ». 4.5. Interactions avec d'autres médicaments et autres formes d'interaction |
| 2 | 0.032 | LOSARTAN |  | Autre document PDF | 4 | qu'ils soient diabétiques ou non. Dans une étude clinique menée chez des patients diabétiques de type 2 présentant une néphropathi |
| 3 | 0.030 | SPIRONOLACTONE |  | RCP | 4 | Ce médicament ne doit jamais être utilisé en cas de : · insuffisance rénale sévère ou aiguë notamment : anurie, dysfonctionnement  |
| 4 | 0.029 | LOSARTAN |  | Autre document PDF | 7 | a été observé dans une étude clinique que le fluconazole (un inhibiteur du CYP2C9) diminue l'exposition au métabolite actif d'envi |
| 5 | 0.029 | SPIRONOLACTONE |  | RCP | 7 | Hyperkaliémie potentiellement létale notamment chez l'insuffisant rénal (addition des effets hyperkaliémiants). Contre-indiquée sa |

### Q27 - Vérification d’une interaction par le graphe
**Original question:** Le graphe actuel contient-il une relation d’interaction entre le losartan et le sacubitril ? Réponds à partir des relations réellement présentes dans le graphe et indique quelle preuve supplémentaire serait nécessaire pour donner un niveau d’interaction.
**French question after normalization:** Le graphe actuel contient-il une relation d’interaction entre le losartan et le sacubitril ? Réponds à partir des relations réellement présentes dans le graphe et indique quelle preuve supplémentaire serait nécessaire pour donner un niveau d’interaction.
**English translation:** Not used (same query as evalue_hit3.py)
**English dictionary terms:** losartan, interactions, drug interactions, other medicines, concomitant use
**BM25 query:** Le graphe actuel contient-il une relation d’interaction entre le losartan et le sacubitril ? Réponds à partir des relations réellement présentes dans le graphe et indique quelle preuve supplémentaire serait nécessaire pour donner un niveau d’interaction. losartan interactions drug interactions other medicines concomitant use
**Semantic query:** Le graphe actuel contient-il une relation d’interaction entre le losartan et le sacubitril ? Réponds à partir des relations réellement présentes dans le graphe et indique quelle preuve supplémentaire serait nécessaire pour donner un niveau d’interaction. losartan interactions drug interactions other medicines concomitant use

**BM25** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 36.042 | LOSARTAN |  | Autre document PDF | 8 | contient des composants qui inhibent les enzymes CYP450 et peuvent diminuer la concentration du métabolite actif du losartan, ce q |
| 2 | 33.241 | NAPROXENE |  | Autre document PDF | 7 | Nervous System:anxiety, asthenia, confusion, nervousness, paresthesia, somnolence, tremors, convulsions, coma, hallucinations Resp |
| 3 | 31.812 | NAPROXENE |  | Autre document PDF | 8 | Intervention: During concomitant use of naproxen sodium and pemetrexed, in patients with renal impairment whose creatinine clearan |
| 4 | 30.719 | NAPROXENE |  | Autre document PDF | 7 | function. NSAIDs and Salicylates Clinical Impact: Concomitant use of naproxen with other NSAIDs or salicylates (e.g., diflunisal,  |
| 5 | 30.568 | NAPROXENE |  | Autre document PDF | 13 | Advise females of reproductive potential who desire pregnancy that NSAIDs, including naproxen sodium, may be associated with a rev |

**Semantic** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.877 | LOSARTAN |  | Autre document PDF | 19 | un poids < 50 kg et de 100 mg pour un poids > 50 kg n'ont pas été dépassées chez la plupart des patients pendant la phase d'extens |
| 2 | 0.874 | LOSARTAN |  | Autre document PDF | 7 | blocage du SRAA par co-administration d’un IEC, d’un antagoniste des récepteurs de l'angiotensine II ou de l’aliskiren n'est donc  |
| 3 | 0.874 | LOSARTAN |  | Autre document PDF | 6 | soit considéré comme essentiel, il est recommandé de modifier le traitement antihypertenseur pour un médicament ayant un profil de |
| 4 | 0.872 | LOSARTAN |  | Autre document PDF | 17 | dans l'étude ELITE II dans le petit sous-groupe des patients prenant des bêtabloquants (22 % de tous les patients atteints d'insuf |
| 5 | 0.872 | LOSARTAN |  | Autre document PDF | 6 | Comme avec d'autres traitements antihypertenseurs, une baisse trop importante de la pression artérielle chez les patients atteints |

**Hybrid** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.031 | LOSARTAN |  | Autre document PDF | 7 | blocage du SRAA par co-administration d’un IEC, d’un antagoniste des récepteurs de l'angiotensine II ou de l’aliskiren n'est donc  |
| 2 | 0.031 | LOSARTAN |  | Autre document PDF | 8 | contient des composants qui inhibent les enzymes CYP450 et peuvent diminuer la concentration du métabolite actif du losartan, ce q |
| 3 | 0.026 | LOSARTAN |  | Autre document PDF | 7 | a été observé dans une étude clinique que le fluconazole (un inhibiteur du CYP2C9) diminue l'exposition au métabolite actif d'envi |
| 4 | 0.016 | LOSARTAN |  | Autre document PDF | 19 | un poids < 50 kg et de 100 mg pour un poids > 50 kg n'ont pas été dépassées chez la plupart des patients pendant la phase d'extens |
| 5 | 0.016 | NAPROXENE |  | Autre document PDF | 7 | Nervous System:anxiety, asthenia, confusion, nervousness, paresthesia, somnolence, tremors, convulsions, coma, hallucinations Resp |

### Q28 - Chaîne à deux étapes dans le graphe
**Original question:** En suivant les relations du graphe, quelle DCI est associée à COZZAR, puis quel code ATC est relié à cette DCI ? Donne les relations et leur source.
**French question after normalization:** En suivant les relations du graphe, quelle DCI est associée à COZZAR, puis quel code ATC est relié à cette DCI ? Donne les relations et leur source. (DCI : COZZAR = DCI losartan)
**English translation:** Not used (same query as evalue_hit3.py)
**English dictionary terms:** None
**BM25 query:** En suivant les relations du graphe, quelle DCI est associée à COZZAR, puis quel code ATC est relié à cette DCI ? Donne les relations et leur source. (DCI : COZZAR = DCI losartan)
**Semantic query:** En suivant les relations du graphe, quelle DCI est associée à COZZAR, puis quel code ATC est relié à cette DCI ? Donne les relations et leur source. (DCI : COZZAR = DCI losartan)

**BM25** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 49.669 | LOSARTAN | COZZAR | Nomenclature | nom commercial COZZAR | COZZAR est un nom commercial de la DCI losartan (dénomination commune internationale : losartan). Nomenclature pharmaceutique algé |
| 2 | 47.828 | LOSARTAN POTASSIUM | COZZAR / COZAAR | Nomenclature | nom commercial COZZAR / COZAAR | COZZAR / COZAAR est un nom commercial de la DCI Losartan potassium (dénomination commune internationale : Losartan potassium). Nom |
| 3 | 38.510 | LOSARTAN |  | Nomenclature | DCI losartan | Nomenclature pharmaceutique algérienne — DCI losartan (code ATC C09CA01, classe Antihypertenseurs). Liste des formes pharmaceutiqu |
| 4 | 37.004 | LOSARTAN POTASSIUM |  | Nomenclature | DCI Losartan potassium | Nomenclature pharmaceutique algérienne — DCI Losartan potassium (code ATC , classe ). Liste des formes pharmaceutiques, dosages et |
| 5 | 33.475 | LOSARTAN | cozzar | Autre document PDF | 1 | COZZAR50mg:équivalentsenAlgerie/DwaDZ DwaDZ — DCI-DENOMINATIONCOMMUNEINTERNATIONALE Medicament actif LOSARTANPOTASSIQUE COZZAR 50  |

**Semantic** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.891 | LOSARTAN | COZZAR | Nomenclature | nom commercial COZZAR | COZZAR est un nom commercial de la DCI losartan (dénomination commune internationale : losartan). Nomenclature pharmaceutique algé |
| 2 | 0.884 | LOSARTAN POTASSIUM | COZAAR | Nomenclature | nom commercial COZAAR | COZAAR est un nom commercial de la DCI Losartan potassium (dénomination commune internationale : Losartan potassium). Nomenclature |
| 3 | 0.882 | LOSARTAN POTASSIUM | COZZAR / COZAAR | Nomenclature | nom commercial COZZAR / COZAAR | COZZAR / COZAAR est un nom commercial de la DCI Losartan potassium (dénomination commune internationale : Losartan potassium). Nom |
| 4 | 0.870 | LOSARTAN POTASSIUM |  | Nomenclature | DCI Losartan potassium | Nomenclature pharmaceutique algérienne — DCI Losartan potassium (code ATC , classe ). Liste des formes pharmaceutiques, dosages et |
| 5 | 0.868 | LOSARTAN | LAZARTAN | Nomenclature | nom commercial LAZARTAN | LAZARTAN est un nom commercial de la DCI losartan (dénomination commune internationale : losartan). Nomenclature pharmaceutique al |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.033 | LOSARTAN | COZZAR | Nomenclature | nom commercial COZZAR | COZZAR est un nom commercial de la DCI losartan (dénomination commune internationale : losartan). Nomenclature pharmaceutique algé |
| 2 | 0.032 | LOSARTAN POTASSIUM | COZZAR / COZAAR | Nomenclature | nom commercial COZZAR / COZAAR | COZZAR / COZAAR est un nom commercial de la DCI Losartan potassium (dénomination commune internationale : Losartan potassium). Nom |
| 3 | 0.031 | LOSARTAN POTASSIUM |  | Nomenclature | DCI Losartan potassium | Nomenclature pharmaceutique algérienne — DCI Losartan potassium (code ATC , classe ). Liste des formes pharmaceutiques, dosages et |
| 4 | 0.031 | LOSARTAN |  | Nomenclature | DCI losartan | Nomenclature pharmaceutique algérienne — DCI losartan (code ATC C09CA01, classe Antihypertenseurs). Liste des formes pharmaceutiqu |
| 5 | 0.031 | LOSARTAN POTASSIUM | COZAAR | Nomenclature | nom commercial COZAAR | COZAAR est un nom commercial de la DCI Losartan potassium (dénomination commune internationale : Losartan potassium). Nomenclature |

### Q29 - Chaîne produit–DCI–produit
**Original question:** À partir d’ACNESTOP, suis le lien vers sa DCI, puis trouve dans le graphe une autre spécialité reliée à cette DCI et au même dosage. Cite les relations utilisées.
**French question after normalization:** À partir d’ACNESTOP, suis le lien vers sa DCI, puis trouve dans le graphe une autre spécialité reliée à cette DCI et au même dosage. Cite les relations utilisées. (DCI : ACNESTOP = DCI clindamycine)
**English translation:** Not used (same query as evalue_hit3.py)
**English dictionary terms:** None
**BM25 query:** À partir d’ACNESTOP, suis le lien vers sa DCI, puis trouve dans le graphe une autre spécialité reliée à cette DCI et au même dosage. Cite les relations utilisées. (DCI : ACNESTOP = DCI clindamycine)
**Semantic query:** À partir d’ACNESTOP, suis le lien vers sa DCI, puis trouve dans le graphe une autre spécialité reliée à cette DCI et au même dosage. Cite les relations utilisées. (DCI : ACNESTOP = DCI clindamycine)

**BM25** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 44.934 | CLINDAMYCINE | ACNESTOP | Nomenclature | nom commercial ACNESTOP | ACNESTOP est un nom commercial de la DCI clindamycine (dénomination commune internationale : clindamycine). Nomenclature pharmaceu |
| 2 | 39.313 | CLINDAMYCINE | acnestop | Autre document PDF | OCR — pagination non précisée | ; la substance du médicament est rapprochée automatiquement du thésaurus. Une erreur ? Ecrive <u>z-</u> <u>nous</u> 5/7 https : // |
| 3 | 38.460 | CLINDAMYCINE | acnestop | Autre document PDF | 2 | ACNESTOP1%(10mg/ml):équivalentsenAlgerie/DwaDZ IDENTIFICATION REPERES CLINDAMYCINE DCI (Substance PPA PHOSPHATE EXPRIME active) Pr |
| 4 | 37.527 | CLINDAMYCINE | acnestop | Autre document PDF | OCR — pagination non précisée | ACNESTOP 1% (10 mg/ml) : é quivalents en Algerie I DwaDZ s une interface claire sur PC. WPS PDF DwaDZ MedicamentactifV ACNESTOP 1% |
| 5 | 34.756 | CLINDAMYCINE | acnestop | Autre document PDF | 4 | ACNESTOP1%(10mg/ml):équivalents enAlgerie/DwaDZ anti-infectieuxpourle préparations anti-acneiques a préparations anti-acnéiques pr |

**Semantic** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.884 | CLINDAMYCINE | ACNESTOP | Nomenclature | nom commercial ACNESTOP | ACNESTOP est un nom commercial de la DCI clindamycine (dénomination commune internationale : clindamycine). Nomenclature pharmaceu |
| 2 | 0.866 | CLINDAMYCINE |  | Nomenclature | DCI clindamycine | Nomenclature pharmaceutique algérienne — DCI clindamycine (code ATC J01FF01, classe Antibiotiques). Liste des formes pharmaceutiqu |
| 3 | 0.864 | CLINDAMYCINE | CLEAN-ACNE | Nomenclature | nom commercial CLEAN-ACNE | CLEAN-ACNE est un nom commercial de la DCI clindamycine (dénomination commune internationale : clindamycine). Nomenclature pharmac |
| 4 | 0.864 | CLINDAMYCINE | acnestop | Autre document PDF | 7 | ACNESTOP1%(10mg/ml):équivalentsenAlgerie/DwaDZ https://www. /medicament/enregistrement/1821/acnestop-1-10mg-ml-gel-dermique#intera |
| 5 | 0.862 | CLINDAMYCINE |  | RCP | 12 | BasedeDonneesPubliquedesMedicaments 11.DOSIMETRIE↑ Sans objet. 12.INSTRUCTIONSPOURLAPREPARATIONDES RADIOPHARMACEUTIQUES Sans objet |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.033 | CLINDAMYCINE | ACNESTOP | Nomenclature | nom commercial ACNESTOP | ACNESTOP est un nom commercial de la DCI clindamycine (dénomination commune internationale : clindamycine). Nomenclature pharmaceu |
| 2 | 0.031 | CLINDAMYCINE |  | Nomenclature | DCI clindamycine | Nomenclature pharmaceutique algérienne — DCI clindamycine (code ATC J01FF01, classe Antibiotiques). Liste des formes pharmaceutiqu |
| 3 | 0.029 | CLINDAMYCINE | acnestop | Autre document PDF | OCR — pagination non précisée | -a cnéiques a < preparations anti -a cnéiques 、 produits dermatologiques traitement de I'acne usagetopique D10AF01 clindamycine Au |
| 4 | 0.029 | CLINDAMYCINE | acnestop | Autre document PDF | 2 | ACNESTOP1%(10mg/ml):équivalentsenAlgerie/DwaDZ IDENTIFICATION REPERES CLINDAMYCINE DCI (Substance PPA PHOSPHATE EXPRIME active) Pr |
| 5 | 0.029 | CLINDAMYCINE | acnestop | Autre document PDF | 7 | ACNESTOP1%(10mg/ml):équivalentsenAlgerie/DwaDZ https://www. /medicament/enregistrement/1821/acnestop-1-10mg-ml-gel-dermique#intera |

### Q30 - Limite du graphe et abstention
**Original question:** Une question demande le niveau exact d’une interaction entre deux médicaments, mais le graphe ne contient que des liens de nomenclature et aucun passage source sur cette interaction. Que doit répondre le système, et quelles informations doit-il demander ou rechercher avant de conclure ?
**French question after normalization:** Une question demande le niveau exact d’une interaction entre deux médicaments, mais le graphe ne contient que des liens de nomenclature et aucun passage source sur cette interaction. Que doit répondre le système, et quelles informations doit-il demander ou rechercher avant de conclure ?
**English translation:** Not used (same query as evalue_hit3.py)
**English dictionary terms:** None
**BM25 query:** Une question demande le niveau exact d’une interaction entre deux médicaments, mais le graphe ne contient que des liens de nomenclature et aucun passage source sur cette interaction. Que doit répondre le système, et quelles informations doit-il demander ou rechercher avant de conclure ?
**Semantic query:** Une question demande le niveau exact d’une interaction entre deux médicaments, mais le graphe ne contient que des liens de nomenclature et aucun passage source sur cette interaction. Que doit répondre le système, et quelles informations doit-il demander ou rechercher avant de conclure ?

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
| 1 | 0.854 | NÉFOPAM |  | Autre document PDF | 8 | formulation, the gap in regulation regarding oral use of intravenous form, and the established practice based on empirical experie |
| 2 | 0.852 | NÉFOPAM |  | Autre document PDF | 3 | from the Ethical approval committee of our institution (Hospices Civils de Lyon); as no patients were involved, no written consent |
| 3 | 0.848 | NÉFOPAM |  | Notice | 8 | MINISTÈRE DU TRAVAIL, DE LA SANTÉ, DES SOLIDARITÉS ET DES FAMILLES https:// /medicament/68701965/extrait#tab-notice 8/8 |
| 4 | 0.847 | DICLOFENAC |  | RCP | 8 | mis en œuvre les précautions recommandées. Pour connaître les risques et les niveaux de contraintes spécifiques aux médicaments hy |
| 5 | 0.845 | MELOXICAM |  | RCP | 10 | circulation entérohépatique. Cet effet entraîne une augmentation de la clairance du méloxicam de 50 % et une diminution de la demi |

**Hybrid** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.026 | COTRIMOXAZOLE |  | RCP | 3 | fortes doses des deux produits (déficit en acide folique par l’association de deux 2-4 diaminopyrimidines). Contrôle régulier de l |
| 2 | 0.024 | COTRIMOXAZOLE |  | RCP | 3 | %. L'association triméthoprime-sulfaméthoxazole, et plus spécifiquement le triméthoprime, peut interférer avec le dosage du méthot |
| 3 | 0.016 | NÉFOPAM |  | Autre document PDF | 8 | formulation, the gap in regulation regarding oral use of intravenous form, and the established practice based on empirical experie |
| 4 | 0.016 | SPIRONOLACTONE |  | Notice | 5 | ALDACTONE 75 mg, comprimé sécable contient du lactose et du sodium. Si votre médecin vous a informé(e) d'une intolérance à certain |
| 5 | 0.016 | NÉFOPAM |  | Autre document PDF | 3 | from the Ethical approval committee of our institution (Hospices Civils de Lyon); as no patients were involved, no written consent |

