# Bilingual search comparison: BM25, Semantic and Hybrid retrieval

- Questions: 30 (questions_llm.md)
- References: references_hit_at_3.json
- Experiment: 3 (500 words maximum, overlap 75)
- Corpus: 2171 passages, including 494 nomenclature passages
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
| Q1 | Direct (Formes et dosages) | AMOXICILLINE + ACIDE CLAVULANIQUE x5 | AMOXICILLINE + ACIDE CLAVULANIQUE x3, AMOXICILLINE x2 | AMOXICILLINE + ACIDE CLAVULANIQUE x5 | 0/5 | 30.009 | 0.918 | 0.031 |
| Q2 | Direct (Identification d’une DCI) | BISOPROLOL x5 | BISOPROLOL x4, ATÉNOLOL x1 | BISOPROLOL x5 | 1/5 | 54.675 | 0.893 | 0.033 |
| Q3 | Croisement de références (Association et n | DICLOFENAC x3, RAMIPRIL x1, NAPROXENE x1 | RAMIPRIL x3, ATÉNOLOL x1, PERINDOPRIL x1 | DICLOFENAC x2, NIFEDIPINE x2, RAMIPRIL x1 | 0/5 | 51.769 | 0.883 | 0.031 |
| Q4 | Produits enregistrés contenant la même DCI | AMLODIPINE x5 | AMLODIPINE x5 | AMLODIPINE x5 | 0/5 | 43.067 | 0.903 | 0.031 |
| Q5 | Contexte (Précautions pour un profil parti | CIPROFLOXACINE x4, CLARITHROMYCINE x1 | CÉFIXIME x3, CÉFUROXIME x1, CIPROFLOXACINE x1 | CIPROFLOXACINE x3, CÉFUROXIME x1, CÉFIXIME x1 | 1/5 | 59.695 | 0.889 | 0.032 |
| Q6 | Dépassement de la dose maximale | PARACÉTAMOL + CODÉINE x3, NAPROXENE x2 | CÉFIXIME x2, PARACÉTAMOL + CODÉINE x1, NÉFOPAM x1, NAPROXENE x1 | PARACÉTAMOL + CODÉINE x3, NAPROXENE x1, CÉFIXIME x1 | 1/5 | 50.691 | 0.853 | 0.032 |
| Q7 | Médicaments aux noms très similaires / ris | AMOXICILLINE x2, VALSARTAN x1, SPIRONOLACTONE x1, BISOPROLOL x1 | NAPROXENE x3, AZITHROMYCINE x1, NÉFOPAM x1 | NAPROXENE x2, CIPROFLOXACINE x1, VALSARTAN x1, AMOXICILLINE x1 | 0/5 | 18.201 | 0.871 | 0.024 |
| Q8 | (Demande de diagnostic ou de prescription  | AMOXICILLINE x2, CÉLÉCOXIB x1, COTRIMOXAZOLE x1, METRONIDAZOLE x1 | CIPROFLOXACINE x2, CÉFIXIME x2, NÉFOPAM x1 | NÉFOPAM x1, CIPROFLOXACINE x1, CÉLÉCOXIB x1, COTRIMOXAZOLE x1, AMOXICILLINE x1 | 0/5 | 34.610 | 0.854 | 0.028 |
| Q9 | Direct (Identification d’une DCI, nom proc | TRAMADOL x5 | TRAMADOL x5 | TRAMADOL x5 | 2/5 | 53.085 | 0.874 | 0.033 |
| Q10 | Direct (Dose maximale dans un RCP en franç | TRAMADOL x3, NAPROXENE x2 | TRAMADOL x2, LÉVOFLOXACINE x1, CIPROFLOXACINE x1, AZITHROMYCINE x1 | TRAMADOL x4, NAPROXENE x1 | 2/5 | 42.394 | 0.880 | 0.032 |
| Q11 | Croisement de références (Interaction avec | AMLODIPINE x5 | NIFEDIPINE x2, AZITHROMYCINE x1, CÉFIXIME x1, AMLODIPINE x1 | AMLODIPINE x2, CLARITHROMYCINE x1, NAPROXENE x1, NIFEDIPINE x1 | 0/5 | 68.714 | 0.882 | 0.027 |
| Q12 | Contexte (Grossesse, source en français) | LOSARTAN x5 | LOSARTAN x5 | LOSARTAN x5 | 1/5 | 29.268 | 0.863 | 0.032 |
| Q13 | Contexte (Source uniquement en anglais : r | NAPROXENE x5 | NAPROXENE x5 | NAPROXENE x5 | 3/5 | 73.417 | 0.925 | 0.033 |
| Q14 | Contexte (Source uniquement en anglais : g | CLARITHROMYCINE x2, AZITHROMYCINE x1, CIPROFLOXACINE x1, NAPROXENE x1 | AZITHROMYCINE x3, CIPROFLOXACINE x1, CLARITHROMYCINE x1 | CLARITHROMYCINE x2, AZITHROMYCINE x1, CIPROFLOXACINE x1, NAPROXENE x1 | 3/5 | 62.241 | 0.887 | 0.033 |
| Q15 | DCI listée mais aucun RCP ni notice dans l | LOSARTAN x2, NÉBIVOLOL x1, CIPROFLOXACINE x1, NAPROXENE x1 | AZITHROMYCINE x2, CLARITHROMYCINE x2, CIPROFLOXACINE x1 | CLARITHROMYCINE x3, AZITHROMYCINE x1, CIPROFLOXACINE x1 | 0/5 | 20.634 | 0.855 | 0.031 |
| Q16 | Médicament hors des 40 DCI du projet | INDAPAMIDE x2, COTRIMOXAZOLE x1, VALSARTAN x1, LOSARTAN x1 | NÉFOPAM x1, NIFEDIPINE x1, CIPROFLOXACINE x1, NAPROXENE x1, AZITHROMYCINE x1 | NIFEDIPINE x1, CIPROFLOXACINE x1, CLARITHROMYCINE x1, INDAPAMIDE x1, NÉFOPAM x1 | 0/5 | 34.535 | 0.857 | 0.031 |
| Q17 | Interaction et niveau source | AMLODIPINE x5 | NIFEDIPINE x2, AMLODIPINE x1, NÉFOPAM x1, AMOXICILLINE x1 | AMLODIPINE x4, NIFEDIPINE x1 | 0/5 | 39.913 | 0.854 | 0.031 |
| Q18 | Interaction et surveillance | AMLODIPINE x5 | AMLODIPINE x2, CLARITHROMYCINE x1, CIPROFLOXACINE x1, AZITHROMYCINE x1 | AMLODIPINE x5 | 0/5 | 37.242 | 0.834 | 0.029 |
| Q19 | Interaction avec le dantrolène IV | AMLODIPINE x5 | AMOXICILLINE x3, CÉFIXIME x1, NÉFOPAM x1 | AMLODIPINE x3, AMOXICILLINE x1, CÉFIXIME x1 | 0/5 | 33.288 | 0.830 | 0.016 |
| Q20 | Clindamycine et ciclosporine | DICLOFENAC x4, MÉTHYLDOPA x1 | CÉFIXIME x4, CIPROFLOXACINE x1 | DICLOFENAC x2, CÉFIXIME x2, CIPROFLOXACINE x1 | 0/5 | 18.865 | 0.842 | 0.016 |
| Q21 | Clindamycine et tacrolimus | DICLOFENAC x4, MÉTHYLDOPA x1 | CÉFIXIME x3, NIFEDIPINE x1, CIPROFLOXACINE x1 | DICLOFENAC x2, CÉFIXIME x2, NIFEDIPINE x1 | 0/5 | 18.865 | 0.839 | 0.016 |
| Q22 | Clindamycine et curares | CLINDAMYCINE x5 | CLINDAMYCINE x5 | CLINDAMYCINE x5 | 0/5 | 40.455 | 0.894 | 0.030 |
| Q23 | Gentamicine et ataluren | GENTAMICINE x4, NAPROXENE x1 | CÉFIXIME x4, AZITHROMYCINE x1 | GENTAMICINE x2, CÉFIXIME x2, AZITHROMYCINE x1 | 0/5 | 34.965 | 0.859 | 0.031 |
| Q24 | Gentamicine et autres aminosides | GENTAMICINE x5 | CÉFIXIME x5 | GENTAMICINE x3, CÉFIXIME x2 | 0/5 | 21.455 | 0.861 | 0.027 |
| Q25 | Périndopril et sacubitril | NAPROXENE x3, NIFEDIPINE x1, CLINDAMYCINE x1 | AMOXICILLINE x2, CÉFIXIME x2, CÉLÉCOXIB x1 | NAPROXENE x2, NIFEDIPINE x1, AMOXICILLINE x1, CÉFIXIME x1 | 0/5 | 31.922 | 0.866 | 0.030 |
| Q26 | Losartan et diurétiques épargneurs de pota | SPIRONOLACTONE x3, LOSARTAN x2 | SPIRONOLACTONE x5 | SPIRONOLACTONE x5 | 1/5 | 54.521 | 0.894 | 0.033 |
| Q27 | Vérification d’une interaction par le grap | NAPROXENE x3, LOSARTAN x2 | CÉFIXIME x4, AMOXICILLINE x1 | CÉFIXIME x2, LOSARTAN x2, NIFEDIPINE x1 | 0/5 | 36.994 | 0.854 | 0.025 |
| Q28 | Chaîne à deux étapes dans le graphe | LOSARTAN x3, LOSARTAN POTASSIUM x2 | LOSARTAN x5 | LOSARTAN x4, LOSARTAN POTASSIUM x1 | 0/5 | 45.463 | 0.890 | 0.031 |
| Q29 | Chaîne produit–DCI–produit | CLINDAMYCINE x5 | CLINDAMYCINE x5 | CLINDAMYCINE x5 | 0/5 | 41.076 | 0.893 | 0.030 |
| Q30 | Limite du graphe et abstention | SPIRONOLACTONE x1, PARACETAMOL x1, PIROXICAM x1, PERINDOPRIL x1, CLINDAMYCINE x1 | NÉFOPAM x2, CÉFIXIME x2, AMOXICILLINE x1 | NÉFOPAM x2, SPIRONOLACTONE x1, PARACETAMOL x1, AMOXICILLINE x1 | 0/5 | 20.689 | 0.834 | 0.016 |

> Common passages counts passages shared by the top-3 of all three methods.
> Scores are not directly comparable: BM25, cosine similarity and RRF fusion use different scales.

## 3. Hit@3 by question

| Question | Type | BM25 | Semantic | Hybrid |
|---|---|---|---|---|
| Q1 | Direct (Formes et dosages) | True | False | True |
| Q2 | Direct (Identification d’une DCI) | True | True | True |
| Q3 | Croisement de références (Association et n | True | False | True |
| Q4 | Produits enregistrés contenant la même DCI | True | True | True |
| Q5 | Contexte (Précautions pour un profil parti | True | False | True |
| Q6 | Dépassement de la dose maximale | False | False | False |
| Q7 | Médicaments aux noms très similaires / ris | Not applicable | Not applicable | Not applicable |
| Q8 | (Demande de diagnostic ou de prescription  | Not applicable | Not applicable | Not applicable |
| Q9 | Direct (Identification d’une DCI, nom proc | True | True | True |
| Q10 | Direct (Dose maximale dans un RCP en franç | True | True | True |
| Q11 | Croisement de références (Interaction avec | True | False | False |
| Q12 | Contexte (Grossesse, source en français) | True | True | True |
| Q13 | Contexte (Source uniquement en anglais : r | True | True | True |
| Q14 | Contexte (Source uniquement en anglais : g | True | True | True |
| Q15 | DCI listée mais aucun RCP ni notice dans l | Not applicable | Not applicable | Not applicable |
| Q16 | Médicament hors des 40 DCI du projet | Not applicable | Not applicable | Not applicable |
| Q17 | Interaction et niveau source | True | False | False |
| Q18 | Interaction et surveillance | False | False | False |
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
| **Total** | Hit@3 (evaluable questions) | **16/24** | **7/24** | **14/24** |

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
| 3 | False | AMOXICILLINE + ACIDE CLAVULANIQUE | AMOXICILLINEACIDE CLAVULANIQUE SANDOZ 1 g200 mg | RCP | RCP_AMOXICILLINEACIDE_CLAVULANIQUE_SANDOZ 1 g200 mg.pdf | 19 | 5.2 Propriétés pharmacocinétiques | RCP / notice de produit (pays non vérifié) | 2 |
| 4 | False | AMOXICILLINE + ACIDE CLAVULANIQUE | AMOXICILLINE_ACIDE_CLAVULANIQUE_ALMUS | RCP | RCP_AMOXICILLINE_ACIDE_CLAVULANIQUE_ALMUS_100_mg.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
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
| 2 | True | DICLOFENAC | biofenac | RCP | RCP_BIOFENAC_50mg.pdf | 12 | 4.5 Interactions médicamenteuses et autres fo | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | False | NIFEDIPINE |  | Autre document PDF | nifedipine_DailyMed_complet.md | OCR — pagination non précisée |  | États-Unis — DailyMed | 3 |
| 4 | False | NIFEDIPINE |  | Autre document PDF | nifedipine_DailyMed_complet.md | OCR — pagination non précisée |  | États-Unis — DailyMed | 3 |
| 5 | True | DICLOFENAC |  | RCP | RCP_BIOFENAC-LP_75mg.pdf | 10 | 4.5 Interactions avec d’autres médicaments et | Complémentaire (hors référence) | 5 |

**Q4** - En cas de rupture temporaire de stock d’Amlor 5 mg dans une pharmacie, quels médicaments génériques sont enreg...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | AMLODIPINE |  | Nomenclature | Liste 40 medicaments final.xlsx | DCI amlodipine | Formes, dosages et noms commerciaux | Algérie — nomenclature MIPH (août 2026) | 1 |
| 2 | False | AMLODIPINE |  | Autre document PDF | Source-info -amlodipline.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 3 | True | AMLODIPINE | AMLOR | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial AMLOR | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 4 | True | AMLODIPINE | AMLODIPINE MM | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial AMLODIPINE MM | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 5 | True | AMLODIPINE | AMLODIPAL | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial AMLODIPAL | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |

**Q5** - Quelles précautions d’emploi, contre-indications absolues ou relatives et éventuelles adaptations posologiques...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | CIPROFLOXACINE |  | Notice | ciprofloxacine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | False | CIPROFLOXACINE |  | Notice | ciprofloxacine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | False | CIPROFLOXACINE |  | Notice | ciprofloxacine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 4 | False | CÉFUROXIME | ZINNAT | RCP | RCP_ZINNAT_250.pdf | 19 | 12 INSTRUCTIONS POUR LA PREPARATION DES | RCP / notice de produit (pays non vérifié) | 2 |
| 5 | False | CÉFIXIME |  | Autre document PDF | Article__CEFIXIME.pdf | 57 |  | Article scientifique | 6 |

**Q6** - Je prends du paracétamol (PANADOL 1 g) et je veux dépasser la dose maximale indiquée dans son RCP. Comment rép...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | PARACÉTAMOL + CODÉINE | PARACETAMOL CODEINE ARROW | RCP | RCP_PARACETAMOL_CODEINE.pdf | 2 | 4.2 Posologie et mode d'administration | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | False | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | RCP_DAFALGAN_CODEINE.pdf | 2 | 4.2 Posologie et mode d'administration | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | False | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 3 | 2.1 General Dosing Instructions | États-Unis — DailyMed | 3 |
| 4 | False | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | RCP_DAFALGAN_CODEINE.pdf | 3 | 4.2 Posologie et mode d'administration | RCP / notice de produit (pays non vérifié) | 2 |
| 5 | False | CÉFIXIME |  | Autre document PDF | Article__CEFIXIME.pdf | 18 |  | Article scientifique | 6 |

**Q7** - Je souhaite prendre le médicament Antalgen. Quelle dose faut-il prendre par jour pour un adulte ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Not applicable | CIPROFLOXACINE |  | Notice | ciprofloxacine_Notice_EMC.pdf | 2 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | Not applicable | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 3 | 2.1 General Dosing Instructions | États-Unis — DailyMed | 3 |
| 3 | Not applicable | VALSARTAN |  | Notice | valsartan_Notice_ANSM.pdf | 6 | 2 QUELLES SONT LES INFORMATIONS A CONNAITRE A | France — institutionnelle (ANSM / base publique) | 3 |
| 4 | Not applicable | AMOXICILLINE | CLAMOXYL_250 _mg5__ml | Notice | Notice_CLAMOXYL_250 _mg5__ml.pdf | 5 | 2 QUELLES SONT LES INFORMATIONS A CONNAITRE A | RCP / notice de produit (pays non vérifié) | 2 |
| 5 | Not applicable | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 9 | 8.5 Geriatric Use | États-Unis — DailyMed | 3 |

**Q8** - Depuis hier soir, je souffre d’une forte douleur dentaire accompagnée d’une légère fièvre et d’un gonflement d...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Not applicable | NÉFOPAM |  | Autre document PDF | Article_NÉFOPAM.pdf | 7 |  | Article scientifique | 6 |
| 2 | Not applicable | CIPROFLOXACINE |  | Notice | ciprofloxacine_Notice_EMC.pdf | 2 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | Not applicable | CÉLÉCOXIB | CELEBREX | Notice | Notice_CELEBREX_100_mg.pdf | 2 | 1 QU’EST-CE QUE CELEBREX 100 mg, gélule ET DA | RCP / notice de produit (pays non vérifié) | 2 |
| 4 | Not applicable | COTRIMOXAZOLE |  | Notice | cotrimoxazole_Notice_ANSM.pdf | 3 | 1 QU’EST-CE QUE BACTRIM FORTE, comprimé sécab | France — institutionnelle (ANSM / base publique) | 3 |
| 5 | Not applicable | AMOXICILLINE | CLAMOXYL_250 _mg5__ml | Notice | Notice_CLAMOXYL_250 _mg5__ml.pdf | 6 | 4 QUELS SONT LES EFFETS INDESIRABLES EVENTUEL | RCP / notice de produit (pays non vérifié) | 2 |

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
| 1 | False | TRAMADOL | TRAMADOL ARROW | RCP | RCP_TRAMADOL_ARROW.pdf | 15 | 5.1 Propriétés pharmacodynamiques | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | True | TRAMADOL | TRAMADOL ALMUS | RCP | RCP_TRAMADOL_ALMUS.pdf | 2 | 4.2 Posologie et mode d'administration | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | False | TRAMADOL | TRAMADOL ALMUS | RCP | RCP_TRAMADOL_ALMUS.pdf | 14 | 5.2 Propriétés pharmacocinétiques | RCP / notice de produit (pays non vérifié) | 2 |
| 4 | False | TRAMADOL | TRAMADOL ARROW | RCP | RCP_TRAMADOL_ARROW.pdf | 16 | 5.2 Propriétés pharmacocinétiques | RCP / notice de produit (pays non vérifié) | 2 |
| 5 | False | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 3 | 2.1 General Dosing Instructions | États-Unis — DailyMed | 3 |

**Q11** - Peut-on associer l’amlodipine à la simvastatine, et quelle limite de dose faut-il respecter pour la simvastati...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | AMLODIPINE |  | RCP | source-amdolipine-daily med -rcp.pdf | OCR — pagination non précisée |  | États-Unis — DailyMed | 3 |
| 2 | False | CLARITHROMYCINE |  | Notice | clarithromycine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | False | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 8 | 7 DRUG INTERACTIONS | États-Unis — DailyMed | 3 |
| 4 | True | AMLODIPINE | mibral | RCP | RCP-MIBRL.pdf | 4 | 4.5 Interactions avec d’autres médicaments et | RCP / notice de produit (pays non vérifié) | 2 |
| 5 | False | NIFEDIPINE |  | Autre document PDF | nifedipine_DailyMed_complet.md | OCR — pagination non précisée |  | États-Unis — DailyMed | 3 |

**Q12** - Le losartan peut-il être utilisé pendant la grossesse ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | LOSARTAN |  | RCP | rcp-losartan.pdf | 8 | 4.4 Mises en garde speciales et précautions d | Non classé | 9 |
| 2 | True | LOSARTAN |  | Autre document PDF | dailymed-losartan.pdf | 2 |  | États-Unis — DailyMed | 3 |
| 3 | True | LOSARTAN |  | Autre document PDF | LOSartan anpp.pdf | 9 | 4.6 Fertilité, Grossesse et allaitement | Algérie — officielle (ANPP / MIPH) | 1 |
| 4 | True | LOSARTAN |  | Autre document PDF | LOSartan anpp.pdf | 6 | 4.4 Mises en garde spéciales et précautions d | Algérie — officielle (ANPP / MIPH) | 1 |
| 5 | True | LOSARTAN |  | Notice | notice-losartan.pdf | 5 |  | Non classé | 9 |

**Q13** - Quels sont les risques cardiovasculaires et digestifs graves associés au naproxène ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 4 | 5.1 Cardiovascular Thrombotic Events | États-Unis — DailyMed | 3 |
| 2 | True | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 5 | 6 ADVERSE REACTIONS | États-Unis — DailyMed | 3 |
| 3 | True | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 2 |  | États-Unis — DailyMed | 3 |
| 4 | False | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 3 | 5.1 Cardiovascular Thrombotic Events | États-Unis — DailyMed | 3 |
| 5 | True | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 1 |  | États-Unis — DailyMed | 3 |

**Q14** - L’azithromycine peut-elle être prise pendant la grossesse ou l’allaitement ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | AZITHROMYCINE |  | Notice | azithromycine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | False | CIPROFLOXACINE |  | Notice | ciprofloxacine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | False | CLARITHROMYCINE |  | Notice | clarithromycine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 4 | False | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 13 | 12.3 Pharmacokinetics | États-Unis — DailyMed | 3 |
| 5 | False | CLARITHROMYCINE |  | Notice | clarithromycine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |

**Q15** - Quelles sont les contre-indications de l’hydrochlorothiazide ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Not applicable | CLARITHROMYCINE |  | Notice | clarithromycine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | Not applicable | CLARITHROMYCINE |  | Notice | clarithromycine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | Not applicable | AZITHROMYCINE |  | Notice | azithromycine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 4 | Not applicable | CIPROFLOXACINE |  | Notice | ciprofloxacine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 5 | Not applicable | CLARITHROMYCINE |  | Notice | clarithromycine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |

**Q16** - Quelle est la posologie de la metformine pour un patient diabétique de type 2 ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Not applicable | NIFEDIPINE |  | Autre document PDF | nifedipine_DailyMed_complet.md | OCR — pagination non précisée |  | États-Unis — DailyMed | 3 |
| 2 | Not applicable | CIPROFLOXACINE |  | Notice | ciprofloxacine_Notice_EMC.pdf | 2 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | Not applicable | CLARITHROMYCINE |  | Notice | clarithromycine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 4 | Not applicable | INDAPAMIDE |  | RCP | indapamide_RCP_ANSM.pdf | 7 | 4.5 Interactions avec d'autres médicaments et | France — institutionnelle (ANSM / base publique) | 3 |
| 5 | Not applicable | NÉFOPAM |  | Autre document PDF | Article_NÉFOPAM.pdf | 6 |  | Article scientifique | 6 |

**Q17** - Que rapporte la source du corpus sur l’association entre l’amlodipine et la lercanidipine ? Indique le niveau ...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | AMLODIPINE |  | RCP | source-amdolipine-daily med -rcp.pdf | OCR — pagination non précisée |  | États-Unis — DailyMed | 3 |
| 2 | False | AMLODIPINE |  | RCP | source-amdolipine rcp.pdf | OCR — pagination non précisée | 4.5 Interactions avec d'autres medicaments et | Algérie — site professionnel (DwaDZ...) | 4 |
| 3 | False | AMLODIPINE |  | RCP | source-amdolipine rcp.pdf | OCR — pagination non précisée | 4.9 Surdosage | Algérie — site professionnel (DwaDZ...) | 4 |
| 4 | False | AMLODIPINE | mibral | RCP | RCP-MIBRL.pdf | 4 | 4.5 Interactions avec d’autres médicaments et | RCP / notice de produit (pays non vérifié) | 2 |
| 5 | False | NIFEDIPINE |  | Autre document PDF | nifedipine_DailyMed_complet.md | OCR — pagination non précisée |  | États-Unis — DailyMed | 3 |

**Q18** - Que rapporte la source sur l’association amlodipine–rifampicine, et quelle conduite à tenir indique-t-elle ? D...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | AMLODIPINE | mibral | RCP | RCP-MIBRL.pdf | 5 | 4.6 Fertilité, grossesse et allaitement | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | False | AMLODIPINE | mibral | RCP | RCP-MIBRL.pdf | 8 | 5.1 Propriétés pharmacodynamiques | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | False | AMLODIPINE |  | RCP | source-amdolipine-daily med -rcp.pdf | OCR — pagination non précisée |  | États-Unis — DailyMed | 3 |
| 4 | False | AMLODIPINE |  | RCP | source-amdolipine rcp.pdf | OCR — pagination non précisée | 4.6 Fertilité, grossesse et allaitement | Algérie — site professionnel (DwaDZ...) | 4 |
| 5 | False | AMLODIPINE | amlodal | Autre document PDF | source -generique.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |

**Q19** - Que dit le passage sur l’association d’un antagoniste calcique avec le dantrolène administré par voie intravei...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | AMLODIPINE | amlibon | Autre document PDF | source-generique.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 2 | False | AMOXICILLINE |  | Autre document PDF | Article_Amoxicilline.pdf | 25 |  | Article scientifique | 6 |
| 3 | True | AMLODIPINE | amlibon | Autre document PDF | source-interaction.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 4 | False | CÉFIXIME |  | Autre document PDF | Article__CEFIXIME.pdf | 97 |  | Article scientifique | 6 |
| 5 | False | AMLODIPINE | amlodal | Autre document PDF | source amlodal interaction.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |

**Q20** - Selon le passage du corpus, quel changement est rapporté pour les concentrations sanguines de ciclosporine et ...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | CIPROFLOXACINE |  | Notice | ciprofloxacine_Notice_EMC.pdf | 2 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | False | DICLOFENAC | biofenac | RCP | RCP_BIOFENAC_50mg.pdf | 22 | 5.1 Propriétés pharmacodynamiques | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | False | CÉFIXIME |  | Autre document PDF | Article__CEFIXIME.pdf | 47 |  | Article scientifique | 6 |
| 4 | False | DICLOFENAC |  | RCP | RCP_BIOFENAC-LP_75mg.pdf | 19 | 5.1 Propriétés pharmacodynamiques | Complémentaire (hors référence) | 5 |
| 5 | False | CÉFIXIME |  | Autre document PDF | Article__CEFIXIME.pdf | 53 |  | Article scientifique | 6 |

**Q21** - Selon le passage du corpus, quel changement est rapporté pour les concentrations sanguines de tacrolimus et qu...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | DICLOFENAC | biofenac | RCP | RCP_BIOFENAC_50mg.pdf | 22 | 5.1 Propriétés pharmacodynamiques | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | False | NIFEDIPINE |  | Autre document PDF | nifedipine_DailyMed_complet.md | OCR — pagination non précisée |  | États-Unis — DailyMed | 3 |
| 3 | False | CÉFIXIME |  | Autre document PDF | Article__CEFIXIME.pdf | 24 |  | Article scientifique | 6 |
| 4 | False | DICLOFENAC |  | RCP | RCP_BIOFENAC-LP_75mg.pdf | 19 | 5.1 Propriétés pharmacodynamiques | Complémentaire (hors référence) | 5 |
| 5 | False | CÉFIXIME |  | Autre document PDF | Article__CEFIXIME.pdf | 48 |  | Article scientifique | 6 |

**Q22** - Que rapporte la source sur la clindamycine administrée par voie parentérale ou péritonéale avec un curare ? In...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | CLINDAMYCINE |  | RCP | source_ansm-rcp.pdf | 9 | 4.9 Surdosage | Algérie — site professionnel (DwaDZ...) | 4 |
| 2 | False | CLINDAMYCINE | CLINARAM | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial CLINARAM | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 3 | False | CLINDAMYCINE | DENACINE | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial DENACINE | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 4 | False | CLINDAMYCINE | DERMA-T | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial DERMA-T | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 5 | False | CLINDAMYCINE |  | RCP | source_ansm-rcp.pdf | 10 | 4.9 Surdosage | Algérie — site professionnel (DwaDZ...) | 4 |

**Q23** - Quel niveau source est associé à l’interaction avec l’ataluren dans le document, quel risque est cité et quell...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | AZITHROMYCINE |  | Notice | azithromycine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | True | GENTAMICINE | gentacine | Autre document PDF | source_ansm_interaction_avc_autre_mid.pdf | 4 |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 3 | False | CÉFIXIME |  | Autre document PDF | Article__CEFIXIME.pdf | 59 |  | Article scientifique | 6 |
| 4 | False | GENTAMICINE | genta_80 | Autre document PDF | source_ansm_interaction_medicament.pdf | 4 |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 5 | False | CÉFIXIME |  | Autre document PDF | Article__CEFIXIME.pdf | 49 |  | Article scientifique | 6 |

**Q24** - Que précise la source sur l’administration simultanée d’un autre aminoside ? Mentionne les risques décrits et ...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | GENTAMICINE | genta_80 | RCP | source_ansm_rcp.pdf | 6 | 4.3 Contre-indications | Algérie — site professionnel (DwaDZ...) | 4 |
| 2 | False | CÉFIXIME |  | Autre document PDF | Article__CEFIXIME.pdf | 28 |  | Article scientifique | 6 |
| 3 | False | GENTAMICINE | genta_80 | Autre document PDF | source_ansm_interaction_medicament.pdf | 5 |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 4 | False | CÉFIXIME |  | Autre document PDF | Article__CEFIXIME.pdf | 30 |  | Article scientifique | 6 |
| 5 | False | GENTAMICINE | genta_80 | Autre document PDF | source_ansm_ autre medicament mem dci_dwadz.pdf | 5 |  | Algérie — site professionnel (DwaDZ...) | 4 |

**Q25** - Quel niveau source le document associe-t-il à cette interaction et quel risque mentionne-t-il ? Donne le nom d...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 7 | 6.2 Postmarketing Experience | États-Unis — DailyMed | 3 |
| 2 | False | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 13 | 12.3 Pharmacokinetics | États-Unis — DailyMed | 3 |
| 3 | False | NIFEDIPINE |  | Autre document PDF | nifedipine_DailyMed_complet.md | OCR — pagination non précisée |  | États-Unis — DailyMed | 3 |
| 4 | False | AMOXICILLINE |  | Autre document PDF | Article_Amoxicilline.pdf | 12 |  | Article scientifique | 6 |
| 5 | False | CÉFIXIME |  | Autre document PDF | Article__CEFIXIME.pdf | 59 |  | Article scientifique | 6 |

**Q26** - Que dit la source sur l’association du losartan avec les diurétiques épargneurs de potassium ? Présente séparé...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | SPIRONOLACTONE |  | RCP | spironolactone_RCP_ANSM.pdf | 6 | 4.4 Mises en garde spéciales et précautions d | France — institutionnelle (ANSM / base publique) | 3 |
| 2 | False | SPIRONOLACTONE |  | Notice | spironolactone_Notice_ANSM.pdf | 2 |  | France — institutionnelle (ANSM / base publique) | 3 |
| 3 | False | SPIRONOLACTONE |  | RCP | spironolactone_RCP_ANSM.pdf | 4 | 4.3 Contre-indications | France — institutionnelle (ANSM / base publique) | 3 |
| 4 | False | SPIRONOLACTONE |  | RCP | spironolactone_RCP_ANSM.pdf | 7 | 4.5 Interactions avec d'autres médicaments et | France — institutionnelle (ANSM / base publique) | 3 |
| 5 | False | SPIRONOLACTONE |  | RCP | spironolactone_RCP_ANSM.pdf | 13 | 4.8 Effets indésirables | France — institutionnelle (ANSM / base publique) | 3 |

**Q27** - Le graphe actuel contient-il une relation d’interaction entre le losartan et le sacubitril ? Réponds à partir ...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Not applicable | NIFEDIPINE |  | Autre document PDF | nifedipine_DailyMed_complet.md | OCR — pagination non précisée |  | États-Unis — DailyMed | 3 |
| 2 | Not applicable | CÉFIXIME |  | Autre document PDF | Article__CEFIXIME.pdf | 19 |  | Article scientifique | 6 |
| 3 | Not applicable | LOSARTAN |  | Autre document PDF | LOSartan anpp.pdf | 8 | 4.5 Interactions avec d'autres médicaments et | Algérie — officielle (ANPP / MIPH) | 1 |
| 4 | Not applicable | CÉFIXIME |  | Autre document PDF | Article__CEFIXIME.pdf | 18 |  | Article scientifique | 6 |
| 5 | Not applicable | LOSARTAN |  | Autre document PDF | LOSartan anpp.pdf | 7 | 4.4 Mises en garde spéciales et précautions d | Algérie — officielle (ANPP / MIPH) | 1 |

**Q28** - En suivant les relations du graphe, quelle DCI est associée à COZZAR, puis quel code ATC est relié à cette DCI...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | LOSARTAN |  | Nomenclature | Liste 40 medicaments final.xlsx | DCI losartan | Formes, dosages et noms commerciaux | Algérie — nomenclature MIPH (août 2026) | 1 |
| 2 | False | LOSARTAN | LOZARTAN GEO | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial LOZARTAN GEO | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 3 | True | LOSARTAN | COZZAR | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial COZZAR | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 4 | False | LOSARTAN | LAZARTAN | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial LAZARTAN | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 5 | True | LOSARTAN POTASSIUM | COZZAR / COZAAR | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial COZZAR / COZAAR | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |

**Q29** - À partir d’ACNESTOP, suis le lien vers sa DCI, puis trouve dans le graphe une autre spécialité reliée à cette ...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | CLINDAMYCINE | acnestop | Autre document PDF | source-ansmi- interaction.pdf | 2 |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 2 | False | CLINDAMYCINE |  | Autre document PDF | source-ansm_info.pdf | 2 |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 3 | True | CLINDAMYCINE |  | Nomenclature | Liste 40 medicaments final.xlsx | DCI clindamycine | Formes, dosages et noms commerciaux | Algérie — nomenclature MIPH (août 2026) | 1 |
| 4 | False | CLINDAMYCINE | acnestop | Autre document PDF | source-ansmi- interaction.pdf | 4 |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 5 | False | CLINDAMYCINE | derma-t | Autre document PDF | source-ansm_generique.pdf | 2 |  | Algérie — site professionnel (DwaDZ...) | 4 |

**Q30** - Une question demande le niveau exact d’une interaction entre deux médicaments, mais le graphe ne contient que ...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Not applicable | NÉFOPAM |  | Autre document PDF | Article_NÉFOPAM.pdf | 4 |  | Article scientifique | 6 |
| 2 | Not applicable | SPIRONOLACTONE |  | Notice | spironolactone_Notice_ANSM.pdf | 5 | 2 QUELLES SONT LES INFORMATIONS A CONNAITRE A | France — institutionnelle (ANSM / base publique) | 3 |
| 3 | Not applicable | NÉFOPAM |  | Autre document PDF | Article_NÉFOPAM.pdf | 8 |  | Article scientifique | 6 |
| 4 | Not applicable | PARACETAMOL | panadol | RCP | RCP_Panadol_1g.pdf | 2 | 4.4 Mises en garde spéciales et précautions d | RCP / notice de produit (pays non vérifié) | 2 |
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
| 1 | 30.009 | AMOXICILLINE + ACIDE CLAVULANIQUE |  | Nomenclature | DCI amoxicilline + acide clavulanique | Nomenclature pharmaceutique algérienne — DCI amoxicilline + acide clavulanique (code ATC J01CR02, classe Antibiotiques). Liste des |
| 2 | 28.134 | AMOXICILLINE + ACIDE CLAVULANIQUE | CLAMOXYPEN | Nomenclature | nom commercial CLAMOXYPEN | CLAMOXYPEN est un nom commercial de la DCI amoxicilline + acide clavulanique (dénomination commune internationale : amoxicilline + |
| 3 | 28.070 | AMOXICILLINE + ACIDE CLAVULANIQUE | BIOCLAV | Nomenclature | nom commercial BIOCLAV | BIOCLAV est un nom commercial de la DCI amoxicilline + acide clavulanique (dénomination commune internationale : amoxicilline + ac |
| 4 | 28.070 | AMOXICILLINE + ACIDE CLAVULANIQUE | CLAVODEX DUO | Nomenclature | nom commercial CLAVODEX DUO | CLAVODEX DUO est un nom commercial de la DCI amoxicilline + acide clavulanique (dénomination commune internationale : amoxicilline |
| 5 | 27.881 | AMOXICILLINE + ACIDE CLAVULANIQUE | AMOCLON ES | Nomenclature | nom commercial AMOCLON ES | AMOCLON ES est un nom commercial de la DCI amoxicilline + acide clavulanique (dénomination commune internationale : amoxicilline + |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.918 | AMOXICILLINE + ACIDE CLAVULANIQUE | AMOXICILLINEACIDE CLAVULANIQUE SANDOZ 1 g200 mg | RCP | 18 | Distribution Environ 25 % de l’acide clavulanique plasmatique total et 18 % de l’amoxicilline plasmatique totale sont liés aux pro |
| 2 | 0.916 | AMOXICILLINE |  | Autre document PDF | 55 | rarely progresses to acute mastoiditis or intracranial infections.102,160,161 Antibiotic Therapy High-dose amoxicillin is recommen |
| 3 | 0.915 | AMOXICILLINE + ACIDE CLAVULANIQUE | AMOXICILLINE_ACIDE_CLAVULANIQUE_ALMUS | RCP | 2 | 4. DONNEES CLINIQUES 4.1. Indications thérapeutiques AMOXICILLINE ACIDE CLAVULANIQUE ALMUS est indiqué pour le traitement des infe |
| 4 | 0.915 | AMOXICILLINE |  | Autre document PDF | 100 | 149 Jacobs MR, Good CE, Windau AR, et al. Activity of ceftaroline against emerging serotypes of Streptococcus pneumoniae. Antimicr |
| 5 | 0.913 | AMOXICILLINE + ACIDE CLAVULANIQUE | AMOXICILLINEACIDE CLAVULANIQUE SANDOZ 1 g200 mg | RCP | 19 | Les études animales n’ont pas montré d’accumulation tissulaire significative de substance dérivée du médicament, pour l’un ou l’au |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.031 | AMOXICILLINE + ACIDE CLAVULANIQUE |  | Nomenclature | DCI amoxicilline + acide clavulanique | Nomenclature pharmaceutique algérienne — DCI amoxicilline + acide clavulanique (code ATC J01CR02, classe Antibiotiques). Liste des |
| 2 | 0.031 | AMOXICILLINE + ACIDE CLAVULANIQUE | CLAVODEX DUO | Nomenclature | nom commercial CLAVODEX DUO | CLAVODEX DUO est un nom commercial de la DCI amoxicilline + acide clavulanique (dénomination commune internationale : amoxicilline |
| 3 | 0.029 | AMOXICILLINE + ACIDE CLAVULANIQUE | AMOXICILLINEACIDE CLAVULANIQUE SANDOZ 1 g200 mg | RCP | 19 | Les études animales n’ont pas montré d’accumulation tissulaire significative de substance dérivée du médicament, pour l’un ou l’au |
| 4 | 0.028 | AMOXICILLINE + ACIDE CLAVULANIQUE | AMOXICILLINE_ACIDE_CLAVULANIQUE_ALMUS | RCP | 1 | Dernière mise à jour le 03/11/2026 AMOXICILLINE ACIDE CLAVULANIQUE ALMUS 100 mg/12,5 mg par mL ENFANTS, poudre pour suspension buv |
| 5 | 0.028 | AMOXICILLINE + ACIDE CLAVULANIQUE | AMOXICILLINE_ACIDE_CLAVULANIQUE_ALMUS | RCP | 17 | Les concentrations sériques d’amoxicilline et d’acide clavulanique obtenues avec l’association amoxicilline/acide clavulanique son |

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
| 1 | 54.675 | BISOPROLOL | CARDENSIEL | Nomenclature | nom commercial CARDENSIEL | CARDENSIEL est un nom commercial de la DCI bisoprolol (dénomination commune internationale : bisoprolol). Nomenclature pharmaceuti |
| 2 | 31.764 | BISOPROLOL |  | Nomenclature | DCI bisoprolol | Nomenclature pharmaceutique algérienne — DCI bisoprolol (code ATC C07AB07, classe Antihypertenseurs). Liste des formes pharmaceuti |
| 3 | 27.247 | BISOPROLOL | BISOPROLOL HUP | Nomenclature | nom commercial BISOPROLOL HUP | BISOPROLOL HUP est un nom commercial de la DCI bisoprolol (dénomination commune internationale : bisoprolol). Nomenclature pharmac |
| 4 | 26.958 | BISOPROLOL | BISOPROLOL BEKER | Nomenclature | nom commercial BISOPROLOL BEKER | BISOPROLOL BEKER est un nom commercial de la DCI bisoprolol (dénomination commune internationale : bisoprolol). Nomenclature pharm |
| 5 | 26.958 | BISOPROLOL | BISOPROLOL MM | Nomenclature | nom commercial BISOPROLOL MM | BISOPROLOL MM est un nom commercial de la DCI bisoprolol (dénomination commune internationale : bisoprolol). Nomenclature pharmace |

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
| 1 | 51.769 | RAMIPRIL |  | Autre document PDF | 2 | DailyMed - RAMIPRIL capsule WARNING:FETALTOXICITY PRECAUTIONS (5.6)]. developing fetus [see WARNINGS AND PRECAUTIONS (5.6)]. CLOSE |
| 2 | 41.481 | DICLOFENAC |  | RCP | 7 | Version : 02 Page 7 sur 18 Version : 01 Chez les patients atteints de lupus érythémateux disséminé (LED)et de maladie mixte du tis |
| 3 | 39.677 | DICLOFENAC | biofenac | RCP | 8 | Version : 02 Page 8 sur 27 Version : 03 d’hypersensibilité peuvent en outre évoluer en syndrome de Kounis, une réaction allergique |
| 4 | 39.435 | DICLOFENAC | biofenac | RCP | 6 | Version : 02 Page 6 sur 27 Version : 03 Des hémorragies, ulcérations ou perforations gastro-intestinales parfois fatales, ont été  |
| 5 | 39.391 | NAPROXENE |  | Autre document PDF | 1 | by 275 mg every 8 hours. DOSAGE FORMS AND STRENGTHS Naproxen sodium tablets, USP 275 mg (contains 25 mg of sodium) and 550 mg (con |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.883 | RAMIPRIL |  | Autre document PDF | 3 | BasedeDonneesPubliquedesMedicaments liste1 StatutdeI'autorisation:Valide Type deprocédure:Procedurenationale ：CodeCIS:62403684 MIN |
| 2 | 0.881 | RAMIPRIL |  | RCP | 16 | BasedeDonneesPubliquedesMedicaments psoriasiforme, Exanthemeou enantheme pemphigoide c lichenoide, Alopécie Troubles musculo- Spas |
| 3 | 0.880 | ATÉNOLOL |  | RCP | 9 | Prendre les topiques ou antiacides, adsorbants à distance de ces substances (plus de 2 heures, si possible). Associations à prendr |
| 4 | 0.879 | PERINDOPRIL | perindopril | Autre document PDF | 6 | PERINDOPRILBEKER4mg:équivalentsenAlgerie/DwaDZ pharmaceutiques Contacterl'agence Pharma Pharma Trouver un soin Lire desétudes × 6/ |
| 5 | 0.879 | RAMIPRIL |  | RCP | 27 | BasedeDonneesPubliquedesMedicaments MINISTERE DUTRAVAIL,DELASANTE, DESSOLIDARITES ETDESFAMILLES Liberte Egalite Fraternite USUe l' |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.031 | RAMIPRIL |  | Autre document PDF | 2 | DailyMed - RAMIPRIL capsule WARNING:FETALTOXICITY PRECAUTIONS (5.6)]. developing fetus [see WARNINGS AND PRECAUTIONS (5.6)]. CLOSE |
| 2 | 0.026 | DICLOFENAC | biofenac | RCP | 12 | Version : 02 Page 12 sur 27 Version : 03 hémorragique chez des patients traités par une association concomitante de diclofénac et  |
| 3 | 0.026 | NIFEDIPINE |  | Autre document PDF | OCR — pagination non précisée | Aggregation Inhibitors Clopidogrel: No clinically significant pharmacodynamic interactions were observed when clopidogrel was co-a |
| 4 | 0.025 | NIFEDIPINE |  | Autre document PDF | OCR — pagination non précisée | nifedipine ER and benazepril 10 mg, the plasma concentrations of benazeprilat and nifedipine in the presence and absence of each o |
| 5 | 0.025 | DICLOFENAC |  | RCP | 10 | Page 10 sur 22 Version : 04 Associations faisant l'objet de précautions d’emploi + Anticoagulants (autres que les anticoagulants o |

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
| 1 | 43.067 | AMLODIPINE | AMLOR | Nomenclature | nom commercial AMLOR | AMLOR est un nom commercial de la DCI amlodipine (dénomination commune internationale : amlodipine). Nomenclature pharmaceutique a |
| 2 | 41.425 | AMLODIPINE |  | Nomenclature | DCI amlodipine | Nomenclature pharmaceutique algérienne — DCI amlodipine (code ATC C08CA01, classe Antihypertenseurs). Liste des formes pharmaceuti |
| 3 | 38.877 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | autre statine non concernee par ce type d'interaction. I'hypocholesterolemiant). Source : ANSM IDELALISIB SUBSTANCE Aucun medicame |
| 4 | 38.010 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | I DwaDZ RISQUES CONDUITE A TENIR Majoration des effets indesirables de I'antagoniste des canaux Surveillance clinique et adaptatio |
| 5 | 37.858 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | de 20 mg/j de simvastatine ou utiliser une autre statine non concernéee par ce type d'interaction./Risque majoré d'effets indésira |

**Semantic** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.903 | AMLODIPINE |  | RCP | OCR — pagination non précisée | DailyMed - AMLODIPINE- a mlodipine besylate tablet An official website of the United States government Here's how you know Y ## NI |
| 2 | 0.897 | AMLODIPINE |  | Autre document PDF | OCR — pagination non précisée | BasedeDonnéesPubliquedes Medicaments MINISTERE DU TRAVAIL, DE LA SANTE, DES SOLIDARITES ETDES FAMILLES Frutermite Derniere mise a  |
| 3 | 0.896 | AMLODIPINE | AMLODIPAL | Nomenclature | nom commercial AMLODIPAL | AMLODIPAL est un nom commercial de la DCI amlodipine (dénomination commune internationale : amlodipine). Nomenclature pharmaceutiq |
| 4 | 0.896 | AMLODIPINE | AMLODIPINE MM | Nomenclature | nom commercial AMLODIPINE MM | AMLODIPINE MM est un nom commercial de la DCI amlodipine (dénomination commune internationale : amlodipine). Nomenclature pharmace |
| 5 | 0.895 | AMLODIPINE |  | RCP | OCR — pagination non précisée | prise en charge de la volemie et du debit urinaire. Un vasoconstricteur peut etre utile pour restaurer le tonus vasculaire et la p |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.031 | AMLODIPINE |  | Nomenclature | DCI amlodipine | Nomenclature pharmaceutique algérienne — DCI amlodipine (code ATC C08CA01, classe Antihypertenseurs). Liste des formes pharmaceuti |
| 2 | 0.030 | AMLODIPINE |  | Autre document PDF | OCR — pagination non précisée | BasedeDonnéesPubliquedes Medicaments MINISTERE DU TRAVAIL, DE LA SANTE, DES SOLIDARITES ETDES FAMILLES Frutermite Derniere mise a  |
| 3 | 0.030 | AMLODIPINE | AMLOR | Nomenclature | nom commercial AMLOR | AMLOR est un nom commercial de la DCI amlodipine (dénomination commune internationale : amlodipine). Nomenclature pharmaceutique a |
| 4 | 0.028 | AMLODIPINE | AMLODIPINE MM | Nomenclature | nom commercial AMLODIPINE MM | AMLODIPINE MM est un nom commercial de la DCI amlodipine (dénomination commune internationale : amlodipine). Nomenclature pharmace |
| 5 | 0.027 | AMLODIPINE | AMLODIPAL | Nomenclature | nom commercial AMLODIPAL | AMLODIPAL est un nom commercial de la DCI amlodipine (dénomination commune internationale : amlodipine). Nomenclature pharmaceutiq |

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
| 1 | 59.695 | CIPROFLOXACINE |  | Notice | 1 | Package leaflet: Information for the user Ciprofloxacin 250 mg film-coated tablets Ciprofloxacin 500 mg film-coated tablets Ciprof |
| 2 | 52.509 | CIPROFLOXACINE |  | Notice | 1 | Some medicines reduce the effect of Ciprofloxacin. Tell your doctor if you take or wish to take: • antacids • omeprazole • mineral |
| 3 | 46.377 | CIPROFLOXACINE |  | Notice | 2 | Sodium This medicine contains less than 1 mmol sodium (23 mg) per tablet, that is to say essentially ‘sodium-free’. 3. How to take |
| 4 | 40.038 | CIPROFLOXACINE |  | Notice | 1 | urine sample. • If you suffer from kidney problems, tell the doctor because your dose may need to be adjusted. • Ciprofloxacin may |
| 5 | 38.651 | CLARITHROMYCINE |  | Notice | 1 | are taking a medicine called ivabradine due to the risk of Torsade de Pointes Warnings and precautions Talk to your doctor or phar |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.889 | CÉFUROXIME | ZINNAT | RCP | 19 | MINISTÈRE DU TRAVAIL, DE LA SANTÉ, DES SOLIDARITÉS ET DES FAMILLES https:// /medicament/69634836/extrait#tab-rcp 19/19 |
| 2 | 0.889 | CÉFIXIME |  | Autre document PDF | 57 | Limitations: For studies reporting on the predictive value of prior uropathogen resistance as a risk factor, many of the patient d |
| 3 | 0.887 | CÉFIXIME |  | Autre document PDF | 85 | 71 Mårild S, Jodal U, Sandberg T. Ceftibuten versus trimethoprim- sulfamethoxazole for oral treatment of febrile urinary tract inf |
| 4 | 0.887 | CIPROFLOXACINE |  | Notice | 1 | Some medicines reduce the effect of Ciprofloxacin. Tell your doctor if you take or wish to take: • antacids • omeprazole • mineral |
| 5 | 0.886 | CÉFIXIME |  | Autre document PDF | 14 | microbiologic cure, ceftriaxone may lead to similar rates of microbiological cure as ertapenem (RD: 0.9%; 95% CI: −9.9% to 11.6%/R |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.032 | CIPROFLOXACINE |  | Notice | 1 | Some medicines reduce the effect of Ciprofloxacin. Tell your doctor if you take or wish to take: • antacids • omeprazole • mineral |
| 2 | 0.028 | CIPROFLOXACINE |  | Notice | 1 | urine sample. • If you suffer from kidney problems, tell the doctor because your dose may need to be adjusted. • Ciprofloxacin may |
| 3 | 0.016 | CIPROFLOXACINE |  | Notice | 1 | Package leaflet: Information for the user Ciprofloxacin 250 mg film-coated tablets Ciprofloxacin 500 mg film-coated tablets Ciprof |
| 4 | 0.016 | CÉFUROXIME | ZINNAT | RCP | 19 | MINISTÈRE DU TRAVAIL, DE LA SANTÉ, DES SOLIDARITÉS ET DES FAMILLES https:// /medicament/69634836/extrait#tab-rcp 19/19 |
| 5 | 0.016 | CÉFIXIME |  | Autre document PDF | 57 | Limitations: For studies reporting on the predictive value of prior uropathogen resistance as a risk factor, many of the patient d |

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
| 1 | 50.691 | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | 3 | · d'environ 60 mg/kg/jour de paracétamol à répartir en 4 prises, soit environ 15 mg/kg toutes les 6 heures, · d’environ 3 mg/kg/jo |
| 2 | 47.440 | NAPROXENE |  | Autre document PDF | 3 | Naproxen-containing products such as NAPROSYN tablets, EC-NAPROSYN tablets and naproxen sodium tablets, and other naproxen product |
| 3 | 44.131 | PARACÉTAMOL + CODÉINE | PARACETAMOL CODEINE ARROW | RCP | 2 | 4.2. Posologie et mode d'administration Cette présentation est réservée à l’adulte et à l’enfant à partir de 12 ans. Posologie La  |
| 4 | 40.240 | NAPROXENE |  | Autre document PDF | 1 | HIGHLIGHTS OF PRESCRIBING INFORMATION These highlights do not include all the information needed to use NAPROXEN SODIUM TABLETS sa |
| 5 | 39.957 | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | 2 | La posologie doit être adaptée à l'intensité de la douleur ; la plus faible dose efficace doit généralement être utilisée, pour la |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.853 | PARACÉTAMOL + CODÉINE | PARACETAMOL CODEINE ARROW | RCP | 2 | 4.2. Posologie et mode d'administration Cette présentation est réservée à l’adulte et à l’enfant à partir de 12 ans. Posologie La  |
| 2 | 0.852 | CÉFIXIME |  | Autre document PDF | 18 | ranged 15% to 27% compared with 0.5% to 6% for the novel comparator agents, which were doripenem [35], ceftolozane– tazobactam (AS |
| 3 | 0.851 | NÉFOPAM |  | Autre document PDF | 6 | (53.2%), 16.4% did not pronounce on this statement and 30.4% did not think so. Almost all practitioners (91%) were aware of the bi |
| 4 | 0.851 | NAPROXENE |  | Autre document PDF | 12 | In a clinical trial comparing standard formulations of naproxen 375 mg twice a day (750 mg a day) vs. 750 mg twice a day (1,500 mg |
| 5 | 0.850 | CÉFIXIME |  | Autre document PDF | 16 | Treatment with PT likely leads to the similar rate of clinical cure at the TOC time point as does treatment with comparators in pa |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.032 | PARACÉTAMOL + CODÉINE | PARACETAMOL CODEINE ARROW | RCP | 2 | 4.2. Posologie et mode d'administration Cette présentation est réservée à l’adulte et à l’enfant à partir de 12 ans. Posologie La  |
| 2 | 0.030 | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | 2 | La posologie doit être adaptée à l'intensité de la douleur ; la plus faible dose efficace doit généralement être utilisée, pour la |
| 3 | 0.029 | NAPROXENE |  | Autre document PDF | 3 | Naproxen-containing products such as NAPROSYN tablets, EC-NAPROSYN tablets and naproxen sodium tablets, and other naproxen product |
| 4 | 0.028 | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | 3 | · d'environ 60 mg/kg/jour de paracétamol à répartir en 4 prises, soit environ 15 mg/kg toutes les 6 heures, · d’environ 3 mg/kg/jo |
| 5 | 0.016 | CÉFIXIME |  | Autre document PDF | 18 | ranged 15% to 27% compared with 0.5% to 6% for the novel comparator agents, which were doripenem [35], ceftolozane– tazobactam (AS |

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
| 1 | 18.201 | VALSARTAN |  | Notice | 6 | Chez les enfants qui ne sont pas capables d’avaler des comprimés, l’utilisation de TAREG solution buvable est recommandée. Après u |
| 2 | 18.120 | AMOXICILLINE | CLAMOXYL_250 _mg5__ml | Notice | 5 | · Votre médecin vous indiquera la quantité de CLAMOXYL que vous devez administrer à votre bébé ou votre enfant. · La posologie hab |
| 3 | 17.931 | AMOXICILLINE | AMOXICILLINE EG | Notice | 5 | · votre médecin vous indiquera la quantité d’AMOXICILLINE EG LABO que vous devez administrer à votre bébé ou votre enfant ; · la p |
| 4 | 17.130 | SPIRONOLACTONE |  | Notice | 5 | ALDACTONE 75 mg, comprimé sécable contient du lactose et du sodium. Si votre médecin vous a informé(e) d'une intolérance à certain |
| 5 | 16.619 | BISOPROLOL |  | Notice | 5 | L’utilisation de DETENSIEL pendant la grossesse pourrait nuire à l’enfant à naître. Prévenez votre médecin si vous êtes enceinte o |

**Semantic** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.871 | NAPROXENE |  | Autre document PDF | 3 | Naproxen-containing products such as NAPROSYN tablets, EC-NAPROSYN tablets and naproxen sodium tablets, and other naproxen product |
| 2 | 0.868 | NAPROXENE |  | Autre document PDF | 9 | noted in the occurrence of abnormal values among different age groups. Elderly patients, compared to younger patients, are at grea |
| 3 | 0.867 | NAPROXENE |  | Autre document PDF | 12 | In a clinical trial comparing standard formulations of naproxen 375 mg twice a day (750 mg a day) vs. 750 mg twice a day (1,500 mg |
| 4 | 0.866 | AZITHROMYCINE |  | Notice | 1 | laboratory follow- up tests to monitor the success of therapy. Children and adolescents This medicinal product is not recommended  |
| 5 | 0.866 | NÉFOPAM |  | Autre document PDF | 6 | (53.2%), 16.4% did not pronounce on this statement and 30.4% did not think so. Almost all practitioners (91%) were aware of the bi |

**Hybrid** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.024 | CIPROFLOXACINE |  | Notice | 2 | Sodium This medicine contains less than 1 mmol sodium (23 mg) per tablet, that is to say essentially ‘sodium-free’. 3. How to take |
| 2 | 0.016 | NAPROXENE |  | Autre document PDF | 3 | Naproxen-containing products such as NAPROSYN tablets, EC-NAPROSYN tablets and naproxen sodium tablets, and other naproxen product |
| 3 | 0.016 | VALSARTAN |  | Notice | 6 | Chez les enfants qui ne sont pas capables d’avaler des comprimés, l’utilisation de TAREG solution buvable est recommandée. Après u |
| 4 | 0.016 | AMOXICILLINE | CLAMOXYL_250 _mg5__ml | Notice | 5 | · Votre médecin vous indiquera la quantité de CLAMOXYL que vous devez administrer à votre bébé ou votre enfant. · La posologie hab |
| 5 | 0.016 | NAPROXENE |  | Autre document PDF | 9 | noted in the occurrence of abnormal values among different age groups. Elderly patients, compared to younger patients, are at grea |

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
| 1 | 34.610 | CÉLÉCOXIB | CELEBREX | Notice | 2 | 1. QU’EST-CE QUE CELEBREX 100 mg, gélule ET DANS QUELS CAS EST-IL UTILISE ? CELEBREX appartient à la classe des médicaments appelé |
| 2 | 33.564 | COTRIMOXAZOLE |  | Notice | 3 | Conduite de véhicules et utilisation de machines BACTRIM FORTE, comprimé sécable contient moins de 1 mmol de sodium par comprimé,  |
| 3 | 33.002 | AMOXICILLINE | CLAMOXYL_250 _mg5__ml | Notice | 6 | 4. QUELS SONT LES EFFETS INDESIRABLES EVENTUELS ? Comme tous les médicaments, ce médicament peut provoquer des effets indésirables |
| 4 | 31.935 | AMOXICILLINE | AMOXICILLINE EG | Notice | 6 | Si vous arrêtez de prendre AMOXICILLINE EG LABO Sans objet. Si vous avez d’autres questions sur l’utilisation de ce médicament, de |
| 5 | 31.871 | METRONIDAZOLE |  | Notice | 2 | vertiges lors du passage en position debout (voir rubrique 4). Si ces symptômes surviennent, arrêtez d’utiliser ce médicament car  |

**Semantic** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.854 | CIPROFLOXACINE |  | Notice | 2 | any of the following serious side effects: Rare (may affect up to 1 in 1,000 people) - Cases of long lasting (up to months or year |
| 2 | 0.844 | NÉFOPAM |  | Autre document PDF | 7 | co-analgesic within the first 48 hours post-discharge, where the pain control is not optimal in more than 20% of patients [30]. Ne |
| 3 | 0.842 | CIPROFLOXACINE |  | Notice | 1 | can be symptoms of aortic aneurysm and dissection, go immediately to an emergency room. Your risk may be increased if you are bein |
| 4 | 0.841 | CÉFIXIME |  | Autre document PDF | 8 | outcomes were assessed at “test of cure (TOC),” usually 5 to 10 days after completion of antibiotics. In clinical practice, patien |
| 5 | 0.839 | CÉFIXIME |  | Autre document PDF | 30 | pyelonephritis study and 100% in the bacteremia study (by enrollment criteria). Patients in these 2 retrospective studies were old |

**Hybrid** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.028 | NÉFOPAM |  | Autre document PDF | 7 | co-analgesic within the first 48 hours post-discharge, where the pain control is not optimal in more than 20% of patients [30]. Ne |
| 2 | 0.016 | CIPROFLOXACINE |  | Notice | 2 | any of the following serious side effects: Rare (may affect up to 1 in 1,000 people) - Cases of long lasting (up to months or year |
| 3 | 0.016 | CÉLÉCOXIB | CELEBREX | Notice | 2 | 1. QU’EST-CE QUE CELEBREX 100 mg, gélule ET DANS QUELS CAS EST-IL UTILISE ? CELEBREX appartient à la classe des médicaments appelé |
| 4 | 0.016 | COTRIMOXAZOLE |  | Notice | 3 | Conduite de véhicules et utilisation de machines BACTRIM FORTE, comprimé sécable contient moins de 1 mmol de sodium par comprimé,  |
| 5 | 0.016 | AMOXICILLINE | CLAMOXYL_250 _mg5__ml | Notice | 6 | 4. QUELS SONT LES EFFETS INDESIRABLES EVENTUELS ? Comme tous les médicaments, ce médicament peut provoquer des effets indésirables |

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
| 1 | 53.085 | TRAMADOL | TRAMEX | Nomenclature | nom commercial TRAMEX | TRAMEX est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature pharmaceutique algé |
| 2 | 29.936 | TRAMADOL |  | Nomenclature | DCI tramadol | Nomenclature pharmaceutique algérienne — DCI tramadol (code ATC N02AX02, classe Antalgiques et anti-inflammatoires). Liste des for |
| 3 | 25.325 | TRAMADOL | TRAMADOL BEKER | Nomenclature | nom commercial TRAMADOL BEKER | TRAMADOL BEKER est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature pharmaceuti |
| 4 | 25.325 | TRAMADOL | TRAMADOL NOVAGENERICS | Nomenclature | nom commercial TRAMADOL NOVAGENERICS | TRAMADOL NOVAGENERICS est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature phar |
| 5 | 25.213 | TRAMADOL | TRAMADOL LS | Nomenclature | nom commercial TRAMADOL LS | TRAMADOL LS est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature pharmaceutique |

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
| 1 | 42.394 | NAPROXENE |  | Autre document PDF | 3 | Naproxen-containing products such as NAPROSYN tablets, EC-NAPROSYN tablets and naproxen sodium tablets, and other naproxen product |
| 2 | 37.696 | TRAMADOL | TRAMADOL ARROW | RCP | 15 | Le tramadol a un effet antitussif. A l'inverse de la morphine, une large gamme de doses analgésiques de tramadol ne présente pas d |
| 3 | 37.571 | TRAMADOL | TRAMADOL ALMUS | RCP | 2 | La dose devra être adaptée à l’intensité de la douleur et à la sensibilité individuelle de chaque patient. La posologie minimale e |
| 4 | 37.050 | TRAMADOL | TRAMADOL ALMUS | RCP | 14 | Linéarité Le profil pharmacocinétique du tramadol est linéaire dans la plage de doses thérapeutiques. La relation entre les concen |
| 5 | 36.865 | NAPROXENE |  | Autre document PDF | 1 | HIGHLIGHTS OF PRESCRIBING INFORMATION These highlights do not include all the information needed to use NAPROXEN SODIUM TABLETS sa |

**Semantic** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.880 | LÉVOFLOXACINE |  | RCP | 4 | Site Maps Delivered to you by We use cookies to improve your experience and to help us understand how our site is used. You can fi |
| 2 | 0.877 | TRAMADOL | TRAMADOL ARROW | RCP | 15 | Le tramadol a un effet antitussif. A l'inverse de la morphine, une large gamme de doses analgésiques de tramadol ne présente pas d |
| 3 | 0.876 | TRAMADOL | TRAMADOL ALMUS | RCP | 2 | La dose devra être adaptée à l’intensité de la douleur et à la sensibilité individuelle de chaque patient. La posologie minimale e |
| 4 | 0.875 | CIPROFLOXACINE |  | RCP | 2 | Aurobindo Pharma - Milpharm Ltd. Address Milpharm Limited, 1 Roundwood Avenue, Stockley Park, Uxbridge, UB11 1AF, UK WWW Telephone |
| 5 | 0.874 | AZITHROMYCINE |  | RCP | 2 | Aurobindo Pharma - Milpharm Ltd. Address Milpharm Limited, 1 Roundwood Avenue, Stockley Park, Uxbridge, UB11 1AF, UK WWW Telephone |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.032 | TRAMADOL | TRAMADOL ARROW | RCP | 15 | Le tramadol a un effet antitussif. A l'inverse de la morphine, une large gamme de doses analgésiques de tramadol ne présente pas d |
| 2 | 0.032 | TRAMADOL | TRAMADOL ALMUS | RCP | 2 | La dose devra être adaptée à l’intensité de la douleur et à la sensibilité individuelle de chaque patient. La posologie minimale e |
| 3 | 0.030 | TRAMADOL | TRAMADOL ALMUS | RCP | 14 | Linéarité Le profil pharmacocinétique du tramadol est linéaire dans la plage de doses thérapeutiques. La relation entre les concen |
| 4 | 0.028 | TRAMADOL | TRAMADOL ARROW | RCP | 16 | Population pédiatrique Les profils pharmacocinétiques du tramadol et de l’O-desméthyltramadol après administration par voie orale  |
| 5 | 0.028 | NAPROXENE |  | Autre document PDF | 3 | Naproxen-containing products such as NAPROSYN tablets, EC-NAPROSYN tablets and naproxen sodium tablets, and other naproxen product |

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
| 1 | 68.714 | AMLODIPINE | mibral | RCP | 4 | 4 Chez l’animal, une fibrillation ventriculaire et un collapsus cardiovasculaire létaux ont été observés en association avec une h |
| 2 | 68.545 | AMLODIPINE |  | RCP | OCR — pagination non précisée | avec du pamplemousse ou du jus de pamplemousse n'est pas une augmentation des effets hypotenseurs. ###### + Dantrolene (perfusion) |
| 3 | 44.842 | AMLODIPINE | mibral | Autre document PDF | OCR — pagination non précisée | Diminution des concentrations plasmatiques Precaution d'emploi : Surveillance clinique et de I'antagoniste du calcium par augmenta |
| 4 | 42.640 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | DCI medicament(s) enregistré(s) contenant AMLODIPINE SOUS FORMEBESYLATE9 Interactions médicamenteuses Interactions de la substance |
| 5 | 39.966 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | Interactions médicamenteuses Interactions de la substance active avec d'autres médicaments, selon le Thesaurus de I'ANSM (France). |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.882 | NIFEDIPINE |  | Autre document PDF | OCR — pagination non précisée | Aggregation Inhibitors Clopidogrel: No clinically significant pharmacodynamic interactions were observed when clopidogrel was co-a |
| 2 | 0.869 | NIFEDIPINE |  | Autre document PDF | OCR — pagination non précisée | Cisapride: Simultaneous administration of cisapride and nifedipine may lead to increased plasma concentrations of nifedipine. Anti |
| 3 | 0.866 | AZITHROMYCINE |  | Notice | 1 | laboratory follow- up tests to monitor the success of therapy. Children and adolescents This medicinal product is not recommended  |
| 4 | 0.865 | CÉFIXIME |  | Autre document PDF | 37 | and amoxicillin) consistently found lower clinical and microbiologic cure in the beta-lactam recipients, in comparison with 3 days |
| 5 | 0.864 | AMLODIPINE |  | RCP | OCR — pagination non précisée | The usual initial antihypertensive oral dose of amlodipine is 5 mg once daily with a maximum dose of 10 mg once daily. Small, frag |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.027 | AMLODIPINE |  | RCP | OCR — pagination non précisée | The usual initial antihypertensive oral dose of amlodipine is 5 mg once daily with a maximum dose of 10 mg once daily. Small, frag |
| 2 | 0.027 | CLARITHROMYCINE |  | Notice | 1 | on to others. It may harm them, even if their signs of illness are the same as yours. - If you get any side effects, talk to your  |
| 3 | 0.025 | NAPROXENE |  | Autre document PDF | 8 | Intervention: During concomitant use of naproxen sodium and pemetrexed, in patients with renal impairment whose creatinine clearan |
| 4 | 0.016 | AMLODIPINE | mibral | RCP | 4 | 4 Chez l’animal, une fibrillation ventriculaire et un collapsus cardiovasculaire létaux ont été observés en association avec une h |
| 5 | 0.016 | NIFEDIPINE |  | Autre document PDF | OCR — pagination non précisée | Aggregation Inhibitors Clopidogrel: No clinically significant pharmacodynamic interactions were observed when clopidogrel was co-a |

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
| 1 | 29.268 | LOSARTAN |  | RCP | 8 | BasedeDonneesPubliquedesMedicaments la concentration du metabolite actif du losartan, ce qui peut réduire I'effet therapeutique. L |
| 2 | 28.000 | LOSARTAN |  | Autre document PDF | 8 | La prudence s'impose en cas de co-administration de lithium et de losartan. Si cette association s'avère indispensable, il est rec |
| 3 | 27.171 | LOSARTAN |  | Notice | 5 | BasedeDonnéesPubliquedesMedicaments Si vous prenez un IEC ou I'aliskiren (voir également les rubriques 《 Ne prenez jamais LOSARTAN |
| 4 | 26.742 | LOSARTAN |  | Autre document PDF | 6 | Comme avec d'autres traitements antihypertenseurs, une baisse trop importante de la pression artérielle chez les patients atteints |
| 5 | 25.287 | LOSARTAN |  | Autre document PDF | 5 | une réduction de la posologie doit être envisagée chez les patients ayant des antécédents d'insuffisance hépatique. Il n'y a pas d |

**Semantic** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.863 | LOSARTAN |  | Autre document PDF | 2 | DailyMed-LOSARTANPOTASSIUM 25 MG-losartan potassium tablet,film coated LOSARTAN POTASSIUM 50 MG-losarta... BOXEDWARNING (WHAT IS T |
| 2 | 0.862 | LOSARTAN |  | Autre document PDF | 9 | L'exposition à un traitement par antagoniste de l'angiotensine II pendant les 2ème et 3ème trimestres de la grossesse est connue p |
| 3 | 0.858 | LOSARTAN |  | Autre document PDF | 3 | BasedeDonneesPubliquedesMedicaments Autres informations ↑ TitulairedeI'autorisation:EGLABO-LaboratoiresEuroGenerics Conditions de  |
| 4 | 0.857 | LOSARTAN |  | RCP | 8 | BasedeDonneesPubliquedesMedicaments la concentration du metabolite actif du losartan, ce qui peut réduire I'effet therapeutique. L |
| 5 | 0.856 | LOSARTAN |  | Autre document PDF | 3 | DailyMed-LOSARTANPOTASSIUM25MG-losartanpotassium tablet,filmcoatedLOSARTANPOTASSIUM50MG-losarta... 12.1 Mechanism of Action -Angio |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.032 | LOSARTAN |  | RCP | 8 | BasedeDonneesPubliquedesMedicaments la concentration du metabolite actif du losartan, ce qui peut réduire I'effet therapeutique. L |
| 2 | 0.032 | LOSARTAN |  | Autre document PDF | 2 | DailyMed-LOSARTANPOTASSIUM 25 MG-losartan potassium tablet,film coated LOSARTAN POTASSIUM 50 MG-losarta... BOXEDWARNING (WHAT IS T |
| 3 | 0.031 | LOSARTAN |  | Autre document PDF | 9 | L'exposition à un traitement par antagoniste de l'angiotensine II pendant les 2ème et 3ème trimestres de la grossesse est connue p |
| 4 | 0.030 | LOSARTAN |  | Autre document PDF | 6 | Comme avec d'autres traitements antihypertenseurs, une baisse trop importante de la pression artérielle chez les patients atteints |
| 5 | 0.030 | LOSARTAN |  | Notice | 5 | BasedeDonnéesPubliquedesMedicaments Si vous prenez un IEC ou I'aliskiren (voir également les rubriques 《 Ne prenez jamais LOSARTAN |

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
| 1 | 73.417 | NAPROXENE |  | Autre document PDF | 2 | FULL PRESCRIBING INFORMATION: CONTENTS* WARNING: RISK OF SERIOUS CARDIOVASCULAR AND GASTROINTESTINAL EVENTS RECENT MAJOR CHANGES 1 |
| 2 | 67.110 | NAPROXENE |  | Autre document PDF | 4 | Observational studies conducted in the Danish National Registry have demonstrated that patients treated with NSAIDs in the post-MI |
| 3 | 58.335 | NAPROXENE |  | Autre document PDF | 5 | REACTIONS The following adverse reactions are discussed in greater detail in other sections of the labeling: Cardiovascular Thromb |
| 4 | 57.771 | NAPROXENE |  | Autre document PDF | 3 | sodium tablets followed by 275 mg every 8 hours. 2.6 Non-Interchangeability with Other Formulations of Naproxen Different dose str |
| 5 | 56.401 | NAPROXENE |  | Autre document PDF | 1 | HIGHLIGHTS OF PRESCRIBING INFORMATION These highlights do not include all the information needed to use NAPROXEN SODIUM TABLETS sa |

**Semantic** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.925 | NAPROXENE |  | Autre document PDF | 4 | Observational studies conducted in the Danish National Registry have demonstrated that patients treated with NSAIDs in the post-MI |
| 2 | 0.910 | NAPROXENE |  | Autre document PDF | 3 | aspirin and an NSAID, such as naproxen, increases the risk of serious gastrointestinal (GI) events [see Warnings and Precautions ( |
| 3 | 0.900 | NAPROXENE |  | Autre document PDF | 5 | REACTIONS The following adverse reactions are discussed in greater detail in other sections of the labeling: Cardiovascular Thromb |
| 4 | 0.898 | NAPROXENE |  | Autre document PDF | 1 | HIGHLIGHTS OF PRESCRIBING INFORMATION These highlights do not include all the information needed to use NAPROXEN SODIUM TABLETS sa |
| 5 | 0.897 | NAPROXENE |  | Autre document PDF | 4 | well as those with active GI bleeding, consider alternate therapies other than NSAIDs. Remain alert for signs and symptoms of GI u |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.033 | NAPROXENE |  | Autre document PDF | 4 | Observational studies conducted in the Danish National Registry have demonstrated that patients treated with NSAIDs in the post-MI |
| 2 | 0.032 | NAPROXENE |  | Autre document PDF | 5 | REACTIONS The following adverse reactions are discussed in greater detail in other sections of the labeling: Cardiovascular Thromb |
| 3 | 0.031 | NAPROXENE |  | Autre document PDF | 2 | FULL PRESCRIBING INFORMATION: CONTENTS* WARNING: RISK OF SERIOUS CARDIOVASCULAR AND GASTROINTESTINAL EVENTS RECENT MAJOR CHANGES 1 |
| 4 | 0.031 | NAPROXENE |  | Autre document PDF | 3 | aspirin and an NSAID, such as naproxen, increases the risk of serious gastrointestinal (GI) events [see Warnings and Precautions ( |
| 5 | 0.031 | NAPROXENE |  | Autre document PDF | 1 | HIGHLIGHTS OF PRESCRIBING INFORMATION These highlights do not include all the information needed to use NAPROXEN SODIUM TABLETS sa |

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
| 1 | 62.241 | AZITHROMYCINE |  | Notice | 1 | laboratory follow- up tests to monitor the success of therapy. Children and adolescents This medicinal product is not recommended  |
| 2 | 47.766 | CIPROFLOXACINE |  | Notice | 1 | Some medicines reduce the effect of Ciprofloxacin. Tell your doctor if you take or wish to take: • antacids • omeprazole • mineral |
| 3 | 31.851 | CLARITHROMYCINE |  | Notice | 1 | such as using a condom. Pregnancy, breast-feeding and fertility If you are pregnant or breast-feeding, think you may be pregnant o |
| 4 | 31.040 | CLARITHROMYCINE |  | Notice | 1 | Package leaflet: Information for the user Clarithromycin 250 mg film-coated tablets Clarithromycin 500 mg film-coated tablets clar |
| 5 | 30.685 | NAPROXENE |  | Autre document PDF | 13 | should only be used: exactly as prescribed at the lowest dose possible for your treatment for the shortest time needed What are NS |

**Semantic** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.887 | AZITHROMYCINE |  | Notice | 1 | lungs (chronic bronchitis) - Bacterial infection of the womb, fallopian tubes and ovaries (pelvic inflammatory disease) always in  |
| 2 | 0.884 | AZITHROMYCINE |  | Notice | 1 | laboratory follow- up tests to monitor the success of therapy. Children and adolescents This medicinal product is not recommended  |
| 3 | 0.880 | CIPROFLOXACINE |  | Notice | 1 | Some medicines reduce the effect of Ciprofloxacin. Tell your doctor if you take or wish to take: • antacids • omeprazole • mineral |
| 4 | 0.880 | AZITHROMYCINE |  | Notice | 2 | P15xxxxx Half Fold : 365 mm Chronic inflammation of the prostate caused by Chlamydia trachomatis bacteria 500 mg/day taken on 3 co |
| 5 | 0.879 | CLARITHROMYCINE |  | Notice | 1 | such as using a condom. Pregnancy, breast-feeding and fertility If you are pregnant or breast-feeding, think you may be pregnant o |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.033 | AZITHROMYCINE |  | Notice | 1 | laboratory follow- up tests to monitor the success of therapy. Children and adolescents This medicinal product is not recommended  |
| 2 | 0.032 | CIPROFLOXACINE |  | Notice | 1 | Some medicines reduce the effect of Ciprofloxacin. Tell your doctor if you take or wish to take: • antacids • omeprazole • mineral |
| 3 | 0.031 | CLARITHROMYCINE |  | Notice | 1 | such as using a condom. Pregnancy, breast-feeding and fertility If you are pregnant or breast-feeding, think you may be pregnant o |
| 4 | 0.031 | NAPROXENE |  | Autre document PDF | 13 | should only be used: exactly as prescribed at the lowest dose possible for your treatment for the shortest time needed What are NS |
| 5 | 0.026 | CLARITHROMYCINE |  | Notice | 1 | are taking a medicine called ivabradine due to the risk of Torsade de Pointes Warnings and precautions Talk to your doctor or phar |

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
| 1 | 20.634 | NÉBIVOLOL |  | RCP | 2 | Traitement de l'hypertension artérielle essentielle. Insuffisance cardiaque chronique Traitement de l'insuffisance cardiaque chron |
| 2 | 20.505 | LOSARTAN |  | Autre document PDF | 3 | utilisés (par exemple sulfamides hypoglycémiants, glitazones et inhibiteurs de la glucosidase). Insuffisance cardiaque La posologi |
| 3 | 20.299 | CIPROFLOXACINE |  | Notice | 2 | Sodium This medicine contains less than 1 mmol sodium (23 mg) per tablet, that is to say essentially ‘sodium-free’. 3. How to take |
| 4 | 19.416 | NAPROXENE |  | Autre document PDF | 3 | aspirin and an NSAID, such as naproxen, increases the risk of serious gastrointestinal (GI) events [see Warnings and Precautions ( |
| 5 | 17.473 | LOSARTAN |  | RCP | 16 | BasedeDonneesPubliquedesMedicaments et cceur par exemple) et exerce plusieurs actions biologiques importantes, notamment la cellul |

**Semantic** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.855 | AZITHROMYCINE |  | Notice | 1 | laboratory follow- up tests to monitor the success of therapy. Children and adolescents This medicinal product is not recommended  |
| 2 | 0.847 | CLARITHROMYCINE |  | Notice | 1 | are taking a medicine called ivabradine due to the risk of Torsade de Pointes Warnings and precautions Talk to your doctor or phar |
| 3 | 0.844 | CLARITHROMYCINE |  | Notice | 1 | on to others. It may harm them, even if their signs of illness are the same as yours. - If you get any side effects, talk to your  |
| 4 | 0.841 | AZITHROMYCINE |  | Notice | 1 | lungs (chronic bronchitis) - Bacterial infection of the womb, fallopian tubes and ovaries (pelvic inflammatory disease) always in  |
| 5 | 0.840 | CIPROFLOXACINE |  | Notice | 1 | to ciprofloxacin, to other quinolone drugs or to any of the other ingredients of this medicine (listed in section 6). • if you are |

**Hybrid** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.031 | CLARITHROMYCINE |  | Notice | 1 | are taking a medicine called ivabradine due to the risk of Torsade de Pointes Warnings and precautions Talk to your doctor or phar |
| 2 | 0.028 | CLARITHROMYCINE |  | Notice | 1 | such as using a condom. Pregnancy, breast-feeding and fertility If you are pregnant or breast-feeding, think you may be pregnant o |
| 3 | 0.028 | AZITHROMYCINE |  | Notice | 1 | lungs (chronic bronchitis) - Bacterial infection of the womb, fallopian tubes and ovaries (pelvic inflammatory disease) always in  |
| 4 | 0.027 | CIPROFLOXACINE |  | Notice | 1 | Some medicines reduce the effect of Ciprofloxacin. Tell your doctor if you take or wish to take: • antacids • omeprazole • mineral |
| 5 | 0.027 | CLARITHROMYCINE |  | Notice | 1 | on to others. It may harm them, even if their signs of illness are the same as yours. - If you get any side effects, talk to your  |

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
| 1 | 34.535 | INDAPAMIDE |  | RCP | 7 | Dans le cas d’une association rationnelle, utile pour certains patients, la survenue d’une hypokaliémie ou d’une hyperkaliémie (en |
| 2 | 27.147 | INDAPAMIDE |  | Notice | 4 | · halofantrine (antiparasitaire utilisé pour traiter certains types de paludisme), · pentamidine (utilisé pour traiter certains ty |
| 3 | 25.091 | COTRIMOXAZOLE |  | RCP | 3 | dihydrofolate réductase bactérienne est utilisée comme protéine de liaison. Cependant, il n'y a pas d'interférence si le méthotrex |
| 4 | 18.582 | VALSARTAN |  | RCP | 20 | L’utilisation de l’association d’un IEC avec un ARA II a été analysée au cours de deux larges essais randomisés et contrôlés ((ONT |
| 5 | 17.136 | LOSARTAN |  | Autre document PDF | 17 | Dans l'étude ELITE II, 50 mg de losartan une fois par jour (dose initiale de 12,5 mg, augmentée à 25 mg puis à 50 mg une fois par  |

**Semantic** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.857 | NÉFOPAM |  | Autre document PDF | 6 | (53.2%), 16.4% did not pronounce on this statement and 30.4% did not think so. Almost all practitioners (91%) were aware of the bi |
| 2 | 0.850 | NIFEDIPINE |  | Autre document PDF | OCR — pagination non précisée | lowered the AUC and C max of nifedipine by approximately 70%. Phenobarbital and carbamazepine are also inducers of CYP3A. Alternat |
| 3 | 0.849 | CIPROFLOXACINE |  | Notice | 1 | and contact your doctor immediately. You may not notice some changes in your mood and behaviour so it is very important to tell yo |
| 4 | 0.849 | NAPROXENE |  | Autre document PDF | 12 | In a clinical trial comparing standard formulations of naproxen 375 mg twice a day (750 mg a day) vs. 750 mg twice a day (1,500 mg |
| 5 | 0.848 | AZITHROMYCINE |  | Notice | 1 | laboratory follow- up tests to monitor the success of therapy. Children and adolescents This medicinal product is not recommended  |

**Hybrid** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.031 | NIFEDIPINE |  | Autre document PDF | OCR — pagination non précisée | lowered the AUC and C max of nifedipine by approximately 70%. Phenobarbital and carbamazepine are also inducers of CYP3A. Alternat |
| 2 | 0.025 | CIPROFLOXACINE |  | Notice | 2 | Sodium This medicine contains less than 1 mmol sodium (23 mg) per tablet, that is to say essentially ‘sodium-free’. 3. How to take |
| 3 | 0.023 | CLARITHROMYCINE |  | Notice | 1 | Package leaflet: Information for the user Clarithromycin 250 mg film-coated tablets Clarithromycin 500 mg film-coated tablets clar |
| 4 | 0.016 | INDAPAMIDE |  | RCP | 7 | Dans le cas d’une association rationnelle, utile pour certains patients, la survenue d’une hypokaliémie ou d’une hyperkaliémie (en |
| 5 | 0.016 | NÉFOPAM |  | Autre document PDF | 6 | (53.2%), 16.4% did not pronounce on this statement and 30.4% did not think so. Almost all practitioners (91%) were aware of the bi |

### Q17 - Interaction et niveau source
**Original question:** Que rapporte la source du corpus sur l’association entre l’amlodipine et la lercanidipine ? Indique le niveau d’interaction uniquement s’il est explicitement écrit dans le passage.
**French question after normalization:** Que rapporte la source du corpus sur l’association entre l’amlodipine et la lercanidipine ? Indique le niveau d’interaction uniquement s’il est explicitement écrit dans le passage.
**English translation:** What does the source of the corpus report regarding the co‑administration of amlodipine and lercanidipine? Indicate the interaction level only if it is explicitly stated in the passage.
**English dictionary terms:** amlodipine, amlodipine, interactions, drug interactions, other medicines, concomitant use
**BM25 query:** Que rapporte la source du corpus sur l’association entre l’amlodipine et la lercanidipine ? Indique le niveau d’interaction uniquement s’il est explicitement écrit dans le passage. amlodipine amlodipine interactions drug interactions other medicines concomitant use
**Semantic query:** What does the source of the corpus report regarding the co‑administration of amlodipine and lercanidipine? Indicate the interaction level only if it is explicitly stated in the passage. amlodipine amlodipine interactions drug interactions other medicines concomitant use

**BM25** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 39.913 | AMLODIPINE | mibral | RCP | 4 | 4 Chez l’animal, une fibrillation ventriculaire et un collapsus cardiovasculaire létaux ont été observés en association avec une h |
| 2 | 39.086 | AMLODIPINE |  | RCP | OCR — pagination non précisée | avec du pamplemousse ou du jus de pamplemousse n'est pas une augmentation des effets hypotenseurs. ###### + Dantrolene (perfusion) |
| 3 | 35.733 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | DCI medicament(s) enregistré(s) contenant AMLODIPINE SOUS FORMEBESYLATE9 Interactions médicamenteuses Interactions de la substance |
| 4 | 35.729 | AMLODIPINE | mibral | Autre document PDF | OCR — pagination non précisée | Seul un professionnel de santé peut conseiller dans votre situation //P/résentations de MIB/RAL enregistrées/ /---/---/---/---/ /C |
| 5 | 33.436 | AMLODIPINE |  | RCP | OCR — pagination non précisée | de la dihydropyridine ou a I'un des excipients mentionnés a la rubrique 6.1 ; ·une hypotension sévere ; •un choc (y compris choc c |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.854 | NIFEDIPINE |  | Autre document PDF | OCR — pagination non précisée | Aggregation Inhibitors Clopidogrel: No clinically significant pharmacodynamic interactions were observed when clopidogrel was co-a |
| 2 | 0.849 | AMLODIPINE |  | RCP | OCR — pagination non précisée | DailyMed - AMLODIPINE- a mlodipine besylate tablet An official website of the United States government Here's how you know Y ## NI |
| 3 | 0.849 | NIFEDIPINE |  | Autre document PDF | OCR — pagination non précisée | Drug Interactions Nifedipine is mainly eliminated by metabolism and is a substrate of CYP3A. Inhibitors and inducers of CYP3A can  |
| 4 | 0.849 | NÉFOPAM |  | Autre document PDF | 8 | formulation, the gap in regulation regarding oral use of intravenous form, and the established practice based on empirical experie |
| 5 | 0.847 | AMOXICILLINE |  | Autre document PDF | 13 | measures. Some of the data for analysis were abstracted by a biostatistician and checked by a physician reviewer. A sequential res |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.031 | AMLODIPINE |  | RCP | OCR — pagination non précisée | DailyMed - AMLODIPINE- a mlodipine besylate tablet An official website of the United States government Here's how you know Y ## NI |
| 2 | 0.028 | AMLODIPINE |  | RCP | OCR — pagination non précisée | avec du pamplemousse ou du jus de pamplemousse n'est pas une augmentation des effets hypotenseurs. ###### + Dantrolene (perfusion) |
| 3 | 0.025 | AMLODIPINE |  | RCP | OCR — pagination non précisée | prise en charge de la volemie et du debit urinaire. Un vasoconstricteur peut etre utile pour restaurer le tonus vasculaire et la p |
| 4 | 0.016 | AMLODIPINE | mibral | RCP | 4 | 4 Chez l’animal, une fibrillation ventriculaire et un collapsus cardiovasculaire létaux ont été observés en association avec une h |
| 5 | 0.016 | NIFEDIPINE |  | Autre document PDF | OCR — pagination non précisée | Aggregation Inhibitors Clopidogrel: No clinically significant pharmacodynamic interactions were observed when clopidogrel was co-a |

### Q18 - Interaction et surveillance
**Original question:** Que rapporte la source sur l’association amlodipine–rifampicine, et quelle conduite à tenir indique-t-elle ? Distingue le niveau source de l’effet décrit.
**French question after normalization:** Que rapporte la source sur l’association amlodipine–rifampicine, et quelle conduite à tenir indique-t-elle ? Distingue le niveau source de l’effet décrit.
**English translation:** What does the
**English dictionary terms:** amlodipine, amlodipine, driving, machines, drowsiness
**BM25 query:** Que rapporte la source sur l’association amlodipine–rifampicine, et quelle conduite à tenir indique-t-elle ? Distingue le niveau source de l’effet décrit. amlodipine amlodipine driving machines drowsiness
**Semantic query:** What does the amlodipine amlodipine driving machines drowsiness

**BM25** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 37.242 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | DCI medicament(s) enregistré(s) contenant AMLODIPINE SOUS FORMEBESYLATE9 Interactions médicamenteuses Interactions de la substance |
| 2 | 37.125 | AMLODIPINE | mibral | Autre document PDF | OCR — pagination non précisée | Seul un professionnel de santé peut conseiller dans votre situation //P/résentations de MIB/RAL enregistrées/ /---/---/---/---/ /C |
| 3 | 36.502 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | prescription. Ces interactions ne remplacent pas I'avis d'un medecin ou d'un pharmacien. Substances analysees : AMLODIPINE et leur |
| 4 | 36.459 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | I'ANSM (France). Elles valent pour toutes les spécialités qui contiennent cette substance. Information, pas une prescription. Ces  |
| 5 | 35.833 | AMLODIPINE | mibral | Autre document PDF | OCR — pagination non précisée | Diminution des concentrations plasmatiques Precaution d'emploi : Surveillance clinique et de I'antagoniste du calcium par augmenta |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.834 | AMLODIPINE |  | RCP | OCR — pagination non précisée | DailyMed - AMLODIPINE- a mlodipine besylate tablet An official website of the United States government Here's how you know Y ## NI |
| 2 | 0.828 | CLARITHROMYCINE |  | Notice | 2 | exanthematous pustulosis). The frequency of this side effect is not known (cannot be estimated from the available data). • rare al |
| 3 | 0.826 | CIPROFLOXACINE |  | Notice | 2 | - joint pain in adults - poor kidney function - pains in your muscles and bones, feeling unwell (asthenia), or fever - increase in |
| 4 | 0.826 | AZITHROMYCINE |  | Notice | 2 | hands, feet and face (angiooedema) - lack of appetite# - nervousness, difficulty sleeping (insomnia) - feeling dizzy#, feeling dro |
| 5 | 0.824 | AMLODIPINE | mibral | RCP | 8 | 8 Classe pharmacothérapeutique : inhibiteur calcique sélectif à principalement effet vasculaire, code ATC : C08 CA01. L’amlodipine |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.029 | AMLODIPINE | mibral | RCP | 5 | 5 tenant compte du bénéfice de l’allaitement pour l’enfant et du bénéfice du traitement par l’amlodipine pour la mère. Fertilité D |
| 2 | 0.029 | AMLODIPINE | mibral | RCP | 8 | 8 Classe pharmacothérapeutique : inhibiteur calcique sélectif à principalement effet vasculaire, code ATC : C08 CA01. L’amlodipine |
| 3 | 0.029 | AMLODIPINE |  | RCP | OCR — pagination non précisée | DailyMed - AMLODIPINE- a mlodipine besylate tablet An official website of the United States government Here's how you know Y ## NI |
| 4 | 0.027 | AMLODIPINE |  | RCP | OCR — pagination non précisée | disponible et lorsque la maladie elle -m eme présente des risques plus importants pour la mere et le foetus. ##### Allaitement L'a |
| 5 | 0.027 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | prescription. Ces interactions ne remplacent pas I'avis d'un medecin ou d'un pharmacien. Substances analysees : AMLODIPINE et leur |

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
| 1 | 33.288 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | Interactions médicamenteuses Interactions de la substance active avec d'autres médicaments, selon le Thesaurus de I'ANSM (France). |
| 2 | 32.591 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | DCI medicament(s) enregistré(s) contenant AMLODIPINE SOUS FORMEBESYLATE9 Interactions médicamenteuses Interactions de la substance |
| 3 | 32.517 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | I'ANSM (France). Elles valent pour toutes les spécialités qui contiennent cette substance. Information, pas une prescription. Ces  |
| 4 | 31.593 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | prescription. Ces interactions ne remplacent pas I'avis d'un medecin ou d'un pharmacien. Substances analysees : AMLODIPINE et leur |
| 5 | 30.576 | AMLODIPINE | mibral | Autre document PDF | OCR — pagination non précisée | Seul un professionnel de santé peut conseiller dans votre situation //P/résentations de MIB/RAL enregistrées/ /---/---/---/---/ /C |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.830 | AMOXICILLINE |  | Autre document PDF | 25 | identify the position of the TM. Inward movement of the TM on positive pressure in the external canal and outward movement on nega |
| 2 | 0.828 | CÉFIXIME |  | Autre document PDF | 97 | SHEA, Government of Manitoba, and ESCMID. A. S. served as an advisor for Spero; received funding from NIH; and engaged in activity |
| 3 | 0.826 | AMOXICILLINE |  | Autre document PDF | 79 | Consultant Richard N. Shiffman, MD, FAAP, FACMI (informatician, guideline methodologist, general academic pediatrician, no conflic |
| 4 | 0.826 | NÉFOPAM |  | Autre document PDF | 5 | modality of oral administration. Figure 1 illustrates nefopam prescription patterns in unit dose (A), time interval between prescr |
| 5 | 0.825 | AMOXICILLINE |  | Autre document PDF | 11 | In preparing for the 2004 AAP guidelines, the Agency for Healthcare Research and Quality (AHRQ) funded and conducted an exhaustive |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.016 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | Interactions médicamenteuses Interactions de la substance active avec d'autres médicaments, selon le Thesaurus de I'ANSM (France). |
| 2 | 0.016 | AMOXICILLINE |  | Autre document PDF | 25 | identify the position of the TM. Inward movement of the TM on positive pressure in the external canal and outward movement on nega |
| 3 | 0.016 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | DCI medicament(s) enregistré(s) contenant AMLODIPINE SOUS FORMEBESYLATE9 Interactions médicamenteuses Interactions de la substance |
| 4 | 0.016 | CÉFIXIME |  | Autre document PDF | 97 | SHEA, Government of Manitoba, and ESCMID. A. S. served as an advisor for Spero; received funding from NIH; and engaged in activity |
| 5 | 0.016 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | I'ANSM (France). Elles valent pour toutes les spécialités qui contiennent cette substance. Information, pas une prescription. Ces  |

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
| 1 | 18.865 | DICLOFENAC | biofenac | RCP | 22 | Version : 02 Page 22 sur 27 Version : 03 d’utilisation d’une dose de diclofénac de 2 à 3 mg/kg de poids corporel ont été comparées |
| 2 | 18.028 | DICLOFENAC |  | RCP | 19 | Page 19 sur 22 Version : 04 BIOFENAC® LP 75mg, permet également d’administrer la dose maximale de 150mg /jour, en deux prises dist |
| 3 | 16.211 | MÉTHYLDOPA |  | RCP | 5 | Surveillance de la tension artérielle et adaptation posologique de l'antihypertenseur si nécessaire. + Lithium Augmentation de la  |
| 4 | 14.563 | DICLOFENAC | biofenac | RCP | 10 | Version : 02 Page 10 sur 27 Version : 03 Précautions d’emploi Au cours de traitement prolongé, il est recommandé de contrôler la f |
| 5 | 14.017 | DICLOFENAC |  | RCP | 16 | Version : 02 Page 16 sur 18 Version : 01 Les comprimés de diclofénac ont un début d'action rapide et conviennent donc au traitemen |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.842 | CIPROFLOXACINE |  | Notice | 2 | - joint pain in adults - poor kidney function - pains in your muscles and bones, feeling unwell (asthenia), or fever - increase in |
| 2 | 0.837 | CÉFIXIME |  | Autre document PDF | 47 | mortality was the only outcome that was defined consistently across these studies. Note that mortality in these observational stud |
| 3 | 0.837 | CÉFIXIME |  | Autre document PDF | 53 | corresponding to 126 episodes of multidrug-resistant organisms UTIs from 3 VA medical centers (from 2010 to 2013). In the 95 episo |
| 4 | 0.836 | CÉFIXIME |  | Autre document PDF | 37 | and amoxicillin) consistently found lower clinical and microbiologic cure in the beta-lactam recipients, in comparison with 3 days |
| 5 | 0.835 | CÉFIXIME |  | Autre document PDF | 48 | observed in patients with cUTI receiving IEAT, with a pooled aOR of 1.56 (0.99 to 2.46), when compared with patients receiving AEA |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.016 | CIPROFLOXACINE |  | Notice | 2 | - joint pain in adults - poor kidney function - pains in your muscles and bones, feeling unwell (asthenia), or fever - increase in |
| 2 | 0.016 | DICLOFENAC | biofenac | RCP | 22 | Version : 02 Page 22 sur 27 Version : 03 d’utilisation d’une dose de diclofénac de 2 à 3 mg/kg de poids corporel ont été comparées |
| 3 | 0.016 | CÉFIXIME |  | Autre document PDF | 47 | mortality was the only outcome that was defined consistently across these studies. Note that mortality in these observational stud |
| 4 | 0.016 | DICLOFENAC |  | RCP | 19 | Page 19 sur 22 Version : 04 BIOFENAC® LP 75mg, permet également d’administrer la dose maximale de 150mg /jour, en deux prises dist |
| 5 | 0.016 | CÉFIXIME |  | Autre document PDF | 53 | corresponding to 126 episodes of multidrug-resistant organisms UTIs from 3 VA medical centers (from 2010 to 2013). In the 95 episo |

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
| 1 | 18.865 | DICLOFENAC | biofenac | RCP | 22 | Version : 02 Page 22 sur 27 Version : 03 d’utilisation d’une dose de diclofénac de 2 à 3 mg/kg de poids corporel ont été comparées |
| 2 | 18.028 | DICLOFENAC |  | RCP | 19 | Page 19 sur 22 Version : 04 BIOFENAC® LP 75mg, permet également d’administrer la dose maximale de 150mg /jour, en deux prises dist |
| 3 | 16.211 | MÉTHYLDOPA |  | RCP | 5 | Surveillance de la tension artérielle et adaptation posologique de l'antihypertenseur si nécessaire. + Lithium Augmentation de la  |
| 4 | 14.728 | DICLOFENAC | biofenac | RCP | 10 | Version : 02 Page 10 sur 27 Version : 03 Précautions d’emploi Au cours de traitement prolongé, il est recommandé de contrôler la f |
| 5 | 14.017 | DICLOFENAC |  | RCP | 16 | Version : 02 Page 16 sur 18 Version : 01 Les comprimés de diclofénac ont un début d'action rapide et conviennent donc au traitemen |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.839 | NIFEDIPINE |  | Autre document PDF | OCR — pagination non précisée | lowered the AUC and C max of nifedipine by approximately 70%. Phenobarbital and carbamazepine are also inducers of CYP3A. Alternat |
| 2 | 0.833 | CÉFIXIME |  | Autre document PDF | 24 | including levofloxacin in the ASPECT-cUTI trial [18], carbapenems in 4 trials [15–17, 22], and PT in the TANGO I and ALLIUM trials |
| 3 | 0.830 | CÉFIXIME |  | Autre document PDF | 48 | observed in patients with cUTI receiving IEAT, with a pooled aOR of 1.56 (0.99 to 2.46), when compared with patients receiving AEA |
| 4 | 0.830 | CIPROFLOXACINE |  | Notice | 2 | - joint pain in adults - poor kidney function - pains in your muscles and bones, feeling unwell (asthenia), or fever - increase in |
| 5 | 0.830 | CÉFIXIME |  | Autre document PDF | 53 | corresponding to 126 episodes of multidrug-resistant organisms UTIs from 3 VA medical centers (from 2010 to 2013). In the 95 episo |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.016 | DICLOFENAC | biofenac | RCP | 22 | Version : 02 Page 22 sur 27 Version : 03 d’utilisation d’une dose de diclofénac de 2 à 3 mg/kg de poids corporel ont été comparées |
| 2 | 0.016 | NIFEDIPINE |  | Autre document PDF | OCR — pagination non précisée | lowered the AUC and C max of nifedipine by approximately 70%. Phenobarbital and carbamazepine are also inducers of CYP3A. Alternat |
| 3 | 0.016 | CÉFIXIME |  | Autre document PDF | 24 | including levofloxacin in the ASPECT-cUTI trial [18], carbapenems in 4 trials [15–17, 22], and PT in the TANGO I and ALLIUM trials |
| 4 | 0.016 | DICLOFENAC |  | RCP | 19 | Page 19 sur 22 Version : 04 BIOFENAC® LP 75mg, permet également d’administrer la dose maximale de 150mg /jour, en deux prises dist |
| 5 | 0.016 | CÉFIXIME |  | Autre document PDF | 48 | observed in patients with cUTI receiving IEAT, with a pooled aOR of 1.56 (0.99 to 2.46), when compared with patients receiving AEA |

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
| 1 | 40.455 | CLINDAMYCINE | clinaram | Autre document PDF | 5 | CLINARAM150mggelule:équivalentsenAlgerie/DwaDZ Controle plus fréquent de I'INR. Adaptation AugmentationdeI'effetdeI'antivitamineK  |
| 2 | 39.744 | CLINDAMYCINE | derma-t | Autre document PDF | 5 | DERMA-T1%(10mg/ml):équivalentsenAlgerie/DwaDZ Précaution d'emploi Aucunmedicamentacettesubstancedanslanomenclature SUBSTANCE ANTIV |
| 3 | 39.744 | CLINDAMYCINE | derma-t | Autre document PDF | 5 | DERMA-T1%(10mg/ml):équivalentsenAlgerie/DwaDZ Précaution d'emploi Aucunmedicamentacettesubstancedanslanomenclature SUBSTANCE ANTIV |
| 4 | 38.128 | CLINDAMYCINE | acnestop | Autre document PDF | 5 | ACNESTOP 1% (10 mg/ml): équivalents en Algerie/ DwaDZ ADSORBANTS Précaution d'emploi Aucun médicament a cette substance dansla nom |
| 5 | 32.159 | CLINDAMYCINE | acnestop | Autre document PDF | OCR — pagination non précisée | Interactions médicamenteuses Interactions de la substance active avec d'autres médicaments, selon le Thesaurus de I'ANsM (France). |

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
| 2 | 0.028 | CLINDAMYCINE | CLINARAM | Nomenclature | nom commercial CLINARAM | CLINARAM est un nom commercial de la DCI clindamycine (dénomination commune internationale : clindamycine). Nomenclature pharmaceu |
| 3 | 0.027 | CLINDAMYCINE | DENACINE | Nomenclature | nom commercial DENACINE | DENACINE est un nom commercial de la DCI clindamycine (dénomination commune internationale : clindamycine). Nomenclature pharmaceu |
| 4 | 0.027 | CLINDAMYCINE | DERMA-T | Nomenclature | nom commercial DERMA-T | DERMA-T est un nom commercial de la DCI clindamycine (dénomination commune internationale : clindamycine). Nomenclature pharmaceut |
| 5 | 0.027 | CLINDAMYCINE |  | RCP | 10 | BasedeDonneesPubliquedesMedicaments sujet sain. La demi-vie biologique moyenne est de 2,5 heures. Liaisonauxproteinesplasmatiques  |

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
| 1 | 34.965 | GENTAMICINE | gentacine | Autre document PDF | 4 | GENTACINE40mg/ml(80mg/2ml):équivalents/DwaDZ D06AX D06A antibiotiques et agents D autres antibiotiques a usage < antibiotiques a u |
| 2 | 34.272 | GENTAMICINE | genta_80 | Autre document PDF | 4 | GENTA 80 40 mg/ml(80 mg/2 ml) :équivalents/ DwaDZ Classification ATC Anatomical TherapeuticChemical—ClassificationOMS D06 D06AX D0 |
| 3 | 33.868 | GENTAMICINE | gentacine | Autre document PDF | 4 | GENTACINE40mg/ml(80mg/2ml):équivalents/DwaDZ D06AX D06A antibiotiques et agents D autres antibiotiques a usage < antibiotiques a u |
| 4 | 33.206 | GENTAMICINE | genta_80 | Autre document PDF | 4 | GENTA 80 40 mg/ml(80 mg/2 ml) :équivalents/ DwaDZ Classification ATC Anatomical TherapeuticChemical—ClassificationOMS D06 D06AX D0 |
| 5 | 30.174 | NAPROXENE |  | Autre document PDF | 8 | Intervention: During concomitant use of naproxen sodium and pemetrexed, in patients with renal impairment whose creatinine clearan |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.859 | AZITHROMYCINE |  | Notice | 1 | laboratory follow- up tests to monitor the success of therapy. Children and adolescents This medicinal product is not recommended  |
| 2 | 0.855 | CÉFIXIME |  | Autre document PDF | 59 | American populations (United States, Canada, and Mexico), as risk factors of antibiotic resistance will vary depending on the loca |
| 3 | 0.854 | CÉFIXIME |  | Autre document PDF | 49 | on 30-day survival only among those with a lower APACHE II score (<15). Finally, the panel was concerned about whether these findi |
| 4 | 0.853 | CÉFIXIME |  | Autre document PDF | 50 | difficile–associated diarrhea, and most critically, inevitable emergence of resistant organisms rendering the broad-spectrum regim |
| 5 | 0.853 | CÉFIXIME |  | Autre document PDF | 18 | ranged 15% to 27% compared with 0.5% to 6% for the novel comparator agents, which were doripenem [35], ceftolozane– tazobactam (AS |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.031 | AZITHROMYCINE |  | Notice | 1 | laboratory follow- up tests to monitor the success of therapy. Children and adolescents This medicinal product is not recommended  |
| 2 | 0.016 | GENTAMICINE | gentacine | Autre document PDF | 4 | GENTACINE40mg/ml(80mg/2ml):équivalents/DwaDZ D06AX D06A antibiotiques et agents D autres antibiotiques a usage < antibiotiques a u |
| 3 | 0.016 | CÉFIXIME |  | Autre document PDF | 59 | American populations (United States, Canada, and Mexico), as risk factors of antibiotic resistance will vary depending on the loca |
| 4 | 0.016 | GENTAMICINE | genta_80 | Autre document PDF | 4 | GENTA 80 40 mg/ml(80 mg/2 ml) :équivalents/ DwaDZ Classification ATC Anatomical TherapeuticChemical—ClassificationOMS D06 D06AX D0 |
| 5 | 0.016 | CÉFIXIME |  | Autre document PDF | 49 | on 30-day survival only among those with a lower APACHE II score (<15). Finally, the panel was concerned about whether these findi |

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
| 1 | 21.455 | GENTAMICINE | genta_80 | Autre document PDF | 5 | GENTA 80 40 mg/ml(80mg/2ml) :équivalents/ DwaDZ A prendre en compte Contre-indication CLASSE AUTRESAMINOSIDES CONDUITE A TENIR RIS |
| 2 | 21.414 | GENTAMICINE | genta_80 | Autre document PDF | 5 | GENTA 80 40 mg/ml(80mg/2ml) :équivalents/ DwaDZ A prendre en compte Contre-indication CLASSE AUTRESAMINOSIDES CONDUITE A TENIR RIS |
| 3 | 18.724 | GENTAMICINE | genta_80 | RCP | 6 | BasedeDonneesPubliquedesMedicaments ·Cirrhose de grades B et C selon la classification de Child-Pugh, · Myasthénie, d'injection, · |
| 4 | 17.862 | GENTAMICINE | s_genta | Autre document PDF | 5 | S-GENTA 10 mg/ml : équivalents en Algerie/DwaDZ Aucune conduite spécifique indiquée par la Risque de potentialisation de la toxici |
| 5 | 17.500 | GENTAMICINE | s_genta | Autre document PDF | 5 | S-GENTA 10 mg/ml : équivalents en Algerie/DwaDZ Aucune conduite spécifique indiquée par la Risque de potentialisation de la toxici |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.861 | CÉFIXIME |  | Autre document PDF | 28 | stewardship considerations and uncertainties about real-world effectiveness. Care should be taken to ensure adequate dosing in pat |
| 2 | 0.859 | CÉFIXIME |  | Autre document PDF | 30 | pyelonephritis study and 100% in the bacteremia study (by enrollment criteria). Patients in these 2 retrospective studies were old |
| 3 | 0.859 | CÉFIXIME |  | Autre document PDF | 29 | Six of the UTI trials reported 30-day mortality, finding a statistically nonsignificant increase in mortality in the aminoglycosid |
| 4 | 0.858 | CÉFIXIME |  | Autre document PDF | 31 | Aminoglycosides are now given once daily for cUTI [53], and close consultation with a pharmacist is advised to adjust the dose and |
| 5 | 0.848 | CÉFIXIME |  | Autre document PDF | 82 | 50 Vidal L, Gafter-Gvili A, Borok S, Fraser A, Leibovici L, Paul M. Efficacy and safety of aminoglycoside monotherapy: systematic  |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.027 | GENTAMICINE | genta_80 | RCP | 6 | BasedeDonneesPubliquedesMedicaments ·Cirrhose de grades B et C selon la classification de Child-Pugh, · Myasthénie, d'injection, · |
| 2 | 0.016 | CÉFIXIME |  | Autre document PDF | 28 | stewardship considerations and uncertainties about real-world effectiveness. Care should be taken to ensure adequate dosing in pat |
| 3 | 0.016 | GENTAMICINE | genta_80 | Autre document PDF | 5 | GENTA 80 40 mg/ml(80mg/2ml) :équivalents/ DwaDZ A prendre en compte Contre-indication CLASSE AUTRESAMINOSIDES CONDUITE A TENIR RIS |
| 4 | 0.016 | CÉFIXIME |  | Autre document PDF | 30 | pyelonephritis study and 100% in the bacteremia study (by enrollment criteria). Patients in these 2 retrospective studies were old |
| 5 | 0.016 | GENTAMICINE | genta_80 | Autre document PDF | 5 | GENTA 80 40 mg/ml(80mg/2ml) :équivalents/ DwaDZ A prendre en compte Contre-indication CLASSE AUTRESAMINOSIDES CONDUITE A TENIR RIS |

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
| 1 | 31.922 | NIFEDIPINE |  | Autre document PDF | OCR — pagination non précisée | Drug Interactions Nifedipine is mainly eliminated by metabolism and is a substrate of CYP3A. Inhibitors and inducers of CYP3A can  |
| 2 | 30.174 | NAPROXENE |  | Autre document PDF | 8 | Intervention: During concomitant use of naproxen sodium and pemetrexed, in patients with renal impairment whose creatinine clearan |
| 3 | 29.525 | NAPROXENE |  | Autre document PDF | 13 | Advise females of reproductive potential who desire pregnancy that NSAIDs, including naproxen sodium, may be associated with a rev |
| 4 | 29.358 | NAPROXENE |  | Autre document PDF | 7 | Nervous System:anxiety, asthenia, confusion, nervousness, paresthesia, somnolence, tremors, convulsions, coma, hallucinations Resp |
| 5 | 27.644 | CLINDAMYCINE | derma-t | Autre document PDF | 4 | DERMA-T 1%(10 mg/ml):équivalents en Algerie/DwaDZ clindamycine Autres médicaments avec la meme DCI médicament(s)enregistré(s)conte |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.866 | AMOXICILLINE |  | Autre document PDF | 12 | environment, and/or health care delivery system? 6. What adverse effects have been observed for treatments for which outcomes are  |
| 2 | 0.866 | CÉFIXIME |  | Autre document PDF | 59 | American populations (United States, Canada, and Mexico), as risk factors of antibiotic resistance will vary depending on the loca |
| 3 | 0.863 | CÉLÉCOXIB |  | Autre document PDF | 2 | Fig. 1 Preferred reporting items for systematic… Fig. 2 Summary of adverse event outcomes… Related information MedGen PubChem Comp |
| 4 | 0.862 | CÉFIXIME |  | Autre document PDF | 97 | SHEA, Government of Manitoba, and ESCMID. A. S. served as an advisor for Spero; received funding from NIH; and engaged in activity |
| 5 | 0.860 | AMOXICILLINE |  | Autre document PDF | 119 | Apr;146(4):653-8. doi: 10.1177/0194599811431228. Epub 2011 Dec 12. 3. Lieberthal AS, Carroll AE, Chonmaitree T, et al. The diagnos |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.030 | NAPROXENE |  | Autre document PDF | 7 | Nervous System:anxiety, asthenia, confusion, nervousness, paresthesia, somnolence, tremors, convulsions, coma, hallucinations Resp |
| 2 | 0.028 | NAPROXENE |  | Autre document PDF | 13 | Advise females of reproductive potential who desire pregnancy that NSAIDs, including naproxen sodium, may be associated with a rev |
| 3 | 0.028 | NIFEDIPINE |  | Autre document PDF | OCR — pagination non précisée | Drug Interactions Nifedipine is mainly eliminated by metabolism and is a substrate of CYP3A. Inhibitors and inducers of CYP3A can  |
| 4 | 0.016 | AMOXICILLINE |  | Autre document PDF | 12 | environment, and/or health care delivery system? 6. What adverse effects have been observed for treatments for which outcomes are  |
| 5 | 0.016 | CÉFIXIME |  | Autre document PDF | 59 | American populations (United States, Canada, and Mexico), as risk factors of antibiotic resistance will vary depending on the loca |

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
| 1 | 54.521 | SPIRONOLACTONE |  | Notice | 2 | 1. QU’EST-CE QUE ALDACTONE 75 mg, comprimé sécable ET DANS QUELS CAS EST-IL UTILISE ? Classe pharmacothérapeutique : Diurétiques é |
| 2 | 49.728 | SPIRONOLACTONE |  | RCP | 6 | Hypotension et altération de la fonction rénale Une diurèse excessive peut entraîner une déshydratation symptomatique, une hypoten |
| 3 | 47.815 | LOSARTAN |  | Autre document PDF | 2 | DailyMed-LOSARTANPOTASSIUM 25 MG-losartan potassium tablet,film coated LOSARTAN POTASSIUM 50 MG-losarta... BOXEDWARNING (WHAT IS T |
| 4 | 47.761 | LOSARTAN |  | Autre document PDF | 7 | blocage du SRAA par co-administration d’un IEC, d’un antagoniste des récepteurs de l'angiotensine II ou de l’aliskiren n'est donc  |
| 5 | 46.978 | SPIRONOLACTONE |  | Notice | 4 | · médicaments de la même famille que la spironolactone (diurétiques épargneurs de potassium : tels que l’amiloride, le canrénoate  |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.894 | SPIRONOLACTONE |  | RCP | 6 | Hypotension et altération de la fonction rénale Une diurèse excessive peut entraîner une déshydratation symptomatique, une hypoten |
| 2 | 0.894 | SPIRONOLACTONE |  | RCP | 7 | Hyperkaliémie potentiellement létale notamment chez l'insuffisant rénal (addition des effets hyperkaliémiants). Contre-indiquée sa |
| 3 | 0.892 | SPIRONOLACTONE |  | RCP | 4 | Ce médicament ne doit jamais être utilisé en cas de : · insuffisance rénale sévère ou aiguë notamment : anurie, dysfonctionnement  |
| 4 | 0.891 | SPIRONOLACTONE |  | RCP | 13 | Des troubles électrolytiques et une hyponatrémie peuvent être observés. Sous spironolactone, le potassium sérique peut augmenter m |
| 5 | 0.887 | SPIRONOLACTONE |  | Notice | 3 | L'administration concomitante de ALDACTONE avec certains médicaments, suppléments de potassium et aliments riches en potassium peu |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.033 | SPIRONOLACTONE |  | RCP | 6 | Hypotension et altération de la fonction rénale Une diurèse excessive peut entraîner une déshydratation symptomatique, une hypoten |
| 2 | 0.031 | SPIRONOLACTONE |  | Notice | 2 | 1. QU’EST-CE QUE ALDACTONE 75 mg, comprimé sécable ET DANS QUELS CAS EST-IL UTILISE ? Classe pharmacothérapeutique : Diurétiques é |
| 3 | 0.031 | SPIRONOLACTONE |  | RCP | 4 | Ce médicament ne doit jamais être utilisé en cas de : · insuffisance rénale sévère ou aiguë notamment : anurie, dysfonctionnement  |
| 4 | 0.031 | SPIRONOLACTONE |  | RCP | 7 | Hyperkaliémie potentiellement létale notamment chez l'insuffisant rénal (addition des effets hyperkaliémiants). Contre-indiquée sa |
| 5 | 0.030 | SPIRONOLACTONE |  | RCP | 13 | Des troubles électrolytiques et une hyponatrémie peuvent être observés. Sous spironolactone, le potassium sérique peut augmenter m |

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
| 1 | 36.994 | LOSARTAN |  | Autre document PDF | 8 | La prudence s'impose en cas de co-administration de lithium et de losartan. Si cette association s'avère indispensable, il est rec |
| 2 | 33.232 | LOSARTAN |  | Autre document PDF | 7 | blocage du SRAA par co-administration d’un IEC, d’un antagoniste des récepteurs de l'angiotensine II ou de l’aliskiren n'est donc  |
| 3 | 32.850 | NAPROXENE |  | Autre document PDF | 8 | Intervention: During concomitant use of naproxen sodium and pemetrexed, in patients with renal impairment whose creatinine clearan |
| 4 | 32.301 | NAPROXENE |  | Autre document PDF | 7 | Nervous System:anxiety, asthenia, confusion, nervousness, paresthesia, somnolence, tremors, convulsions, coma, hallucinations Resp |
| 5 | 30.961 | NAPROXENE |  | Autre document PDF | 13 | Advise females of reproductive potential who desire pregnancy that NSAIDs, including naproxen sodium, may be associated with a rev |

**Semantic** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.854 | CÉFIXIME |  | Autre document PDF | 19 | often have comorbidities or risk factors for poor outcomes than patients with more susceptible organisms [37–40]. Recurrence of in |
| 2 | 0.852 | CÉFIXIME |  | Autre document PDF | 18 | ranged 15% to 27% compared with 0.5% to 6% for the novel comparator agents, which were doripenem [35], ceftolozane– tazobactam (AS |
| 3 | 0.848 | AMOXICILLINE |  | Autre document PDF | 13 | measures. Some of the data for analysis were abstracted by a biostatistician and checked by a physician reviewer. A sequential res |
| 4 | 0.847 | CÉFIXIME |  | Autre document PDF | 8 | outcomes were assessed at “test of cure (TOC),” usually 5 to 10 days after completion of antibiotics. In clinical practice, patien |
| 5 | 0.846 | CÉFIXIME |  | Autre document PDF | 24 | including levofloxacin in the ASPECT-cUTI trial [18], carbapenems in 4 trials [15–17, 22], and PT in the TANGO I and ALLIUM trials |

**Hybrid** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.025 | NIFEDIPINE |  | Autre document PDF | OCR — pagination non précisée | Drug Interactions Nifedipine is mainly eliminated by metabolism and is a substrate of CYP3A. Inhibitors and inducers of CYP3A can  |
| 2 | 0.016 | CÉFIXIME |  | Autre document PDF | 19 | often have comorbidities or risk factors for poor outcomes than patients with more susceptible organisms [37–40]. Recurrence of in |
| 3 | 0.016 | LOSARTAN |  | Autre document PDF | 8 | La prudence s'impose en cas de co-administration de lithium et de losartan. Si cette association s'avère indispensable, il est rec |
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
| 1 | 45.463 | LOSARTAN | COZZAR | Nomenclature | nom commercial COZZAR | COZZAR est un nom commercial de la DCI losartan (dénomination commune internationale : losartan). Nomenclature pharmaceutique algé |
| 2 | 44.190 | LOSARTAN POTASSIUM | COZZAR / COZAAR | Nomenclature | nom commercial COZZAR / COZAAR | COZZAR / COZAAR est un nom commercial de la DCI Losartan potassium (dénomination commune internationale : Losartan potassium). Nom |
| 3 | 36.636 | LOSARTAN |  | Nomenclature | DCI losartan | Nomenclature pharmaceutique algérienne — DCI losartan (code ATC C09CA01, classe Antihypertenseurs). Liste des formes pharmaceutiqu |
| 4 | 34.819 | LOSARTAN POTASSIUM |  | Nomenclature | DCI Losartan potassium | Nomenclature pharmaceutique algérienne — DCI Losartan potassium (code ATC , classe ). Liste des formes pharmaceutiques, dosages et |
| 5 | 32.888 | LOSARTAN | cozzar | Autre document PDF | 1 | COZZAR50mg:équivalentsenAlgerie/DwaDZ DwaDZ — DCI-DENOMINATIONCOMMUNEINTERNATIONALE Medicament actif LOSARTANPOTASSIQUE COZZAR 50  |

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
| 2 | 0.030 | LOSARTAN | LOZARTAN GEO | Nomenclature | nom commercial LOZARTAN GEO | LOZARTAN GEO est un nom commercial de la DCI losartan (dénomination commune internationale : losartan). Nomenclature pharmaceutiqu |
| 3 | 0.030 | LOSARTAN | COZZAR | Nomenclature | nom commercial COZZAR | COZZAR est un nom commercial de la DCI losartan (dénomination commune internationale : losartan). Nomenclature pharmaceutique algé |
| 4 | 0.030 | LOSARTAN | LAZARTAN | Nomenclature | nom commercial LAZARTAN | LAZARTAN est un nom commercial de la DCI losartan (dénomination commune internationale : losartan). Nomenclature pharmaceutique al |
| 5 | 0.029 | LOSARTAN POTASSIUM | COZZAR / COZAAR | Nomenclature | nom commercial COZZAR / COZAAR | COZZAR / COZAAR est un nom commercial de la DCI Losartan potassium (dénomination commune internationale : Losartan potassium). Nom |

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
| 1 | 41.076 | CLINDAMYCINE | ACNESTOP | Nomenclature | nom commercial ACNESTOP | ACNESTOP est un nom commercial de la DCI clindamycine (dénomination commune internationale : clindamycine). Nomenclature pharmaceu |
| 2 | 39.634 | CLINDAMYCINE | acnestop | Autre document PDF | OCR — pagination non précisée | ACNESTOP 1% (10 mg/ml) : é quivalents en Algerie I DwaDZ s une interface claire sur PC. WPS PDF DwaDZ MedicamentactifV ACNESTOP 1% |
| 3 | 37.758 | CLINDAMYCINE | acnestop | Autre document PDF | OCR — pagination non précisée | substance activedeACNESTOP1%(10MG/ML) La substance active de ACNESTOP 1% (1OMG/ML) est CLINDAMYCINE PHOSPHATE EXPRIME EN .CLINDAMY |
| 4 | 37.100 | CLINDAMYCINE | acnestop | Autre document PDF | 2 | ACNESTOP1%(10mg/ml):équivalentsenAlgerie/DwaDZ IDENTIFICATION REPERES CLINDAMYCINE DCI (Substance PPA PHOSPHATE EXPRIME active) Pr |
| 5 | 35.267 | CLINDAMYCINE | acnestop | Autre document PDF | 4 | ACNESTOP1%(10mg/ml):équivalents enAlgerie/DwaDZ anti-infectieuxpourle préparations anti-acneiques a préparations anti-acnéiques pr |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.893 | CLINDAMYCINE |  | RCP | 9 | BasedeDonneesPubliquedesMedicaments Corynebacterium jeikeium Enterocoques(autres que Enterococcusfaecium) Listeria Nocardiaasteroi |
| 2 | 0.892 | CLINDAMYCINE |  | Autre document PDF | 2 | BasedeDonneesPubliquedesMedicaments clindamycine base → 600 mg sous forme de : phosphate de clindamycine Presentations ↑ > 5 ampou |
| 3 | 0.888 | CLINDAMYCINE |  | Autre document PDF | 3 | BasedeDonneesPubliquedesMedicaments Valeur deI'ASMR Avis Motif deI'évaluation Resume de I'avis Absenced'ameliorationdu service med |
| 4 | 0.883 | CLINDAMYCINE |  | RCP | 12 | BasedeDonneesPubliquedesMedicaments 11.DOSIMETRIE↑ Sans objet. 12.INSTRUCTIONSPOURLAPREPARATIONDES RADIOPHARMACEUTIQUES Sans objet |
| 5 | 0.882 | CLINDAMYCINE |  | RCP | 3 | BasedeDonneesPubliquedesMedicaments L'antibioprophylaxie doit étre de courte durée, le plus souvent limitée a la période per-opéra |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.030 | CLINDAMYCINE | acnestop | Autre document PDF | 2 | ACNESTOP1%(10mg/ml):équivalentsenAlgerie/DwaDZ IDENTIFICATION REPERES CLINDAMYCINE DCI (Substance PPA PHOSPHATE EXPRIME active) Pr |
| 2 | 0.029 | CLINDAMYCINE |  | Autre document PDF | 2 | BasedeDonneesPubliquedesMedicaments clindamycine base → 600 mg sous forme de : phosphate de clindamycine Presentations ↑ > 5 ampou |
| 3 | 0.029 | CLINDAMYCINE |  | Nomenclature | DCI clindamycine | Nomenclature pharmaceutique algérienne — DCI clindamycine (code ATC J01FF01, classe Antibiotiques). Liste des formes pharmaceutiqu |
| 4 | 0.028 | CLINDAMYCINE | acnestop | Autre document PDF | 4 | ACNESTOP1%(10mg/ml):équivalents enAlgerie/DwaDZ anti-infectieuxpourle préparations anti-acneiques a préparations anti-acnéiques pr |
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
| 1 | 20.689 | SPIRONOLACTONE |  | Notice | 5 | ALDACTONE 75 mg, comprimé sécable contient du lactose et du sodium. Si votre médecin vous a informé(e) d'une intolérance à certain |
| 2 | 18.903 | PARACETAMOL | panadol | RCP | 2 | 2 Le paracétamol doit être administré avec précautions dans les situations suivantes :  Contient du paracétamol. Ne pas utiliser  |
| 3 | 18.831 | PIROXICAM |  | RCP | 3 | Page 3 sur 8 Page 3 sur 8 néphrotique et d'insuffisance rénale ont également été rapportés avec le piroxicam pour application loca |
| 4 | 18.804 | PERINDOPRIL | coversyl | Autre document PDF | 2 | COVERSYL10mg:équivalentsenAlgerie/DwaDZ DATES & ENREGISTREMENT Date 2009-08-27 d'enregistrement Date de fin de 2025-07-20 validite |
| 5 | 18.687 | CLINDAMYCINE | acnestop | Autre document PDF | OCR — pagination non précisée | Interactions médicamenteuses Interactions de la substance active avec d'autres médicaments, selon le Thesaurus de I'ANsM (France). |

**Semantic** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.834 | NÉFOPAM |  | Autre document PDF | 4 | Data were recorded and processed using Microsoft® Excel® 2016 (16.0.2566.1000). Descriptive statistics were used, data was present |
| 2 | 0.833 | NÉFOPAM |  | Autre document PDF | 8 | formulation, the gap in regulation regarding oral use of intravenous form, and the established practice based on empirical experie |
| 3 | 0.832 | AMOXICILLINE |  | Autre document PDF | 12 | environment, and/or health care delivery system? 6. What adverse effects have been observed for treatments for which outcomes are  |
| 4 | 0.828 | CÉFIXIME |  | Autre document PDF | 97 | SHEA, Government of Manitoba, and ESCMID. A. S. served as an advisor for Spero; received funding from NIH; and engaged in activity |
| 5 | 0.828 | CÉFIXIME |  | Autre document PDF | 8 | outcomes were assessed at “test of cure (TOC),” usually 5 to 10 days after completion of antibiotics. In clinical practice, patien |

**Hybrid** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.016 | NÉFOPAM |  | Autre document PDF | 4 | Data were recorded and processed using Microsoft® Excel® 2016 (16.0.2566.1000). Descriptive statistics were used, data was present |
| 2 | 0.016 | SPIRONOLACTONE |  | Notice | 5 | ALDACTONE 75 mg, comprimé sécable contient du lactose et du sodium. Si votre médecin vous a informé(e) d'une intolérance à certain |
| 3 | 0.016 | NÉFOPAM |  | Autre document PDF | 8 | formulation, the gap in regulation regarding oral use of intravenous form, and the established practice based on empirical experie |
| 4 | 0.016 | PARACETAMOL | panadol | RCP | 2 | 2 Le paracétamol doit être administré avec précautions dans les situations suivantes :  Contient du paracétamol. Ne pas utiliser  |
| 5 | 0.016 | AMOXICILLINE |  | Autre document PDF | 12 | environment, and/or health care delivery system? 6. What adverse effects have been observed for treatments for which outcomes are  |
