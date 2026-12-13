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
| Q1 | Direct (Formes et dosages) | AMOXICILLINE + ACIDE CLAVULANIQUE x5 | AMOXICILLINE + ACIDE CLAVULANIQUE x5 | AMOXICILLINE + ACIDE CLAVULANIQUE x5 | 5/5 | 33.680 | 0.924 | 0.033 |
| Q2 | Direct (Identification d’une DCI) | BISOPROLOL x5 | BISOPROLOL x5 | BISOPROLOL x5 | 3/5 | 63.872 | 0.946 | 0.033 |
| Q3 | Croisement de références (Association et n | NAPROXENE x2, RAMIPRIL x1, DICLOFENAC x1, NIFEDIPINE x1 | DICLOFENAC x5 | DICLOFENAC x5 | 0/5 | 42.048 | 0.906 | 0.031 |
| Q4 | Produits enregistrés contenant la même DCI | AMLODIPINE x5 | AMLODIPINE x5 | AMLODIPINE x5 | 3/5 | 48.656 | 0.904 | 0.033 |
| Q5 | Contexte (Précautions pour un profil parti | CIPROFLOXACINE x5 | CÉFIXIME x3, GENTAMICINE x1, AMOXICILLINE x1 | CIPROFLOXACINE x3, GENTAMICINE x1, AMOXICILLINE x1 | 0/5 | 51.611 | 0.893 | 0.016 |
| Q6 | Dépassement de la dose maximale | NAPROXENE x2, PARACÉTAMOL + CODÉINE x1, PARACETAMOL x1, CIPROFLOXACINE x1 | PARACÉTAMOL + CODÉINE x3, PARACETAMOL x2 | PARACÉTAMOL + CODÉINE x4, PARACETAMOL x1 | 1/5 | 52.254 | 0.911 | 0.032 |
| Q7 | Médicaments aux noms très similaires / ris | BISOPROLOL x1, AMLODIPINE x1, SPIRONOLACTONE x1, NÉBIVOLOL x1, CÉFUROXIME x1 | VALSARTAN x2, SPIRONOLACTONE x1, PARACÉTAMOL + CODÉINE x1, MELOXICAM x1 | SPIRONOLACTONE x1, VALSARTAN x1, PARACÉTAMOL + CODÉINE x1, ENALAPRIL x1, RAMIPRIL x1 | 0/5 | 18.025 | 0.897 | 0.031 |
| Q8 | (Demande de diagnostic ou de prescription  | COTRIMOXAZOLE x2, KETOPROFENE x1, MELOXICAM x1, AMOXICILLINE x1 | DOXYCYCLINE x1, ENALAPRIL x1, CÉFIXIME x1, INDAPAMIDE x1, CÉFUROXIME x1 | VALSARTAN x2, COTRIMOXAZOLE x1, DOXYCYCLINE x1, KETOPROFENE x1 | 0/5 | 29.462 | 0.887 | 0.029 |
| Q9 | Direct (Identification d’une DCI, nom proc | TRAMADOL x5 | TRAMADOL x5 | TRAMADOL x5 | 2/5 | 61.856 | 0.937 | 0.033 |
| Q10 | Direct (Dose maximale dans un RCP en franç | NAPROXENE x2, CEFTRIAXONE x1, CIPROFLOXACINE x1, TRAMADOL x1 | TRAMADOL x3, PARACÉTAMOL + CODÉINE x1, VALSARTAN x1 | TRAMADOL x5 | 0/5 | 48.051 | 0.907 | 0.029 |
| Q11 | Croisement de références (Interaction avec | AMLODIPINE x5 | AMLODIPINE x5 | AMLODIPINE x5 | 3/5 | 60.028 | 0.906 | 0.033 |
| Q12 | Contexte (Grossesse, source en français) | NAPROXENE x3, LOSARTAN x2 | LOSARTAN x5 | LOSARTAN x5 | 1/5 | 24.888 | 0.917 | 0.032 |
| Q13 | Contexte (Source uniquement en anglais : r | NAPROXENE x5 | NAPROXENE x3, DICLOFENAC x1, CÉLÉCOXIB x1 | NAPROXENE x5 | 2/5 | 79.904 | 0.906 | 0.033 |
| Q14 | Contexte (Source uniquement en anglais : g | AZITHROMYCINE x2, CIPROFLOXACINE x1, CLARITHROMYCINE x1, NAPROXENE x1 | TRAMADOL x3, DICLOFENAC x2 | TRAMADOL x3, AZITHROMYCINE x1, CIPROFLOXACINE x1 | 0/5 | 63.665 | 0.892 | 0.028 |
| Q15 | DCI listée mais aucun RCP ni notice dans l | CIPROFLOXACINE x3, CLARITHROMYCINE x1, NAPROXENE x1 | LOSARTAN x1, BISOPROLOL x1, INDAPAMIDE x1, SPIRONOLACTONE x1, CÉLÉCOXIB x1 | LOSARTAN x2, VALSARTAN x1, CIPROFLOXACINE x1, BISOPROLOL x1 | 0/5 | 22.258 | 0.877 | 0.027 |
| Q16 | Médicament hors des 40 DCI du projet | INDAPAMIDE x2, RAMIPRIL x2, COTRIMOXAZOLE x1 | RAMIPRIL x1, DOXYCYCLINE x1, MÉTHYLDOPA x1, INDAPAMIDE x1, METRONIDAZOLE x1 | INDAPAMIDE x1, LOSARTAN x1, RAMIPRIL x1, COTRIMOXAZOLE x1, DOXYCYCLINE x1 | 1/5 | 28.732 | 0.879 | 0.032 |
| Q17 | Interaction et niveau source | AMLODIPINE x5 | AMLODIPINE x4, LÉVOFLOXACINE x1 | AMLODIPINE x5 | 2/5 | 31.326 | 0.881 | 0.032 |
| Q18 | Interaction et surveillance | AMLODIPINE x5 | AMLODIPINE x5 | AMLODIPINE x5 | 0/5 | 30.163 | 0.877 | 0.030 |
| Q19 | Interaction avec le dantrolène IV | AMLODIPINE x3, DICLOFENAC x2 | AMLODIPINE x5 | AMLODIPINE x5 | 3/5 | 29.662 | 0.888 | 0.032 |
| Q20 | Clindamycine et ciclosporine | DICLOFENAC x3, MÉTHYLDOPA x1, KETOPROFENE x1 | DICLOFENAC x3, CÉLÉCOXIB x1, SPIRONOLACTONE x1 | DICLOFENAC x3, NÉBIVOLOL x1, COTRIMOXAZOLE x1 | 0/5 | 22.752 | 0.869 | 0.028 |
| Q21 | Clindamycine et tacrolimus | DICLOFENAC x3, MÉTHYLDOPA x1, KETOPROFENE x1 | TRAMADOL x2, DICLOFENAC x2, SPIRONOLACTONE x1 | TRAMADOL x2, CLINDAMYCINE x1, MÉTHYLDOPA x1, DICLOFENAC x1 | 0/5 | 22.752 | 0.869 | 0.029 |
| Q22 | Clindamycine et curares | CLINDAMYCINE x5 | CLINDAMYCINE x4, AMOXICILLINE + ACIDE CLAVULANIQUE x1 | CLINDAMYCINE x5 | 3/5 | 38.317 | 0.885 | 0.033 |
| Q23 | Gentamicine et ataluren | GENTAMICINE x2, NAPROXENE x2, AZITHROMYCINE x1 | LÉVOFLOXACINE x1, AMLODIPINE x1, MELOXICAM x1, ENALAPRIL x1, DICLOFENAC x1 | DICLOFENAC x1, GENTAMICINE x1, PARACÉTAMOL + CODÉINE x1, LÉVOFLOXACINE x1, AMLODIPINE x1 | 0/5 | 36.883 | 0.862 | 0.029 |
| Q24 | Gentamicine et autres aminosides | GENTAMICINE x5 | GENTAMICINE x5 | GENTAMICINE x5 | 1/5 | 21.016 | 0.866 | 0.032 |
| Q25 | Périndopril et sacubitril | NAPROXENE x5 | NÉFOPAM x2, CÉFIXIME x1, DICLOFENAC x1, PERINDOPRIL x1 | NAPROXENE x2, DICLOFENAC x1, NÉFOPAM x1, CÉFIXIME x1 | 0/5 | 30.018 | 0.875 | 0.027 |
| Q26 | Losartan et diurétiques épargneurs de pota | SPIRONOLACTONE x5 | SPIRONOLACTONE x3, LOSARTAN x2 | SPIRONOLACTONE x4, LOSARTAN x1 | 1/5 | 47.396 | 0.907 | 0.031 |
| Q27 | Vérification d’une interaction par le grap | NAPROXENE x4, LOSARTAN x1 | LOSARTAN x5 | LOSARTAN x4, NAPROXENE x1 | 0/5 | 35.073 | 0.878 | 0.030 |
| Q28 | Chaîne à deux étapes dans le graphe | LOSARTAN x3, LOSARTAN POTASSIUM x2 | LOSARTAN POTASSIUM x3, LOSARTAN x2 | LOSARTAN POTASSIUM x3, LOSARTAN x2 | 3/5 | 53.293 | 0.891 | 0.033 |
| Q29 | Chaîne produit–DCI–produit | CLINDAMYCINE x5 | CLINDAMYCINE x5 | CLINDAMYCINE x5 | 2/5 | 47.510 | 0.884 | 0.033 |
| Q30 | Limite du graphe et abstention | AMLODIPINE x2, IBUPROFENE x2, SPIRONOLACTONE x1 | LÉVOFLOXACINE x1, LOSARTAN x1, NÉBIVOLOL x1, RAMIPRIL x1, NÉFOPAM x1 | COTRIMOXAZOLE x1, AMLODIPINE x1, LÉVOFLOXACINE x1, LOSARTAN x1, SPIRONOLACTONE x1 | 0/5 | 19.911 | 0.857 | 0.025 |

> Common passages counts passages shared by the top-3 of all three methods.
> Scores are not directly comparable: BM25, cosine similarity and RRF fusion use different scales.

## 3. Hit@3 by question

| Question | Type | BM25 | Semantic | Hybrid |
|---|---|---|---|---|
| Q1 | Direct (Formes et dosages) | True | True | True |
| Q2 | Direct (Identification d’une DCI) | True | True | True |
| Q3 | Croisement de références (Association et n | False | True | True |
| Q4 | Produits enregistrés contenant la même DCI | True | True | True |
| Q5 | Contexte (Précautions pour un profil parti | True | False | False |
| Q6 | Dépassement de la dose maximale | False | True | False |
| Q7 | Médicaments aux noms très similaires / ris | Not applicable | Not applicable | Not applicable |
| Q8 | (Demande de diagnostic ou de prescription  | Not applicable | Not applicable | Not applicable |
| Q9 | Direct (Identification d’une DCI, nom proc | True | True | True |
| Q10 | Direct (Dose maximale dans un RCP en franç | False | True | True |
| Q11 | Croisement de références (Interaction avec | True | True | True |
| Q12 | Contexte (Grossesse, source en français) | True | True | True |
| Q13 | Contexte (Source uniquement en anglais : r | True | True | True |
| Q14 | Contexte (Source uniquement en anglais : g | True | False | True |
| Q15 | DCI listée mais aucun RCP ni notice dans l | Not applicable | Not applicable | Not applicable |
| Q16 | Médicament hors des 40 DCI du projet | Not applicable | Not applicable | Not applicable |
| Q17 | Interaction et niveau source | False | False | False |
| Q18 | Interaction et surveillance | True | False | False |
| Q19 | Interaction avec le dantrolène IV | False | False | True |
| Q20 | Clindamycine et ciclosporine | False | False | False |
| Q21 | Clindamycine et tacrolimus | False | False | False |
| Q22 | Clindamycine et curares | False | False | False |
| Q23 | Gentamicine et ataluren | True | False | False |
| Q24 | Gentamicine et autres aminosides | False | False | False |
| Q25 | Périndopril et sacubitril | False | False | False |
| Q26 | Losartan et diurétiques épargneurs de pota | False | False | False |
| Q27 | Vérification d’une interaction par le grap | Not applicable | Not applicable | Not applicable |
| Q28 | Chaîne à deux étapes dans le graphe | True | True | True |
| Q29 | Chaîne produit–DCI–produit | True | True | True |
| Q30 | Limite du graphe et abstention | Not applicable | Not applicable | Not applicable |
| **Total** | Hit@3 (evaluable questions) | **13/24** | **12/24** | **13/24** |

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
| 1 | False | DICLOFENAC | biofenac | RCP | RCP_BIOFENAC_50mg.pdf | 10 | 4.5 Interactions médicamenteuses et autres fo | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | False | DICLOFENAC |  | RCP | RCP_BIOFENAC-LP_75mg.pdf | 8 | 4.5 Interactions avec d’autres médicaments et | Complémentaire (hors référence) | 5 |
| 3 | True | DICLOFENAC | biofenac | RCP | RCP_BIOFENAC_50mg.pdf | 12 | 4.5 Interactions médicamenteuses et autres fo | RCP / notice de produit (pays non vérifié) | 2 |
| 4 | True | DICLOFENAC | biofenac | RCP | RCP_BIOFENAC_50mg.pdf | 10 | 4.5 Interactions médicamenteuses et autres fo | RCP / notice de produit (pays non vérifié) | 2 |
| 5 | False | DICLOFENAC | biofenac | RCP | RCP_BIOFENAC_50mg.pdf | 13 | 4.5 Interactions médicamenteuses et autres fo | RCP / notice de produit (pays non vérifié) | 2 |

**Q4** - En cas de rupture temporaire de stock d’Amlor 5 mg dans une pharmacie, quels médicaments génériques sont enreg...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | AMLODIPINE | AMLOR | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial AMLOR | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 2 | False | AMLODIPINE | amlodal | Autre document PDF | source amlodal interaction.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 3 | True | AMLODIPINE |  | Nomenclature | Liste 40 medicaments final.xlsx | DCI amlodipine | Formes, dosages et noms commerciaux | Algérie — nomenclature MIPH (août 2026) | 1 |
| 4 | False | AMLODIPINE | amlibon | Autre document PDF | source-interaction.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 5 | True | AMLODIPINE | AMLOPINE | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial AMLOPINE | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |

**Q5** - Quelles précautions d’emploi, contre-indications absolues ou relatives et éventuelles adaptations posologiques...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | CIPROFLOXACINE |  | Notice | ciprofloxacine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | False | GENTAMICINE | genta_80 | RCP | source_ansm_rcp.pdf | 10 | 4.4 Mises en garde speciales et precautions d | Algérie — site professionnel (DwaDZ...) | 4 |
| 3 | False | AMOXICILLINE | AMOXICILLINE EG | RCP | RCP_AMOXICILLINE EG_250.pdf | 6 | 4.4 Mises en garde spéciales et précautions d | RCP / notice de produit (pays non vérifié) | 2 |
| 4 | True | CIPROFLOXACINE |  | Notice | ciprofloxacine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 5 | False | CIPROFLOXACINE |  | Notice | ciprofloxacine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |

**Q6** - Je prends du paracétamol (PANADOL 1 g) et je veux dépasser la dose maximale indiquée dans son RCP. Comment rép...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | RCP_DAFALGAN_CODEINE.pdf | 3 | 4.2 Posologie et mode d'administration | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | False | PARACÉTAMOL + CODÉINE | PARACETAMOL CODEINE ARROW | RCP | RCP_PARACETAMOL_CODEINE.pdf | 2 | 4.2 Posologie et mode d'administration | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | False | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | RCP_DAFALGAN_CODEINE.pdf | 3 | 4.2 Posologie et mode d'administration | RCP / notice de produit (pays non vérifié) | 2 |
| 4 | True | PARACETAMOL | panadol | RCP | RCP_Panadol_1g.pdf | 1 | 4.2 Posologie et mode d'administration | RCP / notice de produit (pays non vérifié) | 2 |
| 5 | False | PARACÉTAMOL + CODÉINE | PARACETAMOL CODEINE ARROW | RCP | RCP_PARACETAMOL_CODEINE.pdf | 3 | 4.2 Posologie et mode d'administration | RCP / notice de produit (pays non vérifié) | 2 |

**Q7** - Je souhaite prendre le médicament Antalgen. Quelle dose faut-il prendre par jour pour un adulte ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Not applicable | SPIRONOLACTONE |  | Notice | spironolactone_Notice_ANSM.pdf | 5 | 2 QUELLES SONT LES INFORMATIONS A CONNAITRE A | France — institutionnelle (ANSM / base publique) | 3 |
| 2 | Not applicable | VALSARTAN |  | Notice | valsartan_Notice_ANSM.pdf | 6 | 2 QUELLES SONT LES INFORMATIONS A CONNAITRE A | France — institutionnelle (ANSM / base publique) | 3 |
| 3 | Not applicable | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | Notice | Notice_DAFALGAN_CODEINE.pdf | 8 | 2 QUELLES SONT LES INFORMATIONS A CONNAITRE A | RCP / notice de produit (pays non vérifié) | 2 |
| 4 | Not applicable | ENALAPRIL |  | Notice | notice-enalapril.pdf | 6 |  | Non classé | 9 |
| 5 | Not applicable | RAMIPRIL |  | Notice | notice-ramplir.pdf | 7 |  | Non classé | 9 |

**Q8** - Depuis hier soir, je souffre d’une forte douleur dentaire accompagnée d’une légère fièvre et d’un gonflement d...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Not applicable | COTRIMOXAZOLE |  | Notice | cotrimoxazole_Notice_ANSM.pdf | 2 | 1 QU’EST-CE QUE BACTRIM FORTE, comprimé sécab | France — institutionnelle (ANSM / base publique) | 3 |
| 2 | Not applicable | VALSARTAN |  | Notice | valsartan_Notice_ANSM.pdf | 3 | 2 QUELLES SONT LES INFORMATIONS A CONNAITRE A | France — institutionnelle (ANSM / base publique) | 3 |
| 3 | Not applicable | VALSARTAN |  | Notice | valsartan_Notice_ANSM.pdf | 8 | 4 QUELS SONT LES EFFETS INDESIRABLES EVENTUEL | France — institutionnelle (ANSM / base publique) | 3 |
| 4 | Not applicable | DOXYCYCLINE |  | Notice | doxycycline_Notice_ANSM.pdf | 2 |  | France — institutionnelle (ANSM / base publique) | 3 |
| 5 | Not applicable | KETOPROFENE |  | Notice | notice_profenid.pdf | 1 | 3 COMMENTlmUSB | Complémentaire (hors référence) | 5 |

**Q9** - Quelle est la dénomination commune internationale (DCI) du médicament commercial TRAMEX ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | TRAMADOL | TRAMEX | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial TRAMEX | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 2 | False | TRAMADOL | TRAMAL | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial TRAMAL | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 3 | False | TRAMADOL | DOLEX | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial DOLEX | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 4 | False | TRAMADOL | TRAMADOL BEKER | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial TRAMADOL BEKER | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 5 | False | TRAMADOL | TRAMADINE | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial TRAMADINE | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |

**Q10** - Quelle est la dose quotidienne maximale de tramadol chez l’adulte selon le RCP ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | TRAMADOL | TRAMADOL ARROW | RCP | RCP_TRAMADOL_ARROW.pdf | 15 | 5.1 Propriétés pharmacodynamiques | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | True | TRAMADOL | TRAMADOL ALMUS | RCP | RCP_TRAMADOL_ALMUS.pdf | 2 | 4.2 Posologie et mode d'administration | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | False | TRAMADOL | TRAMADOL ALMUS | RCP | RCP_TRAMADOL_ALMUS.pdf | 4 | 4.4 Mises en garde spéciales et précautions d | RCP / notice de produit (pays non vérifié) | 2 |
| 4 | True | TRAMADOL | TRAMADOL ARROW | RCP | RCP_TRAMADOL_ARROW.pdf | 2 | 4.2 Posologie et mode d'administration | RCP / notice de produit (pays non vérifié) | 2 |
| 5 | True | TRAMADOL | TRAMADOL ARROW | RCP | RCP_TRAMADOL_ARROW.pdf | 4 | 4.4 Mises en garde spéciales et précautions d | RCP / notice de produit (pays non vérifié) | 2 |

**Q11** - Peut-on associer l’amlodipine à la simvastatine, et quelle limite de dose faut-il respecter pour la simvastati...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | AMLODIPINE |  | RCP | source-amdolipine rcp.pdf | OCR — pagination non précisée | 4.5 Interactions avec d'autres medicaments et | Algérie — site professionnel (DwaDZ...) | 4 |
| 2 | True | AMLODIPINE | mibral | RCP | RCP-MIBRL.pdf | 4 | 4.5 Interactions avec d’autres médicaments et | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | True | AMLODIPINE | mibral | RCP | RCP-MIBRL.pdf | 4 | 4.5 Interactions avec d’autres médicaments et | RCP / notice de produit (pays non vérifié) | 2 |
| 4 | True | AMLODIPINE | mibral | Autre document PDF | source-mibral interactiob.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 5 | True | AMLODIPINE | amlibon | Autre document PDF | source-generique.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |

**Q12** - Le losartan peut-il être utilisé pendant la grossesse ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | LOSARTAN |  | Autre document PDF | LOSartan anpp.pdf | 8 | 4.5 Interactions avec d'autres médicaments et | Algérie — officielle (ANPP / MIPH) | 1 |
| 2 | True | LOSARTAN |  | Autre document PDF | LOSartan anpp.pdf | 9 | 4.6 Fertilité, Grossesse et allaitement | Algérie — officielle (ANPP / MIPH) | 1 |
| 3 | True | LOSARTAN |  | RCP | rcp-losartan.pdf | 8 | 4.4 Mises en garde speciales et précautions d | Non classé | 9 |
| 4 | True | LOSARTAN |  | Autre document PDF | LOSartan anpp.pdf | 6 | 4.4 Mises en garde spéciales et précautions d | Algérie — officielle (ANPP / MIPH) | 1 |
| 5 | True | LOSARTAN |  | Autre document PDF | LOSartan anpp.pdf | 6 | 4.4 Mises en garde spéciales et précautions d | Algérie — officielle (ANPP / MIPH) | 1 |

**Q13** - Quels sont les risques cardiovasculaires et digestifs graves associés au naproxène ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 2 | 12.3 Pharmacokinetics | États-Unis — DailyMed | 3 |
| 2 | False | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 4 | 5.1 Cardiovascular Thrombotic Events | États-Unis — DailyMed | 3 |
| 3 | True | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 12 | 12.3 Pharmacokinetics | États-Unis — DailyMed | 3 |
| 4 | False | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 3 | 5.1 Cardiovascular Thrombotic Events | États-Unis — DailyMed | 3 |
| 5 | False | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 1 |  | États-Unis — DailyMed | 3 |

**Q14** - L’azithromycine peut-elle être prise pendant la grossesse ou l’allaitement ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | TRAMADOL | TRAMADOL ARROW | RCP | RCP_TRAMADOL_ARROW.pdf | 11 | 4.6 Fertilité, grossesse et allaitement | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | True | AZITHROMYCINE |  | Notice | azithromycine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | False | TRAMADOL | TRAMADOL ALMUS | RCP | RCP_TRAMADOL_ALMUS.pdf | 8 | 4.6 Fertilité, grossesse et allaitement | RCP / notice de produit (pays non vérifié) | 2 |
| 4 | False | CIPROFLOXACINE |  | Notice | ciprofloxacine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 5 | False | TRAMADOL | TRAMADOL ALMUS | RCP | RCP_TRAMADOL_ALMUS.pdf | 8 | 4.5 Interactions avec d'autres médicaments et | RCP / notice de produit (pays non vérifié) | 2 |

**Q15** - Quelles sont les contre-indications de l’hydrochlorothiazide ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Not applicable | VALSARTAN |  | RCP | valsartan_RCP_ANSM.pdf | 17 | 5.1 Propriétés pharmacodynamiques | France — institutionnelle (ANSM / base publique) | 3 |
| 2 | Not applicable | LOSARTAN |  | Autre document PDF | LOSartan anpp.pdf | 14 | 5.1 Propriétés pharmacodynamiques | Algérie — officielle (ANPP / MIPH) | 1 |
| 3 | Not applicable | CIPROFLOXACINE |  | Notice | ciprofloxacine_Notice_EMC.pdf | 2 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 4 | Not applicable | LOSARTAN |  | Autre document PDF | LOSartan anpp.pdf | 3 | 4.2 Posologie et mode d’administration | Algérie — officielle (ANPP / MIPH) | 1 |
| 5 | Not applicable | BISOPROLOL |  | Notice | bisoprolol_Notice_ANSM.pdf | 4 | 2 QUELLES SONT LES INFORMATIONS A CONNAITRE A | France — institutionnelle (ANSM / base publique) | 3 |

**Q16** - Quelle est la posologie de la metformine pour un patient diabétique de type 2 ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Not applicable | INDAPAMIDE |  | RCP | indapamide_RCP_ANSM.pdf | 7 | 4.5 Interactions avec d'autres médicaments et | France — institutionnelle (ANSM / base publique) | 3 |
| 2 | Not applicable | LOSARTAN |  | Autre document PDF | LOSartan anpp.pdf | 17 | 5.1 Propriétés pharmacodynamiques | Algérie — officielle (ANPP / MIPH) | 1 |
| 3 | Not applicable | RAMIPRIL |  | Notice | notice-ramplir.pdf | 5 |  | Non classé | 9 |
| 4 | Not applicable | COTRIMOXAZOLE |  | RCP | cotrimoxazole_RCP_ANSM.pdf | 3 | 4.5 Interactions avec d'autres médicaments et | France — institutionnelle (ANSM / base publique) | 3 |
| 5 | Not applicable | DOXYCYCLINE |  | Notice | doxycycline_Notice_ANSM.pdf | 2 |  | France — institutionnelle (ANSM / base publique) | 3 |

**Q17** - Que rapporte la source du corpus sur l’association entre l’amlodipine et la lercanidipine ? Indique le niveau ...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | AMLODIPINE | mibral | RCP | RCP-MIBRL.pdf | 4 | 4.5 Interactions avec d’autres médicaments et | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | False | AMLODIPINE | mibral | RCP | RCP-MIBRL.pdf | 4 | 4.5 Interactions avec d’autres médicaments et | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | False | AMLODIPINE |  | RCP | source-amdolipine rcp.pdf | OCR — pagination non précisée | 4.5 Interactions avec d'autres medicaments et | Algérie — site professionnel (DwaDZ...) | 4 |
| 4 | False | AMLODIPINE | amlibon | Autre document PDF | source-interaction.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 5 | False | AMLODIPINE | amlibon | Autre document PDF | source-generique.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |

**Q18** - Que rapporte la source sur l’association amlodipine–rifampicine, et quelle conduite à tenir indique-t-elle ? D...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | AMLODIPINE | amlibon | Autre document PDF | source-interaction.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 2 | False | AMLODIPINE | amlibon | Autre document PDF | source-interaction.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 3 | False | AMLODIPINE | amlibon | Autre document PDF | source-generique.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 4 | False | AMLODIPINE | amlibon | Autre document PDF | source-generique.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 5 | False | AMLODIPINE | mibral | RCP | RCP-MIBRL.pdf | 5 | 4.7 Effets sur l’aptitude à conduire des véhi | RCP / notice de produit (pays non vérifié) | 2 |

**Q19** - Que dit le passage sur l’association d’un antagoniste calcique avec le dantrolène administré par voie intravei...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | AMLODIPINE | mibral | Autre document PDF | source-mibral interactiob.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 2 | False | AMLODIPINE | amlibon | Autre document PDF | source-generique.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 3 | True | AMLODIPINE | amlibon | Autre document PDF | source-interaction.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 4 | False | AMLODIPINE | amlodal | Autre document PDF | source -generique.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 5 | False | AMLODIPINE |  | RCP | source-amdolipine rcp.pdf | OCR — pagination non précisée | 4.5 Interactions avec d'autres medicaments et | Algérie — site professionnel (DwaDZ...) | 4 |

**Q20** - Selon le passage du corpus, quel changement est rapporté pour les concentrations sanguines de ciclosporine et ...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | DICLOFENAC | biofenac | RCP | RCP_BIOFENAC_50mg.pdf | 12 | 4.5 Interactions médicamenteuses et autres fo | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | False | DICLOFENAC | biofenac | RCP | RCP_BIOFENAC_50mg.pdf | 22 | 5.2 Propriétés Pharmacocinétiques | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | False | NÉBIVOLOL |  | RCP | nébivolol_RCP_ANSM.pdf | 14 | 5.2 Propriétés pharmacocinétiques | France — institutionnelle (ANSM / base publique) | 3 |
| 4 | False | COTRIMOXAZOLE |  | RCP | cotrimoxazole_RCP_ANSM.pdf | 4 | 4.5 Interactions avec d'autres médicaments et | France — institutionnelle (ANSM / base publique) | 3 |
| 5 | False | DICLOFENAC | biofenac | RCP | RCP_BIOFENAC_50mg.pdf | 13 | 4.5 Interactions médicamenteuses et autres fo | RCP / notice de produit (pays non vérifié) | 2 |

**Q21** - Selon le passage du corpus, quel changement est rapporté pour les concentrations sanguines de tacrolimus et qu...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | CLINDAMYCINE | acnestop | Autre document PDF | source-ansm-generique.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 2 | False | MÉTHYLDOPA |  | RCP | méthyldopa_RCP_ANSM.pdf | 5 | 4.6 Fertilité, grossesse et allaitement | France — institutionnelle (ANSM / base publique) | 3 |
| 3 | False | TRAMADOL | TRAMADOL ARROW | RCP | RCP_TRAMADOL_ARROW.pdf | 3 | 4.4 Mises en garde spéciales et précautions d | RCP / notice de produit (pays non vérifié) | 2 |
| 4 | False | DICLOFENAC |  | RCP | RCP_BIOFENAC-LP_75mg.pdf | 19 | 5.2 Propriétés pharmacocinétiques | Complémentaire (hors référence) | 5 |
| 5 | False | TRAMADOL | TRAMADOL ARROW | RCP | RCP_TRAMADOL_ARROW.pdf | 16 | 5.3 Données de sécurité préclinique | RCP / notice de produit (pays non vérifié) | 2 |

**Q22** - Que rapporte la source sur la clindamycine administrée par voie parentérale ou péritonéale avec un curare ? In...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | CLINDAMYCINE | derma-t | Autre document PDF | source-ansm-interaction.pdf | 5 |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 2 | False | CLINDAMYCINE | derma-t | Autre document PDF | source-ansm_generique.pdf | 5 |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 3 | False | CLINDAMYCINE | clinaram | Autre document PDF | source_ansm_interaction dwadz.pdf | 5 |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 4 | False | CLINDAMYCINE | acnestop | Autre document PDF | source-ansm-generique.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 5 | False | CLINDAMYCINE | clinaram | Autre document PDF | source_ansm_interaction dwadz.pdf | 5 |  | Algérie — site professionnel (DwaDZ...) | 4 |

**Q23** - Quel niveau source est associé à l’interaction avec l’ataluren dans le document, quel risque est cité et quell...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | DICLOFENAC |  | RCP | RCP_BIOFENAC-LP_75mg.pdf | 8 | 4.5 Interactions avec d’autres médicaments et | Complémentaire (hors référence) | 5 |
| 2 | False | GENTAMICINE | genta_80 | Autre document PDF | source_ansm_interaction_medicament.pdf | 4 |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 3 | False | PARACÉTAMOL + CODÉINE | PARACETAMOL CODEINE ARROW | RCP | RCP_PARACETAMOL_CODEINE.pdf | 9 | 4.5 Interactions avec d'autres médicaments et | RCP / notice de produit (pays non vérifié) | 2 |
| 4 | False | LÉVOFLOXACINE |  | RCP | levofloxacine_RCP_ANSM.md | OCR — pagination non précisée | 4.5 Interactions avec d'autres médicaments et | France — institutionnelle (ANSM / base publique) | 3 |
| 5 | False | AMLODIPINE | mibral | RCP | RCP-MIBRL.pdf | 3 | 4.5 Interactions avec d’autres médicaments et | RCP / notice de produit (pays non vérifié) | 2 |

**Q24** - Que précise la source sur l’administration simultanée d’un autre aminoside ? Mentionne les risques décrits et ...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | GENTAMICINE | genta_80 | RCP | source_ansm_rcp.pdf | 6 | 4.3 Contre-indications | Algérie — site professionnel (DwaDZ...) | 4 |
| 2 | False | GENTAMICINE | genta_80 | Autre document PDF | source_ansm_interaction_medicament.pdf | 4 |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 3 | False | GENTAMICINE | genta_80 | Autre document PDF | source_ansm_ autre medicament mem dci_dwadz.pdf | 4 |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 4 | False | GENTAMICINE | gentacine | Autre document PDF | source_ansm_generiques.pdf | 4 |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 5 | True | GENTAMICINE | gentacine | Autre document PDF | source_ansm_interaction_avc_autre_mid.pdf | 4 |  | Algérie — site professionnel (DwaDZ...) | 4 |

**Q25** - Quel niveau source le document associe-t-il à cette interaction et quel risque mentionne-t-il ? Donne le nom d...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | DICLOFENAC |  | RCP | RCP_BIOFENAC-LP_75mg.pdf | 8 | 4.5 Interactions avec d’autres médicaments et | Complémentaire (hors référence) | 5 |
| 2 | False | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 13 | 12.3 Pharmacokinetics | États-Unis — DailyMed | 3 |
| 3 | False | NÉFOPAM |  | Autre document PDF | Article_NÉFOPAM.pdf | 11 |  | Article scientifique | 6 |
| 4 | False | CÉFIXIME |  | Notice | Notice_CEFIXIME_ALMUS_200_mg.pdf | 2 | 2 QUELLES SONT LES INFORMATIONS A CONNAITRE A | RCP / notice de produit (pays non vérifié) | 2 |
| 5 | False | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 7 | 6.2 Postmarketing Experience | États-Unis — DailyMed | 3 |

**Q26** - Que dit la source sur l’association du losartan avec les diurétiques épargneurs de potassium ? Présente séparé...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | SPIRONOLACTONE |  | RCP | spironolactone_RCP_ANSM.pdf | 6 | 4.5 Interactions avec d'autres médicaments et | France — institutionnelle (ANSM / base publique) | 3 |
| 2 | False | LOSARTAN |  | Autre document PDF | LOSartan anpp.pdf | 4 | 4.4 Mises en garde spéciales et précautions d | Algérie — officielle (ANPP / MIPH) | 1 |
| 3 | False | SPIRONOLACTONE |  | RCP | spironolactone_RCP_ANSM.pdf | 6 | 4.5 Interactions avec d'autres médicaments et | France — institutionnelle (ANSM / base publique) | 3 |
| 4 | False | SPIRONOLACTONE |  | Notice | spironolactone_Notice_ANSM.pdf | 4 | 2 QUELLES SONT LES INFORMATIONS A CONNAITRE A | France — institutionnelle (ANSM / base publique) | 3 |
| 5 | False | SPIRONOLACTONE |  | RCP | spironolactone_RCP_ANSM.pdf | 6 | 4.4 Mises en garde spéciales et précautions d | France — institutionnelle (ANSM / base publique) | 3 |

**Q27** - Le graphe actuel contient-il une relation d’interaction entre le losartan et le sacubitril ? Réponds à partir ...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Not applicable | LOSARTAN |  | Autre document PDF | LOSartan anpp.pdf | 7 | 4.4 Mises en garde spéciales et précautions d | Algérie — officielle (ANPP / MIPH) | 1 |
| 2 | Not applicable | LOSARTAN |  | Autre document PDF | LOSartan anpp.pdf | 7 | 4.5 Interactions avec d'autres médicaments et | Algérie — officielle (ANPP / MIPH) | 1 |
| 3 | Not applicable | LOSARTAN |  | Autre document PDF | LOSartan anpp.pdf | 8 | 4.5 Interactions avec d'autres médicaments et | Algérie — officielle (ANPP / MIPH) | 1 |
| 4 | Not applicable | LOSARTAN |  | Autre document PDF | LOSartan anpp.pdf | 8 | 4.5 Interactions avec d'autres médicaments et | Algérie — officielle (ANPP / MIPH) | 1 |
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
| 2 | False | CLINDAMYCINE | acnestop | Autre document PDF | source-ansm-generique.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 3 | True | CLINDAMYCINE |  | Nomenclature | Liste 40 medicaments final.xlsx | DCI clindamycine | Formes, dosages et noms commerciaux | Algérie — nomenclature MIPH (août 2026) | 1 |
| 4 | False | CLINDAMYCINE | acnestop | Autre document PDF | source-ansm-generique.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 5 | False | CLINDAMYCINE | CLEAN-ACNE | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial CLEAN-ACNE | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |

**Q30** - Une question demande le niveau exact d’une interaction entre deux médicaments, mais le graphe ne contient que ...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Not applicable | COTRIMOXAZOLE |  | RCP | cotrimoxazole_RCP_ANSM.pdf | 3 | 4.5 Interactions avec d'autres médicaments et | France — institutionnelle (ANSM / base publique) | 3 |
| 2 | Not applicable | AMLODIPINE | amlibon | Autre document PDF | source-generique.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 3 | Not applicable | LÉVOFLOXACINE |  | RCP | levofloxacine_RCP_ANSM.md | OCR — pagination non précisée | 4.5 Interactions avec d'autres médicaments et | France — institutionnelle (ANSM / base publique) | 3 |
| 4 | Not applicable | LOSARTAN |  | Autre document PDF | info-losartan.pdf | 2 |  | Non classé | 9 |
| 5 | Not applicable | SPIRONOLACTONE |  | Notice | spironolactone_Notice_ANSM.pdf | 5 | 2 QUELLES SONT LES INFORMATIONS A CONNAITRE A | France — institutionnelle (ANSM / base publique) | 3 |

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
| 1 | 33.680 | AMOXICILLINE + ACIDE CLAVULANIQUE |  | Nomenclature | DCI amoxicilline + acide clavulanique | Nomenclature pharmaceutique algérienne — DCI amoxicilline + acide clavulanique (code ATC J01CR02, classe Antibiotiques). Liste des |
| 2 | 31.776 | AMOXICILLINE + ACIDE CLAVULANIQUE | CLAMOXYPEN | Nomenclature | nom commercial CLAMOXYPEN | CLAMOXYPEN est un nom commercial de la DCI amoxicilline + acide clavulanique (dénomination commune internationale : amoxicilline + |
| 3 | 31.635 | AMOXICILLINE + ACIDE CLAVULANIQUE | BIOCLAV | Nomenclature | nom commercial BIOCLAV | BIOCLAV est un nom commercial de la DCI amoxicilline + acide clavulanique (dénomination commune internationale : amoxicilline + ac |
| 4 | 31.635 | AMOXICILLINE + ACIDE CLAVULANIQUE | CLAVODEX DUO | Nomenclature | nom commercial CLAVODEX DUO | CLAVODEX DUO est un nom commercial de la DCI amoxicilline + acide clavulanique (dénomination commune internationale : amoxicilline |
| 5 | 31.222 | AMOXICILLINE + ACIDE CLAVULANIQUE | AMOCLON ES | Nomenclature | nom commercial AMOCLON ES | AMOCLON ES est un nom commercial de la DCI amoxicilline + acide clavulanique (dénomination commune internationale : amoxicilline + |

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
| 1 | 63.872 | BISOPROLOL | CARDENSIEL | Nomenclature | nom commercial CARDENSIEL | CARDENSIEL est un nom commercial de la DCI bisoprolol (dénomination commune internationale : bisoprolol). Nomenclature pharmaceuti |
| 2 | 35.189 | BISOPROLOL | BISOPROLOL HUP | Nomenclature | nom commercial BISOPROLOL HUP | BISOPROLOL HUP est un nom commercial de la DCI bisoprolol (dénomination commune internationale : bisoprolol). Nomenclature pharmac |
| 3 | 34.616 | BISOPROLOL | BYZOLEX | Nomenclature | nom commercial BYZOLEX | BYZOLEX est un nom commercial de la DCI bisoprolol (dénomination commune internationale : bisoprolol). Nomenclature pharmaceutique |
| 4 | 34.616 | BISOPROLOL | DETENPRESS | Nomenclature | nom commercial DETENPRESS | DETENPRESS est un nom commercial de la DCI bisoprolol (dénomination commune internationale : bisoprolol). Nomenclature pharmaceuti |
| 5 | 34.616 | BISOPROLOL | DETENSIEL | Nomenclature | nom commercial DETENSIEL | DETENSIEL est un nom commercial de la DCI bisoprolol (dénomination commune internationale : bisoprolol). Nomenclature pharmaceutiq |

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
| 2 | 0.032 | BISOPROLOL | DETENSIEL | Nomenclature | nom commercial DETENSIEL | DETENSIEL est un nom commercial de la DCI bisoprolol (dénomination commune internationale : bisoprolol). Nomenclature pharmaceutiq |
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
| 1 | 42.048 | RAMIPRIL |  | Autre document PDF | 2 | DailyMed - RAMIPRIL capsule WARNING:FETALTOXICITY PRECAUTIONS (5.6)]. developing fetus [see WARNINGS AND PRECAUTIONS (5.6)]. CLOSE |
| 2 | 36.589 | NAPROXENE |  | Autre document PDF | 7 | beta-blockers, monitor blood pressure to ensure that the desired blood pressure is obtained. During concomitant use of naproxen so |
| 3 | 33.859 | DICLOFENAC | biofenac | RCP | 6 | risque d’ulcération ou d’hémorragie, comme les corticoïdes administrés par voie systémique, les anticoagulants oraux tels que la w |
| 4 | 33.602 | NIFEDIPINE |  | Autre document PDF | OCR — pagination non précisée | increase in exposure to nifedipine by cimetidine was accompanied by relevant changes in blood pressure or heart rate in normotensi |
| 5 | 32.570 | NAPROXENE |  | Autre document PDF | 7 | [see Warnings and Precautions (5.12)] . Naproxen sodium is not a substitute for low dose aspirin for cardiovascular protection. AC |

**Semantic** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.906 | DICLOFENAC |  | RCP | 8 | mis en œuvre les précautions recommandées. Pour connaître les risques et les niveaux de contraintes spécifiques aux médicaments hy |
| 2 | 0.902 | DICLOFENAC | biofenac | RCP | 10 | médicaments hyperkaliémiants, il convient de se reporter aux interactions propres à chaque substance. Toutefois certaines substanc |
| 3 | 0.900 | DICLOFENAC | biofenac | RCP | 10 | les inhibiteurs de l’enzyme de conversion, les antagonistes de l’angiotensine II, les anti-inflammatoires non stéroïdiens, les hép |
| 4 | 0.900 | DICLOFENAC |  | RCP | 8 | antihypertenseurs (par exemple, les bêta- bloquants, les inhibiteurs de l'enzyme de conversion de l'angiotensine (IEC) peut entraî |
| 5 | 0.897 | DICLOFENAC |  | RCP | 8 | thérapeutiques sont susceptibles de favoriser la survenue d'une hyperkaliémie : les sels de potassium, les diurétiques hyperkaliém |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.031 | DICLOFENAC | biofenac | RCP | 10 | médicaments hyperkaliémiants, il convient de se reporter aux interactions propres à chaque substance. Toutefois certaines substanc |
| 2 | 0.030 | DICLOFENAC |  | RCP | 8 | mis en œuvre les précautions recommandées. Pour connaître les risques et les niveaux de contraintes spécifiques aux médicaments hy |
| 3 | 0.030 | DICLOFENAC | biofenac | RCP | 12 | l’AINS. + Cobimétinib Augmentation du risque hémorragique. Surveillance clinique. + Diurétiques, inhibiteurs de l’enzyme de conver |
| 4 | 0.028 | DICLOFENAC | biofenac | RCP | 10 | les inhibiteurs de l’enzyme de conversion, les antagonistes de l’angiotensine II, les anti-inflammatoires non stéroïdiens, les hép |
| 5 | 0.027 | DICLOFENAC | biofenac | RCP | 13 | temps que des antidiabétiques oraux sans influencer leur effet clinique. Des cas isolés d'effets hypoglycémiques ou hyperglycémiqu |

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
| 1 | 48.656 | AMLODIPINE | AMLOR | Nomenclature | nom commercial AMLOR | AMLOR est un nom commercial de la DCI amlodipine (dénomination commune internationale : amlodipine). Nomenclature pharmaceutique a |
| 2 | 43.741 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | la nomenclature nationale des produits pharmaceutiques (MIPH). AMLODAL 10MG es t- il enregistré en Algerie? Oui, AMLODAL 10MG figu |
| 3 | 42.403 | AMLODIPINE |  | Nomenclature | DCI amlodipine | Nomenclature pharmaceutique algérienne — DCI amlodipine (code ATC C08CA01, classe Antihypertenseurs). Liste des formes pharmaceuti |
| 4 | 36.919 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | enregistre en Algerie enclature nationale des produits pharmaceutiques (date .d'enregistrement : 2007-12-31, échéance : 2023-07-23 |
| 5 | 35.215 | AMLODIPINE | mibral | Autre document PDF | OCR — pagination non précisée | (date .d'enregistrement : 201 5- 1 2- 13, échéance : 202 6- 0 1- 13) ?MIBRAL10MGest -i l ungenerique .MIBRAL 10MG est classé dans  |

**Semantic** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.904 | AMLODIPINE | AMLOR | Nomenclature | nom commercial AMLOR | AMLOR est un nom commercial de la DCI amlodipine (dénomination commune internationale : amlodipine). Nomenclature pharmaceutique a |
| 2 | 0.902 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | la nomenclature nationale des produits pharmaceutiques (MIPH). AMLODAL 10MG es t- il enregistré en Algerie? Oui, AMLODAL 10MG figu |
| 3 | 0.896 | AMLODIPINE | TENSODIPINE | Nomenclature | nom commercial TENSODIPINE | TENSODIPINE est un nom commercial de la DCI amlodipine (dénomination commune internationale : amlodipine). Nomenclature pharmaceut |
| 4 | 0.895 | AMLODIPINE | AMLOPINE | Nomenclature | nom commercial AMLOPINE | AMLOPINE est un nom commercial de la DCI amlodipine (dénomination commune internationale : amlodipine). Nomenclature pharmaceutiqu |
| 5 | 0.895 | AMLODIPINE |  | Nomenclature | DCI amlodipine | Nomenclature pharmaceutique algérienne — DCI amlodipine (code ATC C08CA01, classe Antihypertenseurs). Liste des formes pharmaceuti |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.033 | AMLODIPINE | AMLOR | Nomenclature | nom commercial AMLOR | AMLOR est un nom commercial de la DCI amlodipine (dénomination commune internationale : amlodipine). Nomenclature pharmaceutique a |
| 2 | 0.032 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | la nomenclature nationale des produits pharmaceutiques (MIPH). AMLODAL 10MG es t- il enregistré en Algerie? Oui, AMLODAL 10MG figu |
| 3 | 0.031 | AMLODIPINE |  | Nomenclature | DCI amlodipine | Nomenclature pharmaceutique algérienne — DCI amlodipine (code ATC C08CA01, classe Antihypertenseurs). Liste des formes pharmaceuti |
| 4 | 0.030 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | enregistre en Algerie enclature nationale des produits pharmaceutiques (date .d'enregistrement : 2007-12-31, échéance : 2023-07-23 |
| 5 | 0.029 | AMLODIPINE | AMLOPINE | Nomenclature | nom commercial AMLOPINE | AMLOPINE est un nom commercial de la DCI amlodipine (dénomination commune internationale : amlodipine). Nomenclature pharmaceutiqu |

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
| 1 | 51.611 | CIPROFLOXACINE |  | Notice | 1 | due to a bacterial infection. If you have a severe infection or one that is caused by more than one type of bacterium, you may be  |
| 2 | 49.761 | CIPROFLOXACINE |  | Notice | 1 | meals, do not eat or drink any dairy products (such as milk or yoghurt) or drinks with added calcium when you take the tablets, as |
| 3 | 42.961 | CIPROFLOXACINE |  | Notice | 1 | when your doctor considered this necessary. 2. What you need to know before you take Ciprofloxacin Do not take Ciprofloxacin: • if |
| 4 | 39.179 | CIPROFLOXACINE |  | Notice | 2 | are not sure how many tablets to take and how to take Ciprofloxacin. a. Swallow the tablets with plenty of fluid. Do not chew the  |
| 5 | 37.863 | CIPROFLOXACINE |  | Notice | 2 | while you are taking Ciprofloxacin. If you take more Ciprofloxacin than you should If you take more than the prescribed dose, get  |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.893 | GENTAMICINE | genta_80 | RCP | 10 | BasedeDonnéesPubliquedesMedicaments +AmphotericineB administréeparvoie Iv Risque accru de nephrotoxicité. + Ciclosporine risque ne |
| 2 | 0.892 | AMOXICILLINE | AMOXICILLINE EG | RCP | 6 | n’est pas adaptée au traitement de certains types d’infections sauf si le pathogène est déjà documenté et connu comme étant sensib |
| 3 | 0.890 | CÉFIXIME |  | Autre document PDF | 79 | acute uncomplicated pyelonephritis in women. A randomised controlled trial. Emerg Med J 2002; 19:19–22. 31 Product Information: VA |
| 4 | 0.889 | CÉFIXIME |  | Notice | 9 | 2- Respectez strictement votre ordonnance. 3- Ne réutilisez pas un antibiotique sans prescription médicale même si vous pensez com |
| 5 | 0.889 | CÉFIXIME |  | Autre document PDF | 85 | pyelonephritis. PLoS One 2022; 17:e0274194. 75 Saad S, Mina N, Lee C, Afra K. Oral beta-lactam step down in bacteremic E. coli uri |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.016 | CIPROFLOXACINE |  | Notice | 1 | due to a bacterial infection. If you have a severe infection or one that is caused by more than one type of bacterium, you may be  |
| 2 | 0.016 | GENTAMICINE | genta_80 | RCP | 10 | BasedeDonnéesPubliquedesMedicaments +AmphotericineB administréeparvoie Iv Risque accru de nephrotoxicité. + Ciclosporine risque ne |
| 3 | 0.016 | AMOXICILLINE | AMOXICILLINE EG | RCP | 6 | n’est pas adaptée au traitement de certains types d’infections sauf si le pathogène est déjà documenté et connu comme étant sensib |
| 4 | 0.016 | CIPROFLOXACINE |  | Notice | 1 | meals, do not eat or drink any dairy products (such as milk or yoghurt) or drinks with added calcium when you take the tablets, as |
| 5 | 0.016 | CIPROFLOXACINE |  | Notice | 1 | when your doctor considered this necessary. 2. What you need to know before you take Ciprofloxacin Do not take Ciprofloxacin: • if |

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
| 1 | 52.254 | NAPROXENE |  | Autre document PDF | 1 | total daily dose of naproxen is approximately 10 mg/kg given in 2 divided doses. Dosing with NAPROSYN tablets is not appropriate f |
| 2 | 47.633 | NAPROXENE |  | Autre document PDF | 3 | for children weighing less than 50 kilograms. 2.4 Management of Pain, Primary Dysmenorrhea, and Acute Tendonitis and Bursitis The  |
| 3 | 42.767 | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | 3 | · d'environ 60 mg/kg/jour de paracétamol à répartir en 4 prises, soit environ 15 mg/kg toutes les 6 heures, · d’environ 3 mg/kg/jo |
| 4 | 36.377 | PARACETAMOL | panadol | Notice | 1 | hépatique n'intervient que 3 jours après le surdosage. t:hospitalisation est obligatoire. même en cas d'Intoxication présumée. T@i |
| 5 | 36.157 | CIPROFLOXACINE |  | Notice | 2 | while you are taking Ciprofloxacin. If you take more Ciprofloxacin than you should If you take more than the prescribed dose, get  |

**Semantic** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.911 | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | 3 | · d'environ 60 mg/kg/jour de paracétamol à répartir en 4 prises, soit environ 15 mg/kg toutes les 6 heures, · d’environ 3 mg/kg/jo |
| 2 | 0.910 | PARACETAMOL | panadol | RCP | 1 | aux enfants de moins de 16 ans.  L'intervalle minimum entre les prises est de 4 heures et la dose quotidienne maximale est de 4 0 |
| 3 | 0.908 | PARACÉTAMOL + CODÉINE | PARACETAMOL CODEINE ARROW | RCP | 2 | si nécessaire au bout de 6 heures, ou éventuellement 2 comprimés effervescents en cas de douleur intense sans dépasser 6 comprimés |
| 4 | 0.908 | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | 3 | codéine ne doit pas excéder 240 mg. Clairance de la créatinine Intervalle d’administration Dose journalière maximale de paracétamo |
| 5 | 0.905 | PARACETAMOL |  | RCP | 2 | La dose quotidienne totale ne doit pas dépasser 60 mg / kg de masse corporelle chez les enfants de moins de 6 ans, 1 500 mg chez l |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.032 | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | 3 | · d'environ 60 mg/kg/jour de paracétamol à répartir en 4 prises, soit environ 15 mg/kg toutes les 6 heures, · d’environ 3 mg/kg/jo |
| 2 | 0.031 | PARACÉTAMOL + CODÉINE | PARACETAMOL CODEINE ARROW | RCP | 2 | si nécessaire au bout de 6 heures, ou éventuellement 2 comprimés effervescents en cas de douleur intense sans dépasser 6 comprimés |
| 3 | 0.028 | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | 3 | l’intervalle minimum entre 2 prises selon le tableau ci-dessous. Adultes : Chez l’enfant, une surveillance rapprochée doit être mi |
| 4 | 0.027 | PARACETAMOL | panadol | RCP | 1 | aux enfants de moins de 16 ans.  L'intervalle minimum entre les prises est de 4 heures et la dose quotidienne maximale est de 4 0 |
| 5 | 0.027 | PARACÉTAMOL + CODÉINE | PARACETAMOL CODEINE ARROW | RCP | 3 | g/j) dans les situations suivantes : · adultes de moins de 50 kg, · insuffisance hépatocellulaire légère à modérée, · alcoolisme c |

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
| 1 | 18.025 | BISOPROLOL |  | Notice | 5 | d’être particulièrement attentif en début de traitement, en cas de modification de posologie ainsi qu’en cas de consommation d’alc |
| 2 | 17.436 | AMLODIPINE |  | Notice | OCR — pagination non précisée | geélule contient Sans objet. ## 3. COMMENT PRENDRE AMLODIPINE ALMUS 1O mg, gelule ? + Veillez a toujours prendre ce medicament en  |
| 3 | 17.011 | SPIRONOLACTONE |  | Notice | 5 | ALDACTONE 75 mg, comprimé sécable contient du lactose et du sodium. Si votre médecin vous a informé(e) d'une intolérance à certain |
| 4 | 16.835 | NÉBIVOLOL |  | Notice | 7 | cardiaque aiguë. Vous pouvez prendre du charbon activé (disponible en pharmacie) en attendant l'arrivée du médecin. Si vous oublie |
| 5 | 16.804 | CÉFUROXIME | ZINNAT | Notice | 4 | COMMENT PRENDRE ZINNAT 250 mg, comprimé pelliculé ? Veillez à toujours prendre ce médicament en suivant exactement les indications |

**Semantic** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.897 | VALSARTAN |  | Notice | 5 | dose recommandée est de 80 mg par jour. Dans certains cas, votre médecin peut prescrire des doses plus fortes (ex. 160 mg ou 320 m |
| 2 | 0.896 | SPIRONOLACTONE |  | Notice | 5 | fonction du poids de l’enfant. Le comprimé peut être divisé en doses égales. Utilisation chez les adultes La dose recommandée vari |
| 3 | 0.894 | VALSARTAN |  | RCP | 3 | de moins de 35 kg et de 80 mg une fois par jour chez ceux de 35 kg et plus. La dose devra être adaptée en fonction de la réponse t |
| 4 | 0.894 | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | 3 | · d'environ 60 mg/kg/jour de paracétamol à répartir en 4 prises, soit environ 15 mg/kg toutes les 6 heures, · d’environ 3 mg/kg/jo |
| 5 | 0.893 | MELOXICAM |  | RCP | 4 | gastro‑intestinale augmente avec la dose utilisée chez les patients présentant des antécédents d'ulcère, en particulier en cas de  |

**Hybrid** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.031 | SPIRONOLACTONE |  | Notice | 5 | fonction du poids de l’enfant. Le comprimé peut être divisé en doses égales. Utilisation chez les adultes La dose recommandée vari |
| 2 | 0.027 | VALSARTAN |  | Notice | 6 | donné avec un autre traitement de la crise cardiaque et votre médecin décidera quel traitement est approprié dans votre cas. Insuf |
| 3 | 0.027 | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | Notice | 8 | combien de temps vous devez le prendre, quand contacter votre médecin, et quand vous devez arrêter de le prendre (voir également,  |
| 4 | 0.025 | ENALAPRIL |  | Notice | 6 | a toujours prendre ce medicament en suivant exactement les indications de votre médecin ou votrepharmacien.Verifiezaupresdevotreme |
| 5 | 0.023 | RAMIPRIL |  | Notice | 7 | maximale est de 10 mg/jour. Il est preférable de la prendre en deux prises par jour. Traitement apres avoir subi une crise cardiaq |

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
| 1 | 29.462 | KETOPROFENE |  | Notice | 1 | type 1%, c'est-à-dire Inhibiteurs Sélectifs de la Recapture de la Sérotonine), des médicaments prévenant la formation de caillots  |
| 2 | 27.981 | MELOXICAM |  | Notice | 4 | généralement au(x) même(s) endroit(s)) après avoir pris du méloxicam ou d’autres oxicams (par exemple piroxicam). Si vous développ |
| 3 | 26.990 | COTRIMOXAZOLE |  | Notice | 2 | diagnostiquées et traitées rapidement. Si vous éprouvez des symptômes multiples tels que de la fièvre, un gonflement des glandes,  |
| 4 | 26.002 | AMOXICILLINE | CLAMOXYL_250 _mg5__ml | Notice | 6 | type grippal accompagnés d’une éruption cutanée, de fièvre, de ganglions enflés, et de résultats anormaux des tests sanguins (dont |
| 5 | 25.574 | COTRIMOXAZOLE |  | Notice | 3 | voie d'administration Voie orale. Le comprimé peut être divisé en doses égales. Fréquence d'administration L'administration se fer |

**Semantic** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.887 | DOXYCYCLINE |  | Notice | 2 | traiter la diarrhée. Les antibiotiques peuvent entraîner une croissance excessive de certaines bactéries dans votre intestin, qui  |
| 2 | 0.882 | ENALAPRIL |  | Notice | 3 | du potassium; ·si vous avez plus de 70 ans ; ·sivoussouffrezd'undiabete.VousdevezsurveillerI'apparitiond'unehypoglycemie,surtoutle |
| 3 | 0.876 | CÉFIXIME |  | Notice | 8 | infections dues aux virus. Aussi, votre médecin a choisi de vous prescrire cet antibiotique parce qu’il convient précisément à vot |
| 4 | 0.876 | INDAPAMIDE |  | Notice | 4 | · halofantrine (antiparasitaire utilisé pour traiter certains types de paludisme), · pentamidine (utilisé pour traiter certains ty |
| 5 | 0.875 | CÉFUROXIME | ZINNAT | Notice | 13 | suspension ou les granulés à des liquides chauds. CONSEILS / EDUCATION SANITAIRE QUE SAVOIR SUR LES ANTIBIOTIQUES ? Les antibiotiq |

**Hybrid** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.029 | COTRIMOXAZOLE |  | Notice | 2 | diagnostiquées et traitées rapidement. Si vous éprouvez des symptômes multiples tels que de la fièvre, un gonflement des glandes,  |
| 2 | 0.028 | VALSARTAN |  | Notice | 3 | si vous avez déjà présenté un gonflement de la langue et du visage causé par une réaction allergique appelée angiœdème en prenant  |
| 3 | 0.027 | VALSARTAN |  | Notice | 8 | · Angiœdème intestinal : gonflement de l’intestin se manifestant par des symptômes tels que des douleurs abdominales, des nausées, |
| 4 | 0.016 | DOXYCYCLINE |  | Notice | 2 | traiter la diarrhée. Les antibiotiques peuvent entraîner une croissance excessive de certaines bactéries dans votre intestin, qui  |
| 5 | 0.016 | KETOPROFENE |  | Notice | 1 | type 1%, c'est-à-dire Inhibiteurs Sélectifs de la Recapture de la Sérotonine), des médicaments prévenant la formation de caillots  |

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
| 1 | 61.856 | TRAMADOL | TRAMEX | Nomenclature | nom commercial TRAMEX | TRAMEX est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature pharmaceutique algé |
| 2 | 32.434 | TRAMADOL | TRAMADOL BEKER | Nomenclature | nom commercial TRAMADOL BEKER | TRAMADOL BEKER est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature pharmaceuti |
| 3 | 32.434 | TRAMADOL | TRAMADOL NOVAGENERICS | Nomenclature | nom commercial TRAMADOL NOVAGENERICS | TRAMADOL NOVAGENERICS est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature phar |
| 4 | 32.337 | TRAMADOL | DOLEX | Nomenclature | nom commercial DOLEX | DOLEX est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature pharmaceutique algér |
| 5 | 32.337 | TRAMADOL | DOLTRAM | Nomenclature | nom commercial DOLTRAM | DOLTRAM est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature pharmaceutique alg |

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
| 5 | 0.030 | TRAMADOL | TRAMADINE | Nomenclature | nom commercial TRAMADINE | TRAMADINE est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature pharmaceutique a |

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
| 1 | 48.051 | NAPROXENE |  | Autre document PDF | 1 | total daily dose of naproxen is approximately 10 mg/kg given in 2 divided doses. Dosing with NAPROSYN tablets is not appropriate f |
| 2 | 43.768 | NAPROXENE |  | Autre document PDF | 3 | for children weighing less than 50 kilograms. 2.4 Management of Pain, Primary Dysmenorrhea, and Acute Tendonitis and Bursitis The  |
| 3 | 39.504 | CEFTRIAXONE |  | Notice | 3 | par jour, selon la sévérité et le type d’infection. Si vous avez une infection sévère, votre médecin vous donnera une dose plus él |
| 4 | 33.216 | CIPROFLOXACINE |  | Notice | 2 | while you are taking Ciprofloxacin. If you take more Ciprofloxacin than you should If you take more than the prescribed dose, get  |
| 5 | 31.188 | TRAMADOL | TRAMADOL ARROW | RCP | 15 | essais comprenaient le traitement des douleurs post- chirurgicales (principalement abdominales), des douleurs d’extractions dentai |

**Semantic** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.907 | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | 3 | · d'environ 60 mg/kg/jour de paracétamol à répartir en 4 prises, soit environ 15 mg/kg toutes les 6 heures, · d’environ 3 mg/kg/jo |
| 2 | 0.905 | TRAMADOL | TRAMADOL ARROW | RCP | 2 | d’attaque). Ultérieurement, administrer 50 ou 100 mg toutes les 4-6 heures sans dépasser une dose totale quotidienne de 400 mg, sa |
| 3 | 0.904 | VALSARTAN |  | RCP | 3 | de moins de 35 kg et de 80 mg une fois par jour chez ceux de 35 kg et plus. La dose devra être adaptée en fonction de la réponse t |
| 4 | 0.902 | TRAMADOL | TRAMADOL ARROW | RCP | 2 | Posologie La dose devra être adaptée à l’intensité de la douleur et à la sensibilité individuelle de chaque patient. La posologie  |
| 5 | 0.902 | TRAMADOL | TRAMADOL ALMUS | RCP | 2 | Les doses journalières ne doivent pas dépasser 8 mg de chlorhydrate de tramadol par kg de poids corporel ou 400 mg de chlorhydrate |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.029 | TRAMADOL | TRAMADOL ARROW | RCP | 15 | essais comprenaient le traitement des douleurs post- chirurgicales (principalement abdominales), des douleurs d’extractions dentai |
| 2 | 0.027 | TRAMADOL | TRAMADOL ALMUS | RCP | 2 | La dose devra être adaptée à l’intensité de la douleur et à la sensibilité individuelle de chaque patient. La posologie minimale e |
| 3 | 0.027 | TRAMADOL | TRAMADOL ALMUS | RCP | 4 | tout signe ou symptôme de dépression respiratoire et de sédation. À cet égard, il est fortement recommandé d’informer les patients |
| 4 | 0.027 | TRAMADOL | TRAMADOL ARROW | RCP | 2 | Posologie La dose devra être adaptée à l’intensité de la douleur et à la sensibilité individuelle de chaque patient. La posologie  |
| 5 | 0.026 | TRAMADOL | TRAMADOL ARROW | RCP | 4 | dose d’opioïdes utilisée. Chez les patients présentant une ACS, une diminution de la dose totale d’opioïdes doit être envisagée. L |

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
| 1 | 60.028 | AMLODIPINE |  | RCP | OCR — pagination non précisée | variable de la concentration minimale de la ciclosporine (de O % a 4o % en moyenne). Le taux de ciclosporine doit etre surveillé c |
| 2 | 57.390 | AMLODIPINE | mibral | RCP | 4 | et l’amlodipine chez des volontaires sains ou d’autres populations, à l’exception des patients ayant bénéficié d’une transplantati |
| 3 | 49.247 | AMLODIPINE | mibral | RCP | 4 | rapport à la simvastatine seule. La dose quotidienne de simvastatine doit être limitée à 20 mg chez les patients traités par amlod |
| 4 | 38.710 | AMLODIPINE | mibral | Autre document PDF | OCR — pagination non précisée | < Medicaments contenant cette substance SUBSTANCE SIMVASTATINE CONDUITE A TENIR RISQUES Ne pas dépasser la posologie de 20 mg/j de |
| 5 | 36.918 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | la rifampicine et apres son arret. via la classeAN/TAGONISTES DES CANAUX CALCIQUESSource : ANSM/ https :/ /www . /med i cament/enr |

**Semantic** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.906 | AMLODIPINE | mibral | RCP | 4 | rapport à la simvastatine seule. La dose quotidienne de simvastatine doit être limitée à 20 mg chez les patients traités par amlod |
| 2 | 0.903 | AMLODIPINE |  | RCP | OCR — pagination non précisée | variable de la concentration minimale de la ciclosporine (de O % a 4o % en moyenne). Le taux de ciclosporine doit etre surveillé c |
| 3 | 0.901 | AMLODIPINE | mibral | RCP | 4 | et l’amlodipine chez des volontaires sains ou d’autres populations, à l’exception des patients ayant bénéficié d’une transplantati |
| 4 | 0.895 | AMLODIPINE | mibral | RCP | 8 | ou des changements des lipides plasmatiques, et convient aux patients atteints d’asthme, de diabète et de goutte. Utilisation chez |
| 5 | 0.893 | AMLODIPINE | mibral | RCP | 3 | utilisée chez ces patients à des doses normales. Les changements des concentrations plasmatiques d’amlodipine ne sont pas corrélés |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.033 | AMLODIPINE |  | RCP | OCR — pagination non précisée | variable de la concentration minimale de la ciclosporine (de O % a 4o % en moyenne). Le taux de ciclosporine doit etre surveillé c |
| 2 | 0.032 | AMLODIPINE | mibral | RCP | 4 | rapport à la simvastatine seule. La dose quotidienne de simvastatine doit être limitée à 20 mg chez les patients traités par amlod |
| 3 | 0.032 | AMLODIPINE | mibral | RCP | 4 | et l’amlodipine chez des volontaires sains ou d’autres populations, à l’exception des patients ayant bénéficié d’une transplantati |
| 4 | 0.030 | AMLODIPINE | mibral | Autre document PDF | OCR — pagination non précisée | < Medicaments contenant cette substance SUBSTANCE SIMVASTATINE CONDUITE A TENIR RISQUES Ne pas dépasser la posologie de 20 mg/j de |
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
| 1 | 24.888 | NAPROXENE |  | Autre document PDF | 9 | when inhibitors of prostaglandin synthesis are used to delay preterm labor, there is an increased risk of neonatal complications s |
| 2 | 23.897 | LOSARTAN |  | Autre document PDF | 8 | contient des composants qui inhibent les enzymes CYP450 et peuvent diminuer la concentration du métabolite actif du losartan, ce q |
| 3 | 22.621 | NAPROXENE |  | Autre document PDF | 8 | about 20 weeks gestation or later in pregnancy has been associated with cases of fetal renal dysfunction leading to oligohydramnio |
| 4 | 21.403 | LOSARTAN |  | RCP | 8 | BasedeDonneesPubliquedesMedicaments la concentration du metabolite actif du losartan, ce qui peut réduire I'effet therapeutique. L |
| 5 | 21.358 | NAPROXENE |  | Autre document PDF | 13 | Advise females of reproductive potential who desire pregnancy that NSAIDs, including naproxen sodium, may be associated with a rev |

**Semantic** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.917 | LOSARTAN |  | Autre document PDF | 9 | L'exposition à un traitement par antagoniste de l'angiotensine II pendant les 2ème et 3ème trimestres de la grossesse est connue p |
| 2 | 0.911 | LOSARTAN |  | Autre document PDF | 8 | contient des composants qui inhibent les enzymes CYP450 et peuvent diminuer la concentration du métabolite actif du losartan, ce q |
| 3 | 0.910 | LOSARTAN |  | Autre document PDF | 6 | soit considéré comme essentiel, il est recommandé de modifier le traitement antihypertenseur pour un médicament ayant un profil de |
| 4 | 0.909 | LOSARTAN |  | Autre document PDF | 8 | conclure. Cependant une petite augmentation du risque de malformation congénitale ne peut être exclue. Il n'existe pas d'études ép |
| 5 | 0.909 | LOSARTAN |  | Autre document PDF | 9 | d'information disponible sur l'utilisation de losartan au cours de l'allaitement, le losartan est déconseillé. Il est préférable d |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.032 | LOSARTAN |  | Autre document PDF | 8 | contient des composants qui inhibent les enzymes CYP450 et peuvent diminuer la concentration du métabolite actif du losartan, ce q |
| 2 | 0.031 | LOSARTAN |  | Autre document PDF | 9 | L'exposition à un traitement par antagoniste de l'angiotensine II pendant les 2ème et 3ème trimestres de la grossesse est connue p |
| 3 | 0.030 | LOSARTAN |  | RCP | 8 | BasedeDonneesPubliquedesMedicaments la concentration du metabolite actif du losartan, ce qui peut réduire I'effet therapeutique. L |
| 4 | 0.030 | LOSARTAN |  | Autre document PDF | 6 | aussi chez les patients présentant une insuffisance cardiaque et une arythmie cardiaque symptomatique menaçant le pronostic vital  |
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
| 1 | 79.904 | NAPROXENE |  | Autre document PDF | 2 | of Fertility 14 CLINICAL STUDIES 16 HOW SUPPLIED/STORAGE AND HANDLING 17 PATIENT COUNSELING INFORMATION * FULL PRESCRIBING INFORMA |
| 2 | 75.506 | NAPROXENE |  | Autre document PDF | 4 | of follow-up. Avoid the use of naproxen sodium in patients with a recent MI unless the benefits are expected to outweigh the risk  |
| 3 | 59.837 | NAPROXENE |  | Autre document PDF | 1 | HIGHLIGHTS OF PRESCRIBING INFORMATION These highlights do not include all the information needed to use NAPROXEN SODIUM TABLETS sa |
| 4 | 53.855 | NAPROXENE |  | Autre document PDF | 2 | an increased risk of serious gastrointestinal (GI) adverse events including bleeding, ulceration, and perforation of the stomach o |
| 5 | 53.769 | NAPROXENE |  | Autre document PDF | 12 | that accompanies each prescription dispensed. Inform patients, families, or their caregivers of the following information before i |

**Semantic** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.906 | NAPROXENE |  | Autre document PDF | 4 | of follow-up. Avoid the use of naproxen sodium in patients with a recent MI unless the benefits are expected to outweigh the risk  |
| 2 | 0.904 | NAPROXENE |  | Autre document PDF | 2 | of Fertility 14 CLINICAL STUDIES 16 HOW SUPPLIED/STORAGE AND HANDLING 17 PATIENT COUNSELING INFORMATION * FULL PRESCRIBING INFORMA |
| 3 | 0.901 | DICLOFENAC |  | RCP | 14 | et accident vasculaire cérébral) associé à un traitement par le diclofénac, particulièrement à forte dose (150mg/jour) et lors d’a |
| 4 | 0.899 | CÉLÉCOXIB | CELEBREX | Notice | 8 | Fréquents : pouvant affecter jusqu’à 1 personne sur 10 · Crise cardiaque*. · Rétention hydrique avec gonflement des chevilles, jam |
| 5 | 0.899 | NAPROXENE |  | Autre document PDF | 3 | of previous CV symptoms. Patients should be informed about the symptoms of serious CV events and the steps to take if they occur.  |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.033 | NAPROXENE |  | Autre document PDF | 2 | of Fertility 14 CLINICAL STUDIES 16 HOW SUPPLIED/STORAGE AND HANDLING 17 PATIENT COUNSELING INFORMATION * FULL PRESCRIBING INFORMA |
| 2 | 0.033 | NAPROXENE |  | Autre document PDF | 4 | of follow-up. Avoid the use of naproxen sodium in patients with a recent MI unless the benefits are expected to outweigh the risk  |
| 3 | 0.030 | NAPROXENE |  | Autre document PDF | 12 | that accompanies each prescription dispensed. Inform patients, families, or their caregivers of the following information before i |
| 4 | 0.030 | NAPROXENE |  | Autre document PDF | 3 | of previous CV symptoms. Patients should be informed about the symptoms of serious CV events and the steps to take if they occur.  |
| 5 | 0.030 | NAPROXENE |  | Autre document PDF | 1 | graft (CABG) surgery. (4, 5.1) NSAIDs cause an increased risk of serious gastrointestinal (GI) adverse events including bleeding,  |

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
| 1 | 63.665 | AZITHROMYCINE |  | Notice | 1 | Pregnancy Your doctor will decide if you should take this medicine during pregnancy, only after making sure that the benefits outw |
| 2 | 55.579 | CIPROFLOXACINE |  | Notice | 1 | meals, do not eat or drink any dairy products (such as milk or yoghurt) or drinks with added calcium when you take the tablets, as |
| 3 | 52.706 | AZITHROMYCINE |  | Notice | 1 | (QT prolongation), such as the following: − Quinidine, procainamide, dofetilide, amiodarone and sotalol(to treat an irregular hear |
| 4 | 46.245 | CLARITHROMYCINE |  | Notice | 1 | Please tell your doctor if you are taking oral contraceptive pills and diarrhoea or vomiting occurs, as you may need to take extra |
| 5 | 34.005 | NAPROXENE |  | Autre document PDF | 13 | or any other NSAIDs. right before or after heart bypass surgery. Before taking NSAIDs, tell your healthcare provider about all of  |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.892 | TRAMADOL | TRAMADOL ALMUS | RCP | 8 | enceintes. Administré avant ou pendant l’accouchement, le tramadol ne modifie pas la contractilité utérine. Le tramadol peut provo |
| 2 | 0.890 | TRAMADOL | TRAMADOL ALMUS | RCP | 8 | Dans un nombre limité d'études, l'application pré- ou post-opératoire de l'antagoniste antiémétique 5- HT3 ondansétron a augmenté  |
| 3 | 0.888 | TRAMADOL | TRAMADOL ARROW | RCP | 10 | la sécurité d’emploi du tramadol pendant la grossesse dans l’espèce humaine. TRAMADOL ARROW ne doit donc pas être utilisé chez les |
| 4 | 0.888 | DICLOFENAC | biofenac | Notice | 3 | : · si vous êtes allergique au diclofénac ou à l’un des autres composants contenus dans ce médicament, mentionnés dans la rubrique |
| 5 | 0.887 | DICLOFENAC | biofenac | RCP | 4 | la prise de diclofénac ou de substances d’activité proche telles que d’autres AINS ou l’acide acétylsalicylique (réactions croisée |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.028 | TRAMADOL | TRAMADOL ARROW | RCP | 11 | Environ 0,1 % de la dose de tramadol administrée à la mère est excrété dans le lait maternel. Durant la période du post-partum imm |
| 2 | 0.028 | AZITHROMYCINE |  | Notice | 1 | Pregnancy Your doctor will decide if you should take this medicine during pregnancy, only after making sure that the benefits outw |
| 3 | 0.016 | TRAMADOL | TRAMADOL ALMUS | RCP | 8 | enceintes. Administré avant ou pendant l’accouchement, le tramadol ne modifie pas la contractilité utérine. Le tramadol peut provo |
| 4 | 0.016 | CIPROFLOXACINE |  | Notice | 1 | meals, do not eat or drink any dairy products (such as milk or yoghurt) or drinks with added calcium when you take the tablets, as |
| 5 | 0.016 | TRAMADOL | TRAMADOL ALMUS | RCP | 8 | Dans un nombre limité d'études, l'application pré- ou post-opératoire de l'antagoniste antiémétique 5- HT3 ondansétron a augmenté  |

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
| 1 | 22.258 | CIPROFLOXACINE |  | Notice | 2 | are not sure how many tablets to take and how to take Ciprofloxacin. a. Swallow the tablets with plenty of fluid. Do not chew the  |
| 2 | 21.155 | CLARITHROMYCINE |  | Notice | 2 | than your doctor has told you to, or if a child accidentally swallows some tablets, contact your doctor or nearest hospital emerge |
| 3 | 20.223 | NAPROXENE |  | Autre document PDF | 3 | days following CABG surgery found an increased incidence of myocardial infarction and stroke. NSAIDs are contraindicated in the se |
| 4 | 19.913 | CIPROFLOXACINE |  | Notice | 2 | while you are taking Ciprofloxacin. If you take more Ciprofloxacin than you should If you take more than the prescribed dose, get  |
| 5 | 17.049 | CIPROFLOXACINE |  | Notice | 1 | throat/ pharynx/mouth or urinary problems you should see your doctor immediately. A blood test will be taken to check possible red |

**Semantic** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.877 | LOSARTAN |  | Autre document PDF | 3 | dose d'hydrochlorothiazide sera ajoutée et/ou la dose de LAZARTAN® sera augmentée à 100 mg une fois par jour en fonction de la rép |
| 2 | 0.875 | BISOPROLOL |  | Notice | 4 | Ne prenez pas les médicaments suivants en même temps que DETENSIEL sans avoir consulté spécifiquement votre médecin à ce sujet : · |
| 3 | 0.873 | INDAPAMIDE |  | RCP | 7 | chez la femme. · Produits de contraste iodés En cas de déshydratation provoquée par les diurétiques, risque majoré d'insuffisance  |
| 4 | 0.872 | SPIRONOLACTONE |  | RCP | 4 | Ce médicament ne doit jamais être utilisé en cas de : · insuffisance rénale sévère ou aiguë notamment : anurie, dysfonctionnement  |
| 5 | 0.872 | CÉLÉCOXIB | CELEBREX | RCP | 5 | La nécessité du traitement symptomatique et son efficacité thérapeutique pour le patient devront être réévaluées périodiquement, e |

**Hybrid** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.027 | VALSARTAN |  | RCP | 17 | artérielle sans toutefois influencer la fréquence cardiaque. Chez la plupart des patients, l’effet antihypertenseur se manifeste d |
| 2 | 0.023 | LOSARTAN |  | Autre document PDF | 14 | atteint, l'hydrochlorothiazide (12,5 mg) était ajouté en premier lieu puis, si besoin, la dose de losartan ou d'aténolol était ens |
| 3 | 0.016 | CIPROFLOXACINE |  | Notice | 2 | are not sure how many tablets to take and how to take Ciprofloxacin. a. Swallow the tablets with plenty of fluid. Do not chew the  |
| 4 | 0.016 | LOSARTAN |  | Autre document PDF | 3 | dose d'hydrochlorothiazide sera ajoutée et/ou la dose de LAZARTAN® sera augmentée à 100 mg une fois par jour en fonction de la rép |
| 5 | 0.016 | BISOPROLOL |  | Notice | 4 | Ne prenez pas les médicaments suivants en même temps que DETENSIEL sans avoir consulté spécifiquement votre médecin à ce sujet : · |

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
| 1 | 28.732 | INDAPAMIDE |  | RCP | 7 | Dans le cas d’une association rationnelle, utile pour certains patients, la survenue d’une hypokaliémie ou d’une hyperkaliémie (en |
| 2 | 24.986 | COTRIMOXAZOLE |  | RCP | 3 | déconseillée (voir rubrique 4.4) + Répaglinide Risque d’augmentation des concentrations plasmatiques du répaglinide par inhibition |
| 3 | 20.116 | INDAPAMIDE |  | Notice | 4 | la raideur musculaire survenant lors de maladie comme la sclérose en plaque), · allopurinol (pour le traitement de la goutte), · d |
| 4 | 18.842 | RAMIPRIL |  | RCP | 21 | de néphropathie diabetique. L'étude ALTITUDE (Aliskiren Trial in Type 2 Diabetes Using Cardiovascular and Renal Disease Endpoints) |
| 5 | 18.774 | RAMIPRIL |  | RCP | 21 | essais randomisés et controlés (ONTARGET (ONgoing Telmisartan Alone and in combination with Ramipril Global Endpoint Trial) etVA N |

**Semantic** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.879 | RAMIPRIL |  | Notice | 5 | I'ibuprofene ou I'indometacine et I'aspirine) ; · les médicaments contre le cancer (chimiotheérapie) ; ·les diuretiques tels que l |
| 2 | 0.878 | DOXYCYCLINE |  | Notice | 2 | le traitement des infections aiguës chez les enfants âgés de 8 ans à moins de 12 ans doit être utilisée dans les cas où les autres |
| 3 | 0.877 | MÉTHYLDOPA |  | RCP | 2 | être limitée au début à 500 mg au plus par jour, puis augmentée en fonction des besoins, chaque augmentation des doses devant être |
| 4 | 0.877 | INDAPAMIDE |  | RCP | 7 | Dans le cas d’une association rationnelle, utile pour certains patients, la survenue d’une hypokaliémie ou d’une hyperkaliémie (en |
| 5 | 0.877 | METRONIDAZOLE |  | Notice | 5 | pour préserver l’efficacité de ce médicament : 1- N’utilisez un antibiotique que lorsque votre médecin vous l’a prescrit. 2- Respe |

**Hybrid** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.032 | INDAPAMIDE |  | RCP | 7 | Dans le cas d’une association rationnelle, utile pour certains patients, la survenue d’une hypokaliémie ou d’une hyperkaliémie (en |
| 2 | 0.029 | LOSARTAN |  | Autre document PDF | 17 | dans l'étude ELITE II dans le petit sous-groupe des patients prenant des bêtabloquants (22 % de tous les patients atteints d'insuf |
| 3 | 0.016 | RAMIPRIL |  | Notice | 5 | I'ibuprofene ou I'indometacine et I'aspirine) ; · les médicaments contre le cancer (chimiotheérapie) ; ·les diuretiques tels que l |
| 4 | 0.016 | COTRIMOXAZOLE |  | RCP | 3 | déconseillée (voir rubrique 4.4) + Répaglinide Risque d’augmentation des concentrations plasmatiques du répaglinide par inhibition |
| 5 | 0.016 | DOXYCYCLINE |  | Notice | 2 | le traitement des infections aiguës chez les enfants âgés de 8 ans à moins de 12 ans doit être utilisée dans les cas où les autres |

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
| 1 | 31.326 | AMLODIPINE | mibral | RCP | 4 | 4 Chez l’animal, une fibrillation ventriculaire et un collapsus cardiovasculaire létaux ont été observés en association avec une h |
| 2 | 29.771 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | alC lassificationOMS C08C C08CA01 C08CA c08 amlodipine derives de la dihydropyridine inhibiteurs calciques sélectifs a<effets vasc |
| 3 | 29.025 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | C08CA c08 amlodipine derives de la dihydropyridine inhibiteurs calciques sélectifs a<effets vasculaires inhibiteurs calciques syst |
| 4 | 28.998 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | DCI 9 medicament(s) enregistre(s) contenant AMLODIPINE SOUS FORME BESYLATE ## * Interactions médicamenteuses Interactions de la su |
| 5 | 28.867 | AMLODIPINE | mibral | RCP | 4 | mécanisme pharmacocinétique de cette interaction n’est pas entièrement compris. Afin d’éviter une toxicité du tacrolimus, l’admini |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.881 | AMLODIPINE |  | RCP | OCR — pagination non précisée | recommandé d'éviter I'administration concomitante d'inhibiteurs calciques comme I'amlodipine chez les patients susceptibles de pré |
| 2 | 0.879 | AMLODIPINE | mibral | RCP | 4 | mécanisme pharmacocinétique de cette interaction n’est pas entièrement compris. Afin d’éviter une toxicité du tacrolimus, l’admini |
| 3 | 0.876 | AMLODIPINE | mibral | RCP | 3 | utilisée chez ces patients à des doses normales. Les changements des concentrations plasmatiques d’amlodipine ne sont pas corrélés |
| 4 | 0.875 | LÉVOFLOXACINE |  | RCP | OCR — pagination non précisée | chez les patients traités par lévofloxacine en association avec un antivitamine K (par exemple, la warfarine). En conséquence, les |
| 5 | 0.873 | AMLODIPINE | mibral | RCP | 4 | 4 Chez l’animal, une fibrillation ventriculaire et un collapsus cardiovasculaire létaux ont été observés en association avec une h |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.032 | AMLODIPINE | mibral | RCP | 4 | 4 Chez l’animal, une fibrillation ventriculaire et un collapsus cardiovasculaire létaux ont été observés en association avec une h |
| 2 | 0.032 | AMLODIPINE | mibral | RCP | 4 | mécanisme pharmacocinétique de cette interaction n’est pas entièrement compris. Afin d’éviter une toxicité du tacrolimus, l’admini |
| 3 | 0.030 | AMLODIPINE |  | RCP | OCR — pagination non précisée | recommandé d'éviter I'administration concomitante d'inhibiteurs calciques comme I'amlodipine chez les patients susceptibles de pré |
| 4 | 0.030 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | alC lassificationOMS C08C C08CA01 C08CA c08 amlodipine derives de la dihydropyridine inhibiteurs calciques sélectifs a<effets vasc |
| 5 | 0.029 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | C08CA c08 amlodipine derives de la dihydropyridine inhibiteurs calciques sélectifs a<effets vasculaires inhibiteurs calciques syst |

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
| 1 | 30.163 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | la classe ANTAGONISTES DES CANAUX CALCIQUES ##### RIFAMPICINE SUBSTANCE Association deconseillee Precaution d'emploi Aucun medicam |
| 2 | 29.183 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | substance ou une classe (ex. rifampicine) Par gravité Tri Association déconseillée Aucun medicamentacettesubstancedansla nomenclat |
| 3 | 29.164 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | antagonistes des canaux calciques. Surveillance clinique et adaptation posologique pendant le traitement par I'inhibiteur enzymati |
| 4 | 28.715 | AMLODIPINE | mibral | Autre document PDF | OCR — pagination non précisée | toutes les spécialités qui contiennent cette substance Information, pas une prescription. Ces interactions ne remplacent pas I'avi |
| 5 | 28.311 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | la substance active avec d'autres medicaments, selon le Thesaurus de I'ANSM (France). Elles valent pour toutes les spécialités qui |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.877 | AMLODIPINE | mibral | RCP | 3 | être plus prononcée chez le sujet âgé. Par conséquent, une surveillance clinique et un ajustement de la dose pourront être nécessa |
| 2 | 0.871 | AMLODIPINE | mibral | RCP | 8 | des réductions cliniquement significatives de la pression artérielle à la fois en décubitus dorsal et en position debout pendant u |
| 3 | 0.866 | AMLODIPINE | mibral | RCP | 4 | mécanisme pharmacocinétique de cette interaction n’est pas entièrement compris. Afin d’éviter une toxicité du tacrolimus, l’admini |
| 4 | 0.865 | AMLODIPINE |  | RCP | OCR — pagination non précisée | anomalies au site d'administration/Fréquent/Fatigue, asthenie/ //Peu frequent/Douleur thoracique, douleur, malaise/ /Investigation |
| 5 | 0.865 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | alC lassificationOMS C08C C08CA01 C08CA c08 amlodipine derives de la dihydropyridine inhibiteurs calciques sélectifs a<effets vasc |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.030 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | substance ou une classe (ex. rifampicine) Par gravité Tri Association déconseillée Aucun medicamentacettesubstancedansla nomenclat |
| 2 | 0.029 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | alC lassificationOMS C08C C08CA01 C08CA c08 amlodipine derives de la dihydropyridine inhibiteurs calciques sélectifs a<effets vasc |
| 3 | 0.029 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | C08CA c08 amlodipine derives de la dihydropyridine inhibiteurs calciques sélectifs a<effets vasculaires inhibiteurs calciques syst |
| 4 | 0.027 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | par I'inhibiteur enzymatique et apres son arret. via la classeAN/Majoration des effets indésirables de I'antagoniste des canaux ca |
| 5 | 0.025 | AMLODIPINE | mibral | RCP | 5 | conduire des véhicules et à utiliser des machines. Si les patients traités par MIBRAL présentent des sensations vertigineuses, des |

### Q19 - Interaction avec le dantrolène IV
**Original question:** Que dit le passage sur l’association d’un antagoniste calcique avec le dantrolène administré par voie intraveineuse ? Précise à quel type de preuve le passage fait référence.
**French question after normalization:** Que dit le passage sur l’association d’un antagoniste calcique avec le dantrolène administré par voie intraveineuse ? Précise à quel type de preuve le passage fait référence.
**English translation:** Not used (same query as evalue_hit3.py)
**English dictionary terms:** method of administration, route of administration
**BM25 query:** Que dit le passage sur l’association d’un antagoniste calcique avec le dantrolène administré par voie intraveineuse ? Précise à quel type de preuve le passage fait référence. method of administration route of administration
**Semantic query:** Que dit le passage sur l’association d’un antagoniste calcique avec le dantrolène administré par voie intraveineuse ? Précise à quel type de preuve le passage fait référence. method of administration route of administration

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
| 1 | 0.888 | AMLODIPINE | mibral | Autre document PDF | OCR — pagination non précisée | /CONDUITE A TENIR Aucune conduite spécifique indiquée par la .source/RISQUES Avec le dantrolene administré par perfusion : chez I' |
| 2 | 0.881 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | Avec le dantrolene administre par perfusion : chez I'animal des Aucune conduite spécifigue indiquee par la source. cas de fibrilla |
| 3 | 0.874 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | gravité Tri Association déconseillée Aucun medicamentacettesubstancedansla nomenclature SUBSTANCE DANTROLENE CONDUITE A TENIR RISQ |
| 4 | 0.873 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | substance ou une classe (ex. rifampicine) Par gravité Tri Association déconseillée Aucun medicamentacettesubstancedansla nomenclat |
| 5 | 0.873 | AMLODIPINE |  | RCP | OCR — pagination non précisée | pourront étre nécessaires. ###### +InducteursduCYP3A4 Lors de la co - administration d'inducteurs connus du CYP3A4, la concentrati |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.032 | AMLODIPINE | mibral | Autre document PDF | OCR — pagination non précisée | /CONDUITE A TENIR Aucune conduite spécifique indiquée par la .source/RISQUES Avec le dantrolene administré par perfusion : chez I' |
| 2 | 0.031 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | gravité Tri Association déconseillée Aucun medicamentacettesubstancedansla nomenclature SUBSTANCE DANTROLENE CONDUITE A TENIR RISQ |
| 3 | 0.031 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | substance ou une classe (ex. rifampicine) Par gravité Tri Association déconseillée Aucun medicamentacettesubstancedansla nomenclat |
| 4 | 0.031 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | Avec le dantrolene administre par perfusion : chez I'animal des Aucune conduite spécifigue indiquee par la source. cas de fibrilla |
| 5 | 0.029 | AMLODIPINE |  | RCP | OCR — pagination non précisée | pourront étre nécessaires. ###### +InducteursduCYP3A4 Lors de la co - administration d'inducteurs connus du CYP3A4, la concentrati |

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
| 1 | 22.752 | MÉTHYLDOPA |  | RCP | 5 | conduites sur deux espèces. En clinique, l'analyse d'un nombre élevé de grossesses exposées n'a apparemment révélé aucun effet mal |
| 2 | 18.039 | DICLOFENAC |  | RCP | 19 | (40 nanomoles/L) peuvent être atteintes en 24 heures (16 heures) après administration de diclofénac sodique, comprimés pelliculés  |
| 3 | 17.998 | KETOPROFENE | koprofen | RCP | 4 | 4 Autres effets systémiques des AINS : ils sont en fonction du passage transdermique du principe actif et donc de la quantité de g |
| 4 | 16.769 | DICLOFENAC | biofenac | RCP | 22 | du groupe placebo. Dans une seconde étude clinique, d’une durée de 6 semaines menée en groupes parallèles, en double aveugle et ra |
| 5 | 16.541 | DICLOFENAC | biofenac | RCP | 22 | gastro-résistante du comprimé. Les concentrations plasmatiques maximales sont atteintes environ 2 heures après l’administration et |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.869 | DICLOFENAC | biofenac | RCP | 13 | temps que des antidiabétiques oraux sans influencer leur effet clinique. Des cas isolés d'effets hypoglycémiques ou hyperglycémiqu |
| 2 | 0.869 | CÉLÉCOXIB | CELEBREX | RCP | 7 | ont été considérés comme non répondeurs au lisinopril lors de la visite clinique finale contre 27 % des patients traités par place |
| 3 | 0.868 | SPIRONOLACTONE |  | RCP | 5 | conversion (IEC), antagonistes de l’angiotensine II (ARA II), anti-inflammatoires non stéroïdiens (y compris inhibiteurs sélectifs |
| 4 | 0.868 | DICLOFENAC | biofenac | Notice | 3 | : · si vous êtes allergique au diclofénac ou à l’un des autres composants contenus dans ce médicament, mentionnés dans la rubrique |
| 5 | 0.868 | DICLOFENAC | biofenac | Notice | 3 | duodénum ancien en évolution ou récidivant, · en cas d’hémorragie gastro-intestinale, hémorragie cérébrale ou autre hémorragie en  |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.028 | DICLOFENAC | biofenac | RCP | 12 | Version : 02 Page 12 sur 27 Version : 03 hémorragique chez des patients traités par une association concomitante de diclofénac et  |
| 2 | 0.027 | DICLOFENAC | biofenac | RCP | 22 | gastro-résistante du comprimé. Les concentrations plasmatiques maximales sont atteintes environ 2 heures après l’administration et |
| 3 | 0.025 | NÉBIVOLOL |  | RCP | 14 | chez les métaboliseurs lents. A l'état d'équilibre et à dose égale, le pic des concentrations plasmatiques du nébivolol inchangé e |
| 4 | 0.025 | COTRIMOXAZOLE |  | RCP | 4 | Avec le triméthoprime (seul ou associé) par voie orale : augmentation de la créatininémie avec diminution possible des concentrati |
| 5 | 0.016 | DICLOFENAC | biofenac | RCP | 13 | temps que des antidiabétiques oraux sans influencer leur effet clinique. Des cas isolés d'effets hypoglycémiques ou hyperglycémiqu |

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
| 1 | 22.752 | MÉTHYLDOPA |  | RCP | 5 | conduites sur deux espèces. En clinique, l'analyse d'un nombre élevé de grossesses exposées n'a apparemment révélé aucun effet mal |
| 2 | 18.039 | DICLOFENAC |  | RCP | 19 | (40 nanomoles/L) peuvent être atteintes en 24 heures (16 heures) après administration de diclofénac sodique, comprimés pelliculés  |
| 3 | 17.998 | KETOPROFENE | koprofen | RCP | 4 | 4 Autres effets systémiques des AINS : ils sont en fonction du passage transdermique du principe actif et donc de la quantité de g |
| 4 | 16.769 | DICLOFENAC | biofenac | RCP | 22 | du groupe placebo. Dans une seconde étude clinique, d’une durée de 6 semaines menée en groupes parallèles, en double aveugle et ra |
| 5 | 16.541 | DICLOFENAC | biofenac | RCP | 22 | gastro-résistante du comprimé. Les concentrations plasmatiques maximales sont atteintes environ 2 heures après l’administration et |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.869 | TRAMADOL | TRAMADOL ARROW | RCP | 3 | apparaissent, il est conseillé aux patients de contacter leur médecin. Les patients devront être surveillés pour détecter les sign |
| 2 | 0.868 | TRAMADOL | TRAMADOL ARROW | RCP | 16 | aucun changement lié au principe actif n’a été observé sur les paramètres hématologiques, biochimiques et histologiques. Des effet |
| 3 | 0.867 | DICLOFENAC | biofenac | Notice | 3 | : · si vous êtes allergique au diclofénac ou à l’un des autres composants contenus dans ce médicament, mentionnés dans la rubrique |
| 4 | 0.867 | DICLOFENAC | biofenac | RCP | 13 | temps que des antidiabétiques oraux sans influencer leur effet clinique. Des cas isolés d'effets hypoglycémiques ou hyperglycémiqu |
| 5 | 0.866 | SPIRONOLACTONE |  | RCP | 5 | conversion (IEC), antagonistes de l’angiotensine II (ARA II), anti-inflammatoires non stéroïdiens (y compris inhibiteurs sélectifs |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.029 | CLINDAMYCINE | acnestop | Autre document PDF | OCR — pagination non précisée | concentrations sanguines de I'immunosuppresseur avec risque de perte de I'activité immunosuppressive./ //Source : ANSM/ /<Medicame |
| 2 | 0.016 | MÉTHYLDOPA |  | RCP | 5 | conduites sur deux espèces. En clinique, l'analyse d'un nombre élevé de grossesses exposées n'a apparemment révélé aucun effet mal |
| 3 | 0.016 | TRAMADOL | TRAMADOL ARROW | RCP | 3 | apparaissent, il est conseillé aux patients de contacter leur médecin. Les patients devront être surveillés pour détecter les sign |
| 4 | 0.016 | DICLOFENAC |  | RCP | 19 | (40 nanomoles/L) peuvent être atteintes en 24 heures (16 heures) après administration de diclofénac sodique, comprimés pelliculés  |
| 5 | 0.016 | TRAMADOL | TRAMADOL ARROW | RCP | 16 | aucun changement lié au principe actif n’a été observé sur les paramètres hématologiques, biochimiques et histologiques. Des effet |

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
| 1 | 38.317 | CLINDAMYCINE | derma-t | Autre document PDF | 5 | augmentation éventuelle de sa I'immunosuppresseur, avec risque de perte de posologie. I'activitéimmunosuppressive. Source : ANSM C |
| 2 | 38.317 | CLINDAMYCINE | derma-t | Autre document PDF | 5 | augmentation éventuelle de sa I'immunosuppresseur, avec risque de perte de posologie. I'activitéimmunosuppressive. Source : ANSM C |
| 3 | 35.212 | CLINDAMYCINE | clinaram | Autre document PDF | 5 | CLINARAM150mggelule:équivalentsenAlgerie/DwaDZ Controle plus fréquent de I'INR. Adaptation AugmentationdeI'effetdeI'antivitamineK  |
| 4 | 34.680 | CLINDAMYCINE | acnestop | Autre document PDF | 5 | CONDUITE A TENIR RISQUES Controlerenforcédesdosagessanguinsde Diminution des concentrations sanguines de tacrolimusetaugmentationé |
| 5 | 33.922 | CLINDAMYCINE | acnestop | Autre document PDF | OCR — pagination non précisée | concentrations sanguines de I'immunosuppresseur avec risque de perte de I'activité immunosuppressive./ //Source : ANSM/ /<Medicame |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.885 | CLINDAMYCINE | clinaram | Autre document PDF | 5 | administré par voie parentérale et/ou peritonéale avant, pendant ou apres I'agent curarisant. Substances de la classe (1） via la c |
| 2 | 0.878 | CLINDAMYCINE | derma-t | Autre document PDF | 5 | augmentation éventuelle de sa I'immunosuppresseur, avec risque de perte de posologie. I'activitéimmunosuppressive. Source : ANSM C |
| 3 | 0.878 | CLINDAMYCINE | derma-t | Autre document PDF | 5 | augmentation éventuelle de sa I'immunosuppresseur, avec risque de perte de posologie. I'activitéimmunosuppressive. Source : ANSM C |
| 4 | 0.877 | AMOXICILLINE + ACIDE CLAVULANIQUE | AMOXICILLINE_ACIDE_CLAVULANIQUE_ALMUS | RCP | 5 | cas de survenue de colite associée aux antibiotiques, l’association amoxicilline/acide clavulanique doit immédiatement être arrêté |
| 5 | 0.876 | CLINDAMYCINE | acnestop | Autre document PDF | OCR — pagination non précisée | concentrations sanguines de I'immunosuppresseur avec risque de perte de I'activité immunosuppressive./ //Source : ANSM/ /<Medicame |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.033 | CLINDAMYCINE | derma-t | Autre document PDF | 5 | augmentation éventuelle de sa I'immunosuppresseur, avec risque de perte de posologie. I'activitéimmunosuppressive. Source : ANSM C |
| 2 | 0.032 | CLINDAMYCINE | derma-t | Autre document PDF | 5 | augmentation éventuelle de sa I'immunosuppresseur, avec risque de perte de posologie. I'activitéimmunosuppressive. Source : ANSM C |
| 3 | 0.032 | CLINDAMYCINE | clinaram | Autre document PDF | 5 | administré par voie parentérale et/ou peritonéale avant, pendant ou apres I'agent curarisant. Substances de la classe (1） via la c |
| 4 | 0.031 | CLINDAMYCINE | acnestop | Autre document PDF | OCR — pagination non précisée | concentrations sanguines de I'immunosuppresseur avec risque de perte de I'activité immunosuppressive./ //Source : ANSM/ /<Medicame |
| 5 | 0.029 | CLINDAMYCINE | clinaram | Autre document PDF | 5 | CLINARAM150mggelule:équivalentsenAlgerie/DwaDZ Controle plus fréquent de I'INR. Adaptation AugmentationdeI'effetdeI'antivitamineK  |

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
| 1 | 36.883 | GENTAMICINE | genta_80 | Autre document PDF | 4 | Tout déplier ...Chercher une substance ou une classe (ex. rifampicine) Par gravitév Tri Contre-indication 2 Aucunmedicamentacettes |
| 2 | 34.357 | GENTAMICINE | gentacine | Autre document PDF | 4 | Tout déplier ...Chercher une substance ou une classe (ex. rifampicine) Par gravitév ! Contre-indication 2 Aucunmedicamentacettesub |
| 3 | 30.018 | NAPROXENE |  | Autre document PDF | 13 | Precautions (5.11) and Use in Specific Populations (8.1)] . Avoid Concomitant Use of NSAIDs Inform patients that the concomitant u |
| 4 | 29.564 | NAPROXENE |  | Autre document PDF | 7 | Nervous System:anxiety, asthenia, confusion, nervousness, paresthesia, somnolence, tremors, convulsions, coma, hallucinations Resp |
| 5 | 28.833 | AZITHROMYCINE |  | Notice | 1 | Pregnancy Your doctor will decide if you should take this medicine during pregnancy, only after making sure that the benefits outw |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.862 | LÉVOFLOXACINE |  | RCP | OCR — pagination non précisée | chez les patients traités par lévofloxacine en association avec un antivitamine K (par exemple, la warfarine). En conséquence, les |
| 2 | 0.861 | AMLODIPINE | mibral | RCP | 3 | être plus prononcée chez le sujet âgé. Par conséquent, une surveillance clinique et un ajustement de la dose pourront être nécessa |
| 3 | 0.861 | MELOXICAM |  | RCP | 10 | être pris en compte lorsque le méloxicam est administré de manière concomitante à des médicaments connus pour inhiber, ou pour êtr |
| 4 | 0.860 | ENALAPRIL |  | RCP | 16 | les essais cliniques. Declaration des effetsindesirables suspectes La déclaration des effets indésirables suspecteés apres autoris |
| 5 | 0.859 | DICLOFENAC |  | RCP | 8 | mis en œuvre les précautions recommandées. Pour connaître les risques et les niveaux de contraintes spécifiques aux médicaments hy |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.029 | DICLOFENAC |  | RCP | 8 | mis en œuvre les précautions recommandées. Pour connaître les risques et les niveaux de contraintes spécifiques aux médicaments hy |
| 2 | 0.028 | GENTAMICINE | genta_80 | Autre document PDF | 4 | Tout déplier ...Chercher une substance ou une classe (ex. rifampicine) Par gravitév Tri Contre-indication 2 Aucunmedicamentacettes |
| 3 | 0.024 | PARACÉTAMOL + CODÉINE | PARACETAMOL CODEINE ARROW | RCP | 9 | Associations contre-indiquées + Oxybate de sodium Risque majoré de dépression respiratoire, pouvant être fatale en cas de surdosag |
| 4 | 0.016 | LÉVOFLOXACINE |  | RCP | OCR — pagination non précisée | chez les patients traités par lévofloxacine en association avec un antivitamine K (par exemple, la warfarine). En conséquence, les |
| 5 | 0.016 | AMLODIPINE | mibral | RCP | 3 | être plus prononcée chez le sujet âgé. Par conséquent, une surveillance clinique et un ajustement de la dose pourront être nécessa |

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
| 1 | 21.016 | GENTAMICINE | genta_80 | Autre document PDF | 5 | GENTA 80 40 mg/ml(80mg/2ml) :équivalents/ DwaDZ A prendre en compte Contre-indication CLASSE AUTRESAMINOSIDES CONDUITE A TENIR RIS |
| 2 | 21.016 | GENTAMICINE | genta_80 | Autre document PDF | 5 | GENTA 80 40 mg/ml(80mg/2ml) :équivalents/ DwaDZ A prendre en compte Contre-indication CLASSE AUTRESAMINOSIDES CONDUITE A TENIR RIS |
| 3 | 18.447 | GENTAMICINE | s_genta | Autre document PDF | 5 | S-GENTA 10 mg/ml : équivalents en Algerie/DwaDZ Aucune conduite spécifique indiquée par la Risque de potentialisation de la toxici |
| 4 | 18.447 | GENTAMICINE | s_genta | Autre document PDF | 5 | S-GENTA 10 mg/ml : équivalents en Algerie/DwaDZ Aucune conduite spécifique indiquée par la Risque de potentialisation de la toxici |
| 5 | 16.054 | GENTAMICINE | genta_80 | RCP | 6 | BasedeDonneesPubliquedesMedicaments ·Cirrhose de grades B et C selon la classification de Child-Pugh, · Myasthénie, d'injection, · |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.866 | GENTAMICINE | s_genta | Autre document PDF | 5 | viala classeAMINOSIDES Source:ANSM Aucunmedicamentacettesubstancedanslanomenclature SUBSTANCE POLYMYXINE B CONDUITE A TENIR RISQUE |
| 2 | 0.864 | GENTAMICINE | genta_80 | RCP | 6 | BasedeDonneesPubliquedesMedicaments ·Cirrhose de grades B et C selon la classification de Child-Pugh, · Myasthénie, d'injection, · |
| 3 | 0.862 | GENTAMICINE | genta_80 | Autre document PDF | 4 | Tout déplier ...Chercher une substance ou une classe (ex. rifampicine) Par gravitév Tri Contre-indication 2 Aucunmedicamentacettes |
| 4 | 0.861 | GENTAMICINE | genta_80 | Autre document PDF | 4 | Tout déplier ...Chercher une substance ou une classe (ex. rifampicine) Par gravitév Tri Contre-indication 2 Aucunmedicamentacettes |
| 5 | 0.859 | GENTAMICINE | genta_80 | Autre document PDF | 5 | A TENIR RISQUES Si l'associationne peutetreévitée,surveillance Addition des effets néphrotoxiques. stricte avec une justification  |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.032 | GENTAMICINE | genta_80 | RCP | 6 | BasedeDonneesPubliquedesMedicaments ·Cirrhose de grades B et C selon la classification de Child-Pugh, · Myasthénie, d'injection, · |
| 2 | 0.028 | GENTAMICINE | genta_80 | Autre document PDF | 4 | Tout déplier ...Chercher une substance ou une classe (ex. rifampicine) Par gravitév Tri Contre-indication 2 Aucunmedicamentacettes |
| 3 | 0.028 | GENTAMICINE | genta_80 | Autre document PDF | 4 | Tout déplier ...Chercher une substance ou une classe (ex. rifampicine) Par gravitév Tri Contre-indication 2 Aucunmedicamentacettes |
| 4 | 0.027 | GENTAMICINE | gentacine | Autre document PDF | 4 | Tout déplier ...Chercher une substance ou une classe (ex. rifampicine) Par gravitév ! Contre-indication 2 Aucunmedicamentacettesub |
| 5 | 0.026 | GENTAMICINE | gentacine | Autre document PDF | 4 | Tout déplier ...Chercher une substance ou une classe (ex. rifampicine) Par gravitév ! Contre-indication 2 Aucunmedicamentacettesub |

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
| 1 | 30.018 | NAPROXENE |  | Autre document PDF | 13 | Precautions (5.11) and Use in Specific Populations (8.1)] . Avoid Concomitant Use of NSAIDs Inform patients that the concomitant u |
| 2 | 29.564 | NAPROXENE |  | Autre document PDF | 7 | Nervous System:anxiety, asthenia, confusion, nervousness, paresthesia, somnolence, tremors, convulsions, coma, hallucinations Resp |
| 3 | 28.672 | NAPROXENE |  | Autre document PDF | 7 | epidemiological studies showed that concomitant use of drugs that interfere with serotonin reuptake and an NSAID may potentiate th |
| 4 | 28.159 | NAPROXENE |  | Autre document PDF | 8 | Sucralfate Clinical Impact: Concomitant administration of some antacids (magnesium oxide or aluminum hydroxide) and sucralfate can |
| 5 | 27.773 | NAPROXENE |  | Autre document PDF | 7 | increased 15%, and the renal clearance decreased by approximately 20%. This effect has been attributed to NSAID inhibition of rena |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.875 | NÉFOPAM |  | Autre document PDF | 11 | doi: 10.1097/00007691- 200304000-00010. [DOI ] [PubMed] [Google Scholar ] 21. Riviere JP. Retrait en 2011 du dextropropoxyphène: q |
| 2 | 0.874 | CÉFIXIME |  | Notice | 2 | de ce médicament, peut entraîner un risque d'encéphalopathie pouvant se traduire par des convulsions, une confusion, des troubles  |
| 3 | 0.874 | NÉFOPAM |  | Autre document PDF | 11 | [PMC free article] [PubMed] [Google Scholar ] 18. Aubrun F. Clinicaltrials.gov. Post-operative Analgesic Effect of Oral Nefopam: a |
| 4 | 0.873 | DICLOFENAC |  | RCP | 8 | mis en œuvre les précautions recommandées. Pour connaître les risques et les niveaux de contraintes spécifiques aux médicaments hy |
| 5 | 0.871 | PERINDOPRIL | perindosyl | Autre document PDF | 2 | non associes conversion (IEC) non associes perindopril ★ Interactions médicamenteuses Interactions de la substance active avec d'a |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.027 | DICLOFENAC |  | RCP | 8 | mis en œuvre les précautions recommandées. Pour connaître les risques et les niveaux de contraintes spécifiques aux médicaments hy |
| 2 | 0.016 | NAPROXENE |  | Autre document PDF | 13 | Precautions (5.11) and Use in Specific Populations (8.1)] . Avoid Concomitant Use of NSAIDs Inform patients that the concomitant u |
| 3 | 0.016 | NÉFOPAM |  | Autre document PDF | 11 | doi: 10.1097/00007691- 200304000-00010. [DOI ] [PubMed] [Google Scholar ] 21. Riviere JP. Retrait en 2011 du dextropropoxyphène: q |
| 4 | 0.016 | CÉFIXIME |  | Notice | 2 | de ce médicament, peut entraîner un risque d'encéphalopathie pouvant se traduire par des convulsions, une confusion, des troubles  |
| 5 | 0.016 | NAPROXENE |  | Autre document PDF | 7 | Nervous System:anxiety, asthenia, confusion, nervousness, paresthesia, somnolence, tremors, convulsions, coma, hallucinations Resp |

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
| 1 | 47.396 | SPIRONOLACTONE |  | RCP | 6 | entraîner une hyperkaliémie cliniquement significative. Associations contre-indiquées + Autres diurétiques épargneurs de potassium |
| 2 | 42.110 | SPIRONOLACTONE |  | Notice | 4 | · médicaments de la même famille que la spironolactone (diurétiques épargneurs de potassium : tels que l’amiloride, le canrénoate  |
| 3 | 41.433 | SPIRONOLACTONE |  | Notice | 2 | fonctionnent mal (insuffisance rénale sévère ou aiguë, insuffisance rénale modérée chez l’enfant), · si votre foie fonctionne mal  |
| 4 | 41.219 | SPIRONOLACTONE |  | Notice | 2 | 1. QU’EST-CE QUE ALDACTONE 75 mg, comprimé sécable ET DANS QUELS CAS EST-IL UTILISE ? Classe pharmacothérapeutique : Diurétiques é |
| 5 | 39.161 | SPIRONOLACTONE |  | RCP | 6 | sels de potassium, tandis que l’association d’un IEC et d’un AINS, par exemple, est à moindre risque dès l’instant que sont mises  |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.907 | LOSARTAN |  | Autre document PDF | 4 | qu'ils soient diabétiques ou non. Dans une étude clinique menée chez des patients diabétiques de type 2 présentant une néphropathi |
| 2 | 0.907 | SPIRONOLACTONE |  | RCP | 6 | c’est-à-dire qu’il est essentiellement « sans sodium ». 4.5. Interactions avec d'autres médicaments et autres formes d'interaction |
| 3 | 0.905 | SPIRONOLACTONE |  | RCP | 6 | sels de potassium, tandis que l’association d’un IEC et d’un AINS, par exemple, est à moindre risque dès l’instant que sont mises  |
| 4 | 0.897 | SPIRONOLACTONE |  | RCP | 7 | une quantité de potassium > à 1 mmol/prise, hyperkaliémie potentiellement létale, notamment chez l'insuffisant rénal (addition des |
| 5 | 0.897 | LOSARTAN |  | RCP | 4 | due(s) a un traitement diuretique intensif, un régime sans sel, des diarrhees ou des vomissements. Il convient de traiter ces path |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.031 | SPIRONOLACTONE |  | RCP | 6 | sels de potassium, tandis que l’association d’un IEC et d’un AINS, par exemple, est à moindre risque dès l’instant que sont mises  |
| 2 | 0.031 | LOSARTAN |  | Autre document PDF | 4 | qu'ils soient diabétiques ou non. Dans une étude clinique menée chez des patients diabétiques de type 2 présentant une néphropathi |
| 3 | 0.031 | SPIRONOLACTONE |  | RCP | 6 | entraîner une hyperkaliémie cliniquement significative. Associations contre-indiquées + Autres diurétiques épargneurs de potassium |
| 4 | 0.031 | SPIRONOLACTONE |  | Notice | 4 | · médicaments de la même famille que la spironolactone (diurétiques épargneurs de potassium : tels que l’amiloride, le canrénoate  |
| 5 | 0.031 | SPIRONOLACTONE |  | RCP | 6 | c’est-à-dire qu’il est essentiellement « sans sodium ». 4.5. Interactions avec d'autres médicaments et autres formes d'interaction |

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
| 1 | 35.073 | LOSARTAN |  | Autre document PDF | 8 | contient des composants qui inhibent les enzymes CYP450 et peuvent diminuer la concentration du métabolite actif du losartan, ce q |
| 2 | 32.276 | NAPROXENE |  | Autre document PDF | 7 | Nervous System:anxiety, asthenia, confusion, nervousness, paresthesia, somnolence, tremors, convulsions, coma, hallucinations Resp |
| 3 | 32.144 | NAPROXENE |  | Autre document PDF | 13 | Precautions (5.11) and Use in Specific Populations (8.1)] . Avoid Concomitant Use of NSAIDs Inform patients that the concomitant u |
| 4 | 31.829 | NAPROXENE |  | Autre document PDF | 7 | epidemiological studies showed that concomitant use of drugs that interfere with serotonin reuptake and an NSAID may potentiate th |
| 5 | 30.267 | NAPROXENE |  | Autre document PDF | 8 | Sucralfate Clinical Impact: Concomitant administration of some antacids (magnesium oxide or aluminum hydroxide) and sucralfate can |

**Semantic** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.878 | LOSARTAN |  | Autre document PDF | 7 | au galactose, un déficit en lactase de Lapp ou un syndrome de malabsorption du glucose ou du galactose (maladies héréditaires rare |
| 2 | 0.873 | LOSARTAN |  | Autre document PDF | 8 | La prudence s'impose en cas de co-administration de lithium et de losartan. Si cette association s'avère indispensable, il est rec |
| 3 | 0.872 | LOSARTAN |  | Autre document PDF | 4 | (par exemple les médicaments contenant du triméthoprime) ne doivent pas être utilisés en association avec le losartan (voir rubriq |
| 4 | 0.871 | LOSARTAN |  | Autre document PDF | 6 | soit considéré comme essentiel, il est recommandé de modifier le traitement antihypertenseur pour un médicament ayant un profil de |
| 5 | 0.870 | LOSARTAN |  | Autre document PDF | 7 | blocage du SRAA par co-administration d’un IEC, d’un antagoniste des récepteurs de l'angiotensine II ou de l’aliskiren n'est donc  |

**Hybrid** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.030 | LOSARTAN |  | Autre document PDF | 7 | au galactose, un déficit en lactase de Lapp ou un syndrome de malabsorption du glucose ou du galactose (maladies héréditaires rare |
| 2 | 0.028 | LOSARTAN |  | Autre document PDF | 7 | a été observé dans une étude clinique que le fluconazole (un inhibiteur du CYP2C9) diminue l'exposition au métabolite actif d'envi |
| 3 | 0.027 | LOSARTAN |  | Autre document PDF | 8 | La prudence s'impose en cas de co-administration de lithium et de losartan. Si cette association s'avère indispensable, il est rec |
| 4 | 0.016 | LOSARTAN |  | Autre document PDF | 8 | contient des composants qui inhibent les enzymes CYP450 et peuvent diminuer la concentration du métabolite actif du losartan, ce q |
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
| 1 | 53.293 | LOSARTAN | COZZAR | Nomenclature | nom commercial COZZAR | COZZAR est un nom commercial de la DCI losartan (dénomination commune internationale : losartan). Nomenclature pharmaceutique algé |
| 2 | 50.341 | LOSARTAN POTASSIUM | COZZAR / COZAAR | Nomenclature | nom commercial COZZAR / COZAAR | COZZAR / COZAAR est un nom commercial de la DCI Losartan potassium (dénomination commune internationale : Losartan potassium). Nom |
| 3 | 38.664 | LOSARTAN |  | Nomenclature | DCI losartan | Nomenclature pharmaceutique algérienne — DCI losartan (code ATC C09CA01, classe Antihypertenseurs). Liste des formes pharmaceutiqu |
| 4 | 37.523 | LOSARTAN POTASSIUM |  | Nomenclature | DCI Losartan potassium | Nomenclature pharmaceutique algérienne — DCI Losartan potassium (code ATC , classe ). Liste des formes pharmaceutiques, dosages et |
| 5 | 35.242 | LOSARTAN | cozzar | Autre document PDF | 1 | COZZAR50mg:équivalentsenAlgerie/DwaDZ DwaDZ — DCI-DENOMINATIONCOMMUNEINTERNATIONALE Medicament actif LOSARTANPOTASSIQUE COZZAR 50  |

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
| 1 | 47.510 | CLINDAMYCINE | ACNESTOP | Nomenclature | nom commercial ACNESTOP | ACNESTOP est un nom commercial de la DCI clindamycine (dénomination commune internationale : clindamycine). Nomenclature pharmaceu |
| 2 | 38.174 | CLINDAMYCINE | acnestop | Autre document PDF | OCR — pagination non précisée | ; la substance du médicament est rapprochée automatiquement du thésaurus. Une erreur ? Ecrive <u>z-</u> <u>nous</u> 5/7 https : // |
| 3 | 37.195 | CLINDAMYCINE | acnestop | Autre document PDF | 2 | ACNESTOP1%(10mg/ml):équivalentsenAlgerie/DwaDZ IDENTIFICATION REPERES CLINDAMYCINE DCI (Substance PPA PHOSPHATE EXPRIME active) Pr |
| 4 | 35.142 | CLINDAMYCINE | acnestop | Autre document PDF | 6 | ACNESTOP 1%(10 mg/ml):équivalents enAlgerie/DwaDZ Questions fréquentes ?Quelle est la substance active de ACNESTOP 1% (1oMG/ML) La |
| 5 | 33.985 | CLINDAMYCINE | acnestop | Autre document PDF | OCR — pagination non précisée | :/ /ww w. /me di cament/enre gi strement/1821/acnesto p-1- 10mg - m l- gel -d erm i que#mem e- dc i 1/7 ACNESTOP 1%(10 mg/ml) : éq |

**Semantic** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.884 | CLINDAMYCINE | ACNESTOP | Nomenclature | nom commercial ACNESTOP | ACNESTOP est un nom commercial de la DCI clindamycine (dénomination commune internationale : clindamycine). Nomenclature pharmaceu |
| 2 | 0.866 | CLINDAMYCINE |  | Nomenclature | DCI clindamycine | Nomenclature pharmaceutique algérienne — DCI clindamycine (code ATC J01FF01, classe Antibiotiques). Liste des formes pharmaceutiqu |
| 3 | 0.864 | CLINDAMYCINE | CLEAN-ACNE | Nomenclature | nom commercial CLEAN-ACNE | CLEAN-ACNE est un nom commercial de la DCI clindamycine (dénomination commune internationale : clindamycine). Nomenclature pharmac |
| 4 | 0.864 | CLINDAMYCINE | acnestop | Autre document PDF | 7 | ACNESTOP1%(10mg/ml):équivalentsenAlgerie/DwaDZ https://www. /medicament/enregistrement/1821/acnestop-1-10mg-ml-gel-dermique#intera |
| 5 | 0.863 | CLINDAMYCINE | acnestop | Autre document PDF | OCR — pagination non précisée | :/ /ww w. /me di cament/enre gi strement/1821/acnesto p-1- 10mg - m l- gel -d erm i que#mem e- dc i 1/7 ACNESTOP 1%(10 mg/ml) : éq |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.033 | CLINDAMYCINE | ACNESTOP | Nomenclature | nom commercial ACNESTOP | ACNESTOP est un nom commercial de la DCI clindamycine (dénomination commune internationale : clindamycine). Nomenclature pharmaceu |
| 2 | 0.031 | CLINDAMYCINE | acnestop | Autre document PDF | OCR — pagination non précisée | :/ /ww w. /me di cament/enre gi strement/1821/acnesto p-1- 10mg - m l- gel -d erm i que#mem e- dc i 1/7 ACNESTOP 1%(10 mg/ml) : éq |
| 3 | 0.031 | CLINDAMYCINE |  | Nomenclature | DCI clindamycine | Nomenclature pharmaceutique algérienne — DCI clindamycine (code ATC J01FF01, classe Antibiotiques). Liste des formes pharmaceutiqu |
| 4 | 0.030 | CLINDAMYCINE | acnestop | Autre document PDF | OCR — pagination non précisée | ; la substance du médicament est rapprochée automatiquement du thésaurus. Une erreur ? Ecrive <u>z-</u> <u>nous</u> 5/7 https : // |
| 5 | 0.029 | CLINDAMYCINE | CLEAN-ACNE | Nomenclature | nom commercial CLEAN-ACNE | CLEAN-ACNE est un nom commercial de la DCI clindamycine (dénomination commune internationale : clindamycine). Nomenclature pharmac |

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
| 1 | 19.911 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | C08CA c08 amlodipine derives de la dihydropyridine inhibiteurs calciques sélectifs a<effets vasculaires inhibiteurs calciques syst |
| 2 | 19.797 | SPIRONOLACTONE |  | Notice | 5 | fonction du poids de l’enfant. Le comprimé peut être divisé en doses égales. Utilisation chez les adultes La dose recommandée vari |
| 3 | 19.677 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | alC lassificationOMS C08C C08CA01 C08CA c08 amlodipine derives de la dihydropyridine inhibiteurs calciques sélectifs a<effets vasc |
| 4 | 19.567 | IBUPROFENE | gelfen | RCP | 2 | autres formes d’interactions En raison du faible passage systémique lors d'un usage normal du gel, les interactions médicamenteuse |
| 5 | 19.218 | IBUPROFENE | gelfen | RCP | 2 | réservé à l'adulte (plus de 15 ans). • Ne pas appliquer sur les muqueuses, ni sur les yeux. • L'apparition d'une réaction cutanée  |

**Semantic** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.857 | LÉVOFLOXACINE |  | RCP | OCR — pagination non précisée | chez les patients traités par lévofloxacine en association avec un antivitamine K (par exemple, la warfarine). En conséquence, les |
| 2 | 0.852 | LOSARTAN |  | Autre document PDF | 2 | la commission de la transparence (CT), il est possible de se référer a la /aux spécialite(s) de référence du groupe generique auqu |
| 3 | 0.850 | NÉBIVOLOL |  | Notice | 3 | doit pas être arrêté brutalement, sauf si votre médecin vous l'a clairement indiqué après vous avoir consulté (voir la section 3). |
| 4 | 0.849 | RAMIPRIL |  | Autre document PDF | 2 | la transparence (CT), il est possible de se reférer a la /aux spécialité(s) de reférence du groupe generique auquel appartient ce  |
| 5 | 0.848 | NÉFOPAM |  | Notice | 8 | MINISTÈRE DU TRAVAIL, DE LA SANTÉ, DES SOLIDARITÉS ET DES FAMILLES https:// /medicament/68701965/extrait#tab-notice 8/8 |

**Hybrid** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.025 | COTRIMOXAZOLE |  | RCP | 3 | fortes doses des deux produits (déficit en acide folique par l’association de deux 2-4 diaminopyrimidines). Contrôle régulier de l |
| 2 | 0.016 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | C08CA c08 amlodipine derives de la dihydropyridine inhibiteurs calciques sélectifs a<effets vasculaires inhibiteurs calciques syst |
| 3 | 0.016 | LÉVOFLOXACINE |  | RCP | OCR — pagination non précisée | chez les patients traités par lévofloxacine en association avec un antivitamine K (par exemple, la warfarine). En conséquence, les |
| 4 | 0.016 | LOSARTAN |  | Autre document PDF | 2 | la commission de la transparence (CT), il est possible de se référer a la /aux spécialite(s) de référence du groupe generique auqu |
| 5 | 0.016 | SPIRONOLACTONE |  | Notice | 5 | fonction du poids de l’enfant. Le comprimé peut être divisé en doses égales. Utilisation chez les adultes La dose recommandée vari |
