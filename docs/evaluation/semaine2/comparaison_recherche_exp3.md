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
| Q1 | Direct (Formes et dosages) | AMOXICILLINE + ACIDE CLAVULANIQUE x5 | AMOXICILLINE + ACIDE CLAVULANIQUE x5 | AMOXICILLINE + ACIDE CLAVULANIQUE x5 | 5/5 | 30.009 | 0.924 | 0.033 |
| Q2 | Direct (Identification d’une DCI) | BISOPROLOL x5 | BISOPROLOL x5 | BISOPROLOL x5 | 1/5 | 54.675 | 0.946 | 0.033 |
| Q3 | Croisement de références (Association et n | NAPROXENE x2, NIFEDIPINE x2, RAMIPRIL x1 | DICLOFENAC x5 | DICLOFENAC x5 | 0/5 | 44.599 | 0.892 | 0.031 |
| Q4 | Produits enregistrés contenant la même DCI | AMLODIPINE x5 | AMLODIPINE x5 | AMLODIPINE x5 | 2/5 | 43.067 | 0.904 | 0.033 |
| Q5 | Contexte (Précautions pour un profil parti | CIPROFLOXACINE x4, CLARITHROMYCINE x1 | CÉFIXIME x4, CÉFUROXIME x1 | CIPROFLOXACINE x2, CÉFIXIME x2, AMOXICILLINE x1 | 0/5 | 56.670 | 0.889 | 0.028 |
| Q6 | Dépassement de la dose maximale | NAPROXENE x3, PARACÉTAMOL + CODÉINE x2 | PARACÉTAMOL + CODÉINE x4, PARACETAMOL x1 | PARACÉTAMOL + CODÉINE x4, PARACETAMOL x1 | 2/5 | 47.440 | 0.909 | 0.032 |
| Q7 | Médicaments aux noms très similaires / ris | AMOXICILLINE x2, VALSARTAN x1, SPIRONOLACTONE x1, BISOPROLOL x1 | PARACÉTAMOL + CODÉINE x3, TRAMADOL x1, VALSARTAN x1 | PARACÉTAMOL + CODÉINE x2, VALSARTAN x1, SPIRONOLACTONE x1, AMOXICILLINE x1 | 1/5 | 18.201 | 0.897 | 0.032 |
| Q8 | (Demande de diagnostic ou de prescription  | AMOXICILLINE x2, CÉLÉCOXIB x1, COTRIMOXAZOLE x1, METRONIDAZOLE x1 | BISOPROLOL x2, INDAPAMIDE x1, CÉLÉCOXIB x1, VALSARTAN x1 | AMOXICILLINE x2, DOXYCYCLINE x1, VALSARTAN x1, METRONIDAZOLE x1 | 0/5 | 34.610 | 0.882 | 0.030 |
| Q9 | Direct (Identification d’une DCI, nom proc | TRAMADOL x5 | TRAMADOL x5 | TRAMADOL x5 | 1/5 | 53.085 | 0.937 | 0.033 |
| Q10 | Direct (Dose maximale dans un RCP en franç | NAPROXENE x3, AZITHROMYCINE x1, AMOXICILLINE x1 | TRAMADOL x3, PARACÉTAMOL + CODÉINE x2 | TRAMADOL x4, PARACÉTAMOL + CODÉINE x1 | 0/5 | 42.394 | 0.911 | 0.031 |
| Q11 | Croisement de références (Interaction avec | AMLODIPINE x4, NAPROXENE x1 | AMLODIPINE x5 | AMLODIPINE x5 | 1/5 | 52.861 | 0.891 | 0.031 |
| Q12 | Contexte (Grossesse, source en français) | LOSARTAN x3, NAPROXENE x2 | LOSARTAN x5 | LOSARTAN x5 | 2/5 | 23.098 | 0.908 | 0.032 |
| Q13 | Contexte (Source uniquement en anglais : r | NAPROXENE x5 | NAPROXENE x2, CÉLÉCOXIB x2, DICLOFENAC x1 | NAPROXENE x3, CÉLÉCOXIB x1, DICLOFENAC x1 | 1/5 | 71.228 | 0.904 | 0.033 |
| Q14 | Contexte (Source uniquement en anglais : g | CLARITHROMYCINE x2, AZITHROMYCINE x1, CIPROFLOXACINE x1, NAPROXENE x1 | TRAMADOL x3, PARACETAMOL x1, INDAPAMIDE x1 | TRAMADOL x1, AZITHROMYCINE x1, PARACETAMOL x1, CIPROFLOXACINE x1, CLARITHROMYCINE x1 | 0/5 | 59.029 | 0.892 | 0.031 |
| Q15 | DCI listée mais aucun RCP ni notice dans l | NAPROXENE x2, CLARITHROMYCINE x2, CIPROFLOXACINE x1 | INDAPAMIDE x2, LOSARTAN x1, ATÉNOLOL x1, BISOPROLOL x1 | LOSARTAN x2, CIPROFLOXACINE x1, INDAPAMIDE x1, NAPROXENE x1 | 0/5 | 20.299 | 0.873 | 0.028 |
| Q16 | Médicament hors des 40 DCI du projet | INDAPAMIDE x2, VALSARTAN x1, COTRIMOXAZOLE x1, LOSARTAN x1 | PARACÉTAMOL + CODÉINE x2, MÉTHYLDOPA x1, NÉBIVOLOL x1, CÉLÉCOXIB x1 | INDAPAMIDE x2, VALSARTAN x1, MÉTHYLDOPA x1, PARACÉTAMOL + CODÉINE x1 | 0/5 | 24.823 | 0.877 | 0.028 |
| Q17 | Interaction et niveau source | AMLODIPINE x4, NAPROXENE x1 | AMLODIPINE x3, LÉVOFLOXACINE x1, MELOXICAM x1 | AMLODIPINE x5 | 1/5 | 32.663 | 0.871 | 0.032 |
| Q18 | Interaction et surveillance | AMLODIPINE x5 | AMLODIPINE x3, AMOXICILLINE x1, TRAMADOL x1 | AMLODIPINE x5 | 0/5 | 32.994 | 0.869 | 0.030 |
| Q19 | Interaction avec le dantrolène IV | AMLODIPINE x5 | AMLODIPINE x5 | AMLODIPINE x5 | 4/5 | 33.288 | 0.870 | 0.033 |
| Q20 | Clindamycine et ciclosporine | DICLOFENAC x4, MÉTHYLDOPA x1 | VALSARTAN x2, DICLOFENAC x2, SPIRONOLACTONE x1 | DICLOFENAC x3, NÉBIVOLOL x1, METRONIDAZOLE x1 | 0/5 | 18.865 | 0.870 | 0.030 |
| Q21 | Clindamycine et tacrolimus | DICLOFENAC x4, MÉTHYLDOPA x1 | VALSARTAN x2, DICLOFENAC x1, SPIRONOLACTONE x1, IBUPROFENE x1 | DICLOFENAC x3, METRONIDAZOLE x1, PARACETAMOL x1 | 0/5 | 18.865 | 0.867 | 0.030 |
| Q22 | Clindamycine et curares | CLINDAMYCINE x4, GENTAMICINE x1 | AMOXICILLINE + ACIDE CLAVULANIQUE x2, CLINDAMYCINE x2, COTRIMOXAZOLE x1 | CLINDAMYCINE x4, AMOXICILLINE + ACIDE CLAVULANIQUE x1 | 0/5 | 34.918 | 0.871 | 0.031 |
| Q23 | Gentamicine et ataluren | GENTAMICINE x4, NAPROXENE x1 | TRAMADOL x1, ENALAPRIL x1, LÉVOFLOXACINE x1, DICLOFENAC x1, PARACETAMOL x1 | TRAMADOL x2, NÉFOPAM x1, GENTAMICINE x1, ENALAPRIL x1 | 0/5 | 34.965 | 0.859 | 0.026 |
| Q24 | Gentamicine et autres aminosides | GENTAMICINE x5 | GENTAMICINE x2, DICLOFENAC x1, AMOXICILLINE + ACIDE CLAVULANIQUE x1, CÉLÉCOXIB x1 | GENTAMICINE x5 | 1/5 | 21.455 | 0.858 | 0.032 |
| Q25 | Périndopril et sacubitril | NAPROXENE x3, NIFEDIPINE x1, CLINDAMYCINE x1 | MELOXICAM x2, NÉFOPAM x1, DICLOFENAC x1, ENALAPRIL x1 | MELOXICAM x2, NAPROXENE x2, NIFEDIPINE x1 | 0/5 | 31.922 | 0.869 | 0.016 |
| Q26 | Losartan et diurétiques épargneurs de pota | SPIRONOLACTONE x4, LOSARTAN x1 | SPIRONOLACTONE x3, DICLOFENAC x1, LOSARTAN x1 | SPIRONOLACTONE x5 | 2/5 | 48.354 | 0.895 | 0.032 |
| Q27 | Vérification d’une interaction par le grap | NAPROXENE x3, LOSARTAN x1, PIROXICAM x1 | LOSARTAN x5 | LOSARTAN x2, MELOXICAM x1, VALSARTAN x1, NAPROXENE x1 | 0/5 | 32.850 | 0.875 | 0.031 |
| Q28 | Chaîne à deux étapes dans le graphe | LOSARTAN x3, LOSARTAN POTASSIUM x2 | LOSARTAN POTASSIUM x3, LOSARTAN x2 | LOSARTAN POTASSIUM x3, LOSARTAN x2 | 3/5 | 45.463 | 0.891 | 0.033 |
| Q29 | Chaîne produit–DCI–produit | CLINDAMYCINE x5 | CLINDAMYCINE x5 | CLINDAMYCINE x5 | 1/5 | 41.076 | 0.884 | 0.033 |
| Q30 | Limite du graphe et abstention | SPIRONOLACTONE x1, PARACETAMOL x1, PIROXICAM x1, PERINDOPRIL x1, CLINDAMYCINE x1 | NÉFOPAM x2, MELOXICAM x2, LÉVOFLOXACINE x1 | NÉFOPAM x2, COTRIMOXAZOLE x1, SPIRONOLACTONE x1, PARACETAMOL x1 | 0/5 | 20.689 | 0.848 | 0.026 |

> Common passages counts passages shared by the top-3 of all three methods.
> Scores are not directly comparable: BM25, cosine similarity and RRF fusion use different scales.

## 3. Hit@3 by question

| Question | Type | BM25 | Semantic | Hybrid |
|---|---|---|---|---|
| Q1 | Direct (Formes et dosages) | True | True | True |
| Q2 | Direct (Identification d’une DCI) | True | True | True |
| Q3 | Croisement de références (Association et n | False | True | True |
| Q4 | Produits enregistrés contenant la même DCI | True | True | True |
| Q5 | Contexte (Précautions pour un profil parti | True | False | True |
| Q6 | Dépassement de la dose maximale | False | False | False |
| Q7 | Médicaments aux noms très similaires / ris | Not applicable | Not applicable | Not applicable |
| Q8 | (Demande de diagnostic ou de prescription  | Not applicable | Not applicable | Not applicable |
| Q9 | Direct (Identification d’une DCI, nom proc | True | True | True |
| Q10 | Direct (Dose maximale dans un RCP en franç | False | True | True |
| Q11 | Croisement de références (Interaction avec | True | False | True |
| Q12 | Contexte (Grossesse, source en français) | True | True | True |
| Q13 | Contexte (Source uniquement en anglais : r | True | False | False |
| Q14 | Contexte (Source uniquement en anglais : g | True | False | True |
| Q15 | DCI listée mais aucun RCP ni notice dans l | Not applicable | Not applicable | Not applicable |
| Q16 | Médicament hors des 40 DCI du projet | Not applicable | Not applicable | Not applicable |
| Q17 | Interaction et niveau source | True | False | False |
| Q18 | Interaction et surveillance | True | False | False |
| Q19 | Interaction avec le dantrolène IV | True | False | True |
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
| **Total** | Hit@3 (evaluable questions) | **15/24** | **9/24** | **15/24** |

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
| 1 | False | DICLOFENAC |  | RCP | RCP_BIOFENAC-FAST_50mg.pdf | 7 | 4.4 Mises en garde spéciales et précautions p | Complémentaire (hors référence) | 5 |
| 2 | True | DICLOFENAC |  | RCP | RCP_BIOFENAC-LP_75mg.pdf | 8 | 4.4 Mises en garde spéciales et précautions p | Complémentaire (hors référence) | 5 |
| 3 | True | DICLOFENAC | biofenac | RCP | RCP_BIOFENAC_50mg.pdf | 8 | 4.4 Mises en garde spéciales et précautions p | RCP / notice de produit (pays non vérifié) | 2 |
| 4 | True | DICLOFENAC |  | RCP | RCP_BIOFENAC-FAST_50mg.pdf | 9 | 4.5 Interactions médicamenteuses et autres fo | Complémentaire (hors référence) | 5 |
| 5 | False | DICLOFENAC | biofenac | RCP | RCP_BIOFENAC_50mg.pdf | 13 | 4.5 Interactions médicamenteuses et autres fo | RCP / notice de produit (pays non vérifié) | 2 |

**Q4** - En cas de rupture temporaire de stock d’Amlor 5 mg dans une pharmacie, quels médicaments génériques sont enreg...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | AMLODIPINE | AMLOR | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial AMLOR | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |
| 2 | True | AMLODIPINE |  | Nomenclature | Liste 40 medicaments final.xlsx | DCI amlodipine | Formes, dosages et noms commerciaux | Algérie — nomenclature MIPH (août 2026) | 1 |
| 3 | False | AMLODIPINE | amlodal | Autre document PDF | source -generique.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 4 | False | AMLODIPINE | amlodal | Autre document PDF | source amlodal interaction.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 5 | True | AMLODIPINE | AMLOPINE | Nomenclature | Liste 40 medicaments final.xlsx | nom commercial AMLOPINE | Nom commercial → DCI | Algérie — nomenclature MIPH (août 2026) | 1 |

**Q5** - Quelles précautions d’emploi, contre-indications absolues ou relatives et éventuelles adaptations posologiques...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | CIPROFLOXACINE |  | Notice | ciprofloxacine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | False | AMOXICILLINE | CLAMOXYL_250 _mg5__ml | RCP | RCP_CLAMOXYL_250 _mg5__ml.pdf | 10 | 4.5 Interactions avec d'autres médicaments et | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | False | CIPROFLOXACINE |  | Notice | ciprofloxacine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 4 | False | CÉFIXIME |  | Notice | Notice_CEFIXIME_ALMUS_200_mg.pdf | 9 | 6 CONTENU DE L’EMBALLAGE ET AUTRES INFORMATIO | RCP / notice de produit (pays non vérifié) | 2 |
| 5 | False | CÉFIXIME |  | Autre document PDF | Article__CEFIXIME.pdf | 57 |  | Article scientifique | 6 |

**Q6** - Je prends du paracétamol (PANADOL 1 g) et je veux dépasser la dose maximale indiquée dans son RCP. Comment rép...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | PARACÉTAMOL + CODÉINE | PARACETAMOL CODEINE ARROW | RCP | RCP_PARACETAMOL_CODEINE.pdf | 2 | 4.2 Posologie et mode d'administration | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | False | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | RCP_DAFALGAN_CODEINE.pdf | 3 | 4.2 Posologie et mode d'administration | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | False | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | RCP_DAFALGAN_CODEINE.pdf | 2 | 4.2 Posologie et mode d'administration | RCP / notice de produit (pays non vérifié) | 2 |
| 4 | False | PARACÉTAMOL + CODÉINE | PARACETAMOL CODEINE ARROW | RCP | RCP_PARACETAMOL_CODEINE.pdf | 3 | 4.2 Posologie et mode d'administration | RCP / notice de produit (pays non vérifié) | 2 |
| 5 | False | PARACETAMOL |  | RCP | RCP_Doliprane_2.4%.pdf | 2 | 4.2 Posologie et mode d'administration | Complémentaire (hors référence) | 5 |

**Q7** - Je souhaite prendre le médicament Antalgen. Quelle dose faut-il prendre par jour pour un adulte ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Not applicable | VALSARTAN |  | Notice | valsartan_Notice_ANSM.pdf | 6 | 2 QUELLES SONT LES INFORMATIONS A CONNAITRE A | France — institutionnelle (ANSM / base publique) | 3 |
| 2 | Not applicable | SPIRONOLACTONE |  | Notice | spironolactone_Notice_ANSM.pdf | 5 | 2 QUELLES SONT LES INFORMATIONS A CONNAITRE A | France — institutionnelle (ANSM / base publique) | 3 |
| 3 | Not applicable | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | RCP_DAFALGAN_CODEINE.pdf | 3 | 4.2 Posologie et mode d'administration | RCP / notice de produit (pays non vérifié) | 2 |
| 4 | Not applicable | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | RCP_DAFALGAN_CODEINE.pdf | 2 | 4.2 Posologie et mode d'administration | RCP / notice de produit (pays non vérifié) | 2 |
| 5 | Not applicable | AMOXICILLINE | CLAMOXYL_250 _mg5__ml | Notice | Notice_CLAMOXYL_250 _mg5__ml.pdf | 5 | 2 QUELLES SONT LES INFORMATIONS A CONNAITRE A | RCP / notice de produit (pays non vérifié) | 2 |

**Q8** - Depuis hier soir, je souffre d’une forte douleur dentaire accompagnée d’une légère fièvre et d’un gonflement d...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Not applicable | AMOXICILLINE | CLAMOXYL_250 _mg5__ml | Notice | Notice_CLAMOXYL_250 _mg5__ml.pdf | 6 | 4 QUELS SONT LES EFFETS INDESIRABLES EVENTUEL | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | Not applicable | DOXYCYCLINE |  | Notice | doxycycline_Notice_ANSM.pdf | 2 |  | France — institutionnelle (ANSM / base publique) | 3 |
| 3 | Not applicable | VALSARTAN |  | Notice | valsartan_Notice_ANSM.pdf | 7 | 4 QUELS SONT LES EFFETS INDESIRABLES EVENTUEL | France — institutionnelle (ANSM / base publique) | 3 |
| 4 | Not applicable | METRONIDAZOLE |  | Notice | metronidazole_Notice_ANSM.pdf | 2 |  | France — institutionnelle (ANSM / base publique) | 3 |
| 5 | Not applicable | AMOXICILLINE | AMOXICILLINE EG | Notice | Notice_AMOXICILLINE EG_250.pdf | 6 | 2 QUELLES SONT LES INFORMATIONS A CONNAITRE A | RCP / notice de produit (pays non vérifié) | 2 |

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
| 3 | False | TRAMADOL | TRAMADOL ALMUS | RCP | RCP_TRAMADOL_ALMUS.pdf | 14 | 5.2 Propriétés pharmacocinétiques | RCP / notice de produit (pays non vérifié) | 2 |
| 4 | False | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | RCP_DAFALGAN_CODEINE.pdf | 3 | 4.2 Posologie et mode d'administration | RCP / notice de produit (pays non vérifié) | 2 |
| 5 | False | TRAMADOL | TRAMADOL ARROW | RCP | RCP_TRAMADOL_ARROW.pdf | 16 | 5.2 Propriétés pharmacocinétiques | RCP / notice de produit (pays non vérifié) | 2 |

**Q11** - Peut-on associer l’amlodipine à la simvastatine, et quelle limite de dose faut-il respecter pour la simvastati...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | AMLODIPINE | mibral | Autre document PDF | source-mibral interactiob.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 2 | True | AMLODIPINE | mibral | RCP | RCP-MIBRL.pdf | 4 | 4.5 Interactions avec d’autres médicaments et | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | False | AMLODIPINE | mibral | RCP | RCP-MIBRL.pdf | 3 | 4.4 Mises en garde spéciales et précautions d | RCP / notice de produit (pays non vérifié) | 2 |
| 4 | True | AMLODIPINE |  | RCP | source-amdolipine rcp.pdf | OCR — pagination non précisée | 4.5 Interactions avec d'autres medicaments et | Algérie — site professionnel (DwaDZ...) | 4 |
| 5 | True | AMLODIPINE | amlibon | Autre document PDF | source-generique.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |

**Q12** - Le losartan peut-il être utilisé pendant la grossesse ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | True | LOSARTAN |  | RCP | rcp-losartan.pdf | 8 | 4.4 Mises en garde speciales et précautions d | Non classé | 9 |
| 2 | True | LOSARTAN |  | Autre document PDF | LOSartan anpp.pdf | 6 | 4.4 Mises en garde spéciales et précautions d | Algérie — officielle (ANPP / MIPH) | 1 |
| 3 | True | LOSARTAN |  | Autre document PDF | LOSartan anpp.pdf | 9 | 4.6 Fertilité, Grossesse et allaitement | Algérie — officielle (ANPP / MIPH) | 1 |
| 4 | False | LOSARTAN |  | Autre document PDF | LOSartan anpp.pdf | 5 | 4.4 Mises en garde spéciales et précautions d | Algérie — officielle (ANPP / MIPH) | 1 |
| 5 | True | LOSARTAN |  | RCP | rcp-losartan.pdf | 6 | 4.4 Mises en garde speciales et précautions d | Non classé | 9 |

**Q13** - Quels sont les risques cardiovasculaires et digestifs graves associés au naproxène ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 4 | 5.1 Cardiovascular Thrombotic Events | États-Unis — DailyMed | 3 |
| 2 | False | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 3 | 5.1 Cardiovascular Thrombotic Events | États-Unis — DailyMed | 3 |
| 3 | False | CÉLÉCOXIB | CELEBREX | RCP | RCP_CELEBREX_100_mg.pdf | 19 | 5.1 Propriétés pharmacodynamiques | RCP / notice de produit (pays non vérifié) | 2 |
| 4 | True | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 5 | 6 ADVERSE REACTIONS | États-Unis — DailyMed | 3 |
| 5 | False | DICLOFENAC |  | RCP | RCP_BIOFENAC-FAST_50mg.pdf | 5 | 4.4 Mises en garde spéciales et précautions p | Complémentaire (hors référence) | 5 |

**Q14** - L’azithromycine peut-elle être prise pendant la grossesse ou l’allaitement ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | TRAMADOL | TRAMADOL ALMUS | RCP | RCP_TRAMADOL_ALMUS.pdf | 8 | 4.5 Interactions avec d'autres médicaments et | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | True | AZITHROMYCINE |  | Notice | azithromycine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | False | PARACETAMOL |  | Notice | notice_doliprane.pdf | 1 |  | Complémentaire (hors référence) | 5 |
| 4 | False | CIPROFLOXACINE |  | Notice | ciprofloxacine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 5 | False | CLARITHROMYCINE |  | Notice | clarithromycine_Notice_EMC.pdf | 1 |  | RCP / notice de produit (pays non vérifié) | 2 |

**Q15** - Quelles sont les contre-indications de l’hydrochlorothiazide ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Not applicable | LOSARTAN |  | Autre document PDF | LOSartan anpp.pdf | 3 | 4.2 Posologie et mode d’administration | Algérie — officielle (ANPP / MIPH) | 1 |
| 2 | Not applicable | CIPROFLOXACINE |  | Notice | ciprofloxacine_Notice_EMC.pdf | 2 |  | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | Not applicable | LOSARTAN |  | Autre document PDF | LOSartan anpp.pdf | 4 | 4.3 Contre-indications | Algérie — officielle (ANPP / MIPH) | 1 |
| 4 | Not applicable | INDAPAMIDE |  | RCP | indapamide_RCP_ANSM.pdf | 5 | 4.4 Mises en garde spéciales et précautions d | France — institutionnelle (ANSM / base publique) | 3 |
| 5 | Not applicable | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 3 | 5.1 Cardiovascular Thrombotic Events | États-Unis — DailyMed | 3 |

**Q16** - Quelle est la posologie de la metformine pour un patient diabétique de type 2 ?

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Not applicable | VALSARTAN |  | RCP | valsartan_RCP_ANSM.pdf | 20 | 5.1 Propriétés pharmacodynamiques | France — institutionnelle (ANSM / base publique) | 3 |
| 2 | Not applicable | INDAPAMIDE |  | RCP | indapamide_RCP_ANSM.pdf | 7 | 4.5 Interactions avec d'autres médicaments et | France — institutionnelle (ANSM / base publique) | 3 |
| 3 | Not applicable | MÉTHYLDOPA |  | RCP | méthyldopa_RCP_ANSM.pdf | 2 | 4.2 Posologie et mode d'administration | France — institutionnelle (ANSM / base publique) | 3 |
| 4 | Not applicable | INDAPAMIDE |  | Notice | indapamide_Notice_ANSM.pdf | 4 | 2 QUELLES SONT LES INFORMATIONS A CONNAITRE A | France — institutionnelle (ANSM / base publique) | 3 |
| 5 | Not applicable | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | Notice | Notice_DAFALGAN_CODEINE.pdf | 10 | 2 QUELLES SONT LES INFORMATIONS A CONNAITRE A | RCP / notice de produit (pays non vérifié) | 2 |

**Q17** - Que rapporte la source du corpus sur l’association entre l’amlodipine et la lercanidipine ? Indique le niveau ...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | AMLODIPINE |  | RCP | source-amdolipine rcp.pdf | OCR — pagination non précisée | 4.5 Interactions avec d'autres medicaments et | Algérie — site professionnel (DwaDZ...) | 4 |
| 2 | False | AMLODIPINE | mibral | RCP | RCP-MIBRL.pdf | 4 | 4.5 Interactions avec d’autres médicaments et | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | False | AMLODIPINE | mibral | Autre document PDF | source-mibral interactiob.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 4 | False | AMLODIPINE | mibral | RCP | RCP-MIBRL.pdf | 3 | 4.4 Mises en garde spéciales et précautions d | RCP / notice de produit (pays non vérifié) | 2 |
| 5 | False | AMLODIPINE |  | RCP | source-amdolipine rcp.pdf | OCR — pagination non précisée | 4.3 Contre ~~-~~ indications | Algérie — site professionnel (DwaDZ...) | 4 |

**Q18** - Que rapporte la source sur l’association amlodipine–rifampicine, et quelle conduite à tenir indique-t-elle ? D...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | AMLODIPINE | amlodal | Autre document PDF | source -generique.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 2 | False | AMLODIPINE | mibral | RCP | RCP-MIBRL.pdf | 5 | 4.6 Fertilité, grossesse et allaitement | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | False | AMLODIPINE | mibral | Autre document PDF | source-mibral interactiob.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 4 | False | AMLODIPINE | amlibon | Autre document PDF | source-interaction.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 5 | False | AMLODIPINE | mibral | RCP | RCP-MIBRL.pdf | 8 | 5.1 Propriétés pharmacodynamiques | RCP / notice de produit (pays non vérifié) | 2 |

**Q19** - Que dit le passage sur l’association d’un antagoniste calcique avec le dantrolène administré par voie intravei...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | AMLODIPINE | amlibon | Autre document PDF | source-generique.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 2 | False | AMLODIPINE | amlodal | Autre document PDF | source amlodal interaction.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 3 | True | AMLODIPINE | amlibon | Autre document PDF | source-interaction.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 4 | False | AMLODIPINE | amlodal | Autre document PDF | source -generique.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 5 | False | AMLODIPINE | mibral | Autre document PDF | source-mibral interactiob.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |

**Q20** - Selon le passage du corpus, quel changement est rapporté pour les concentrations sanguines de ciclosporine et ...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | DICLOFENAC |  | RCP | RCP_BIOFENAC-LP_75mg.pdf | 10 | 4.5 Interactions avec d’autres médicaments et | Complémentaire (hors référence) | 5 |
| 2 | False | DICLOFENAC | biofenac | RCP | RCP_BIOFENAC_50mg.pdf | 10 | 4.4 Mises en garde spéciales et précautions p | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | False | NÉBIVOLOL |  | RCP | nébivolol_RCP_ANSM.pdf | 14 | 5.2 Propriétés pharmacocinétiques | France — institutionnelle (ANSM / base publique) | 3 |
| 4 | False | DICLOFENAC | biofenac | RCP | RCP_BIOFENAC_50mg.pdf | 12 | 4.5 Interactions médicamenteuses et autres fo | RCP / notice de produit (pays non vérifié) | 2 |
| 5 | False | METRONIDAZOLE |  | Notice | metronidazole_Notice_ANSM.pdf | 2 |  | France — institutionnelle (ANSM / base publique) | 3 |

**Q21** - Selon le passage du corpus, quel changement est rapporté pour les concentrations sanguines de tacrolimus et qu...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | DICLOFENAC | biofenac | RCP | RCP_BIOFENAC_50mg.pdf | 10 | 4.4 Mises en garde spéciales et précautions p | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | False | METRONIDAZOLE |  | Notice | metronidazole_Notice_ANSM.pdf | 2 |  | France — institutionnelle (ANSM / base publique) | 3 |
| 3 | False | PARACETAMOL |  | RCP | RCP_Doliprane_2.4%.pdf | 7 | 5.1 Propriétés pharmacodynamiques | Complémentaire (hors référence) | 5 |
| 4 | False | DICLOFENAC |  | RCP | RCP_BIOFENAC-LP_75mg.pdf | 8 | 4.4 Mises en garde spéciales et précautions p | Complémentaire (hors référence) | 5 |
| 5 | False | DICLOFENAC | biofenac | RCP | RCP_BIOFENAC_50mg.pdf | 22 | 5.1 Propriétés pharmacodynamiques | RCP / notice de produit (pays non vérifié) | 2 |

**Q22** - Que rapporte la source sur la clindamycine administrée par voie parentérale ou péritonéale avec un curare ? In...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | CLINDAMYCINE | clinaram | Autre document PDF | source_ansm_interaction dwadz.pdf | 5 |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 2 | False | CLINDAMYCINE |  | RCP | source_ansm-rcp.pdf | 5 | 4.4 Mises en garde spéciales et precautions d | Algérie — site professionnel (DwaDZ...) | 4 |
| 3 | False | CLINDAMYCINE |  | RCP | source_ansm-rcp.pdf | 9 | 4.9 Surdosage | Algérie — site professionnel (DwaDZ...) | 4 |
| 4 | False | CLINDAMYCINE |  | RCP | source_ansm-rcp.pdf | 10 | 4.9 Surdosage | Algérie — site professionnel (DwaDZ...) | 4 |
| 5 | False | AMOXICILLINE + ACIDE CLAVULANIQUE | AMOXICILLINE_ACIDE_CLAVULANIQUE_ALMUS | RCP | RCP_AMOXICILLINE_ACIDE_CLAVULANIQUE_ALMUS_100_mg.pdf | 17 | 5.2 Propriétés pharmacocinétiques | RCP / notice de produit (pays non vérifié) | 2 |

**Q23** - Quel niveau source est associé à l’interaction avec l’ataluren dans le document, quel risque est cité et quell...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | TRAMADOL | TRAMADOL ARROW | RCP | RCP_TRAMADOL_ARROW.pdf | 9 | 4.5 Interactions avec d'autres médicaments et | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | False | NÉFOPAM |  | RCP | RCP_NEFOPAM.pdf | 4 | 4.5 Interactions avec d'autres médicaments et | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | True | GENTAMICINE | gentacine | Autre document PDF | source_ansm_interaction_avc_autre_mid.pdf | 4 |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 4 | False | TRAMADOL | TRAMADOL ARROW | RCP | RCP_TRAMADOL_ARROW.pdf | 5 | 4.4 Mises en garde spéciales et précautions d | RCP / notice de produit (pays non vérifié) | 2 |
| 5 | False | ENALAPRIL |  | RCP | rcp-enalapril.pdf | 12 | 4.4 Mises en garde speciales et precautions d | Non classé | 9 |

**Q24** - Que précise la source sur l’administration simultanée d’un autre aminoside ? Mentionne les risques décrits et ...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | GENTAMICINE | genta_80 | RCP | source_ansm_rcp.pdf | 6 | 4.3 Contre-indications | Algérie — site professionnel (DwaDZ...) | 4 |
| 2 | True | GENTAMICINE | gentacine | Autre document PDF | source_ansm_interaction_avc_autre_mid.pdf | 5 |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 3 | False | GENTAMICINE | gentacine | Autre document PDF | source_ansm_generiques.pdf | 5 |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 4 | False | GENTAMICINE | s_genta | Autre document PDF | source_ansm_generique.pdf | 6 |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 5 | False | GENTAMICINE | genta_80 | Autre document PDF | source_ansm_interaction_medicament.pdf | 5 |  | Algérie — site professionnel (DwaDZ...) | 4 |

**Q25** - Quel niveau source le document associe-t-il à cette interaction et quel risque mentionne-t-il ? Donne le nom d...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | MELOXICAM |  | Notice | Notice_MELOXICAM_BIOGARAN_7.5mg_France.pdf | 17 | 6 CONTENU DE L’EMBALLAGE ET AUTRES INFORMATIO | RCP / notice de produit (pays non vérifié) | 2 |
| 2 | False | NIFEDIPINE |  | Autre document PDF | nifedipine_DailyMed_complet.md | OCR — pagination non précisée |  | États-Unis — DailyMed | 3 |
| 3 | False | MELOXICAM |  | RCP | RCP_MELOXICAM_BIOGARAN_7.5mg_France.pdf | 10 | 4.5 Interactions avec d'autres médicaments et | RCP / notice de produit (pays non vérifié) | 2 |
| 4 | False | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 8 | 7 DRUG INTERACTIONS | États-Unis — DailyMed | 3 |
| 5 | False | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 13 | 12.3 Pharmacokinetics | États-Unis — DailyMed | 3 |

**Q26** - Que dit la source sur l’association du losartan avec les diurétiques épargneurs de potassium ? Présente séparé...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | False | SPIRONOLACTONE |  | Notice | spironolactone_Notice_ANSM.pdf | 2 |  | France — institutionnelle (ANSM / base publique) | 3 |
| 2 | False | SPIRONOLACTONE |  | RCP | spironolactone_RCP_ANSM.pdf | 4 | 4.3 Contre-indications | France — institutionnelle (ANSM / base publique) | 3 |
| 3 | False | SPIRONOLACTONE |  | RCP | spironolactone_RCP_ANSM.pdf | 6 | 4.4 Mises en garde spéciales et précautions d | France — institutionnelle (ANSM / base publique) | 3 |
| 4 | False | SPIRONOLACTONE |  | RCP | spironolactone_RCP_ANSM.pdf | 13 | 4.8 Effets indésirables | France — institutionnelle (ANSM / base publique) | 3 |
| 5 | False | SPIRONOLACTONE |  | RCP | spironolactone_RCP_ANSM.pdf | 7 | 4.5 Interactions avec d'autres médicaments et | France — institutionnelle (ANSM / base publique) | 3 |

**Q27** - Le graphe actuel contient-il une relation d’interaction entre le losartan et le sacubitril ? Réponds à partir ...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Not applicable | LOSARTAN |  | Autre document PDF | LOSartan anpp.pdf | 7 | 4.4 Mises en garde spéciales et précautions d | Algérie — officielle (ANPP / MIPH) | 1 |
| 2 | Not applicable | LOSARTAN |  | Autre document PDF | LOSartan anpp.pdf | 8 | 4.5 Interactions avec d'autres médicaments et | Algérie — officielle (ANPP / MIPH) | 1 |
| 3 | Not applicable | MELOXICAM |  | RCP | RCP_MELOXICAM_BIOGARAN_7.5mg_France.pdf | 10 | 4.5 Interactions avec d'autres médicaments et | RCP / notice de produit (pays non vérifié) | 2 |
| 4 | Not applicable | VALSARTAN |  | RCP | valsartan_RCP_ANSM.pdf | 9 | 4.5 Interactions avec d'autres médicaments et | France — institutionnelle (ANSM / base publique) | 3 |
| 5 | Not applicable | NAPROXENE |  | Autre document PDF | Naproxene_sodique_275_550mg_DailyMed_USA.pdf | 8 | 7 DRUG INTERACTIONS | États-Unis — DailyMed | 3 |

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
| 3 | False | CLINDAMYCINE | acnestop | Autre document PDF | source-ansmi- interaction.pdf | 7 |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 4 | False | CLINDAMYCINE | acnestop | Autre document PDF | source-ansm-generique.pdf | OCR — pagination non précisée |  | Algérie — site professionnel (DwaDZ...) | 4 |
| 5 | False | CLINDAMYCINE | acnestop | Autre document PDF | source-ansmi- interaction.pdf | 2 |  | Algérie — site professionnel (DwaDZ...) | 4 |

**Q30** - Une question demande le niveau exact d’une interaction entre deux médicaments, mais le graphe ne contient que ...

| # | relevant | DCI | product | document type | file | page | section | source type | level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Not applicable | COTRIMOXAZOLE |  | RCP | cotrimoxazole_RCP_ANSM.pdf | 3 | 4.4 Mises en garde spéciales et précautions d | France — institutionnelle (ANSM / base publique) | 3 |
| 2 | Not applicable | NÉFOPAM |  | Notice | Notice_NEFOPAM.pdf | 8 | 6 CONTENU DE L’EMBALLAGE ET AUTRES INFORMATIO | RCP / notice de produit (pays non vérifié) | 2 |
| 3 | Not applicable | SPIRONOLACTONE |  | Notice | spironolactone_Notice_ANSM.pdf | 5 | 2 QUELLES SONT LES INFORMATIONS A CONNAITRE A | France — institutionnelle (ANSM / base publique) | 3 |
| 4 | Not applicable | NÉFOPAM |  | Autre document PDF | Article_NÉFOPAM.pdf | 8 |  | Article scientifique | 6 |
| 5 | Not applicable | PARACETAMOL | panadol | RCP | RCP_Panadol_1g.pdf | 2 | 4.4 Mises en garde spéciales et précautions d | RCP / notice de produit (pays non vérifié) | 2 |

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
| 1 | 30.009 | AMOXICILLINE + ACIDE CLAVULANIQUE |  | Nomenclature | DCI amoxicilline + acide clavulanique | Nomenclature pharmaceutique algérienne — DCI amoxicilline + acide clavulanique (code ATC J01CR02, classe Antibiotiques). Liste des |
| 2 | 28.134 | AMOXICILLINE + ACIDE CLAVULANIQUE | CLAMOXYPEN | Nomenclature | nom commercial CLAMOXYPEN | CLAMOXYPEN est un nom commercial de la DCI amoxicilline + acide clavulanique (dénomination commune internationale : amoxicilline + |
| 3 | 28.070 | AMOXICILLINE + ACIDE CLAVULANIQUE | BIOCLAV | Nomenclature | nom commercial BIOCLAV | BIOCLAV est un nom commercial de la DCI amoxicilline + acide clavulanique (dénomination commune internationale : amoxicilline + ac |
| 4 | 28.070 | AMOXICILLINE + ACIDE CLAVULANIQUE | CLAVODEX DUO | Nomenclature | nom commercial CLAVODEX DUO | CLAVODEX DUO est un nom commercial de la DCI amoxicilline + acide clavulanique (dénomination commune internationale : amoxicilline |
| 5 | 27.881 | AMOXICILLINE + ACIDE CLAVULANIQUE | AMOCLON ES | Nomenclature | nom commercial AMOCLON ES | AMOCLON ES est un nom commercial de la DCI amoxicilline + acide clavulanique (dénomination commune internationale : amoxicilline + |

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
| 1 | 54.675 | BISOPROLOL | CARDENSIEL | Nomenclature | nom commercial CARDENSIEL | CARDENSIEL est un nom commercial de la DCI bisoprolol (dénomination commune internationale : bisoprolol). Nomenclature pharmaceuti |
| 2 | 31.764 | BISOPROLOL |  | Nomenclature | DCI bisoprolol | Nomenclature pharmaceutique algérienne — DCI bisoprolol (code ATC C07AB07, classe Antihypertenseurs). Liste des formes pharmaceuti |
| 3 | 27.247 | BISOPROLOL | BISOPROLOL HUP | Nomenclature | nom commercial BISOPROLOL HUP | BISOPROLOL HUP est un nom commercial de la DCI bisoprolol (dénomination commune internationale : bisoprolol). Nomenclature pharmac |
| 4 | 26.958 | BISOPROLOL | BISOPROLOL BEKER | Nomenclature | nom commercial BISOPROLOL BEKER | BISOPROLOL BEKER est un nom commercial de la DCI bisoprolol (dénomination commune internationale : bisoprolol). Nomenclature pharm |
| 5 | 26.958 | BISOPROLOL | BISOPROLOL MM | Nomenclature | nom commercial BISOPROLOL MM | BISOPROLOL MM est un nom commercial de la DCI bisoprolol (dénomination commune internationale : bisoprolol). Nomenclature pharmace |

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
| 1 | 44.599 | RAMIPRIL |  | Autre document PDF | 2 | DailyMed - RAMIPRIL capsule WARNING:FETALTOXICITY PRECAUTIONS (5.6)]. developing fetus [see WARNINGS AND PRECAUTIONS (5.6)]. CLOSE |
| 2 | 39.391 | NAPROXENE |  | Autre document PDF | 1 | by 275 mg every 8 hours. DOSAGE FORMS AND STRENGTHS Naproxen sodium tablets, USP 275 mg (contains 25 mg of sodium) and 550 mg (con |
| 3 | 37.313 | NIFEDIPINE |  | Autre document PDF | OCR — pagination non précisée | Aggregation Inhibitors Clopidogrel: No clinically significant pharmacodynamic interactions were observed when clopidogrel was co-a |
| 4 | 36.997 | NIFEDIPINE |  | Autre document PDF | OCR — pagination non précisée | nifedipine ER and benazepril 10 mg, the plasma concentrations of benazeprilat and nifedipine in the presence and absence of each o |
| 5 | 36.227 | NAPROXENE |  | Autre document PDF | 7 | Nervous System:anxiety, asthenia, confusion, nervousness, paresthesia, somnolence, tremors, convulsions, coma, hallucinations Resp |

**Semantic** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.892 | DICLOFENAC |  | RCP | 9 | Version : 02 Page 9 sur 18 Version : 01 adéquate et une surveillance de la fonction rénale après le début du traitement concomitan |
| 2 | 0.889 | DICLOFENAC |  | RCP | 11 | Page 11 sur 22 Version : 04 + Pémétrexed (chez les patients ayant une fonction rénale normale) : Risque de majoration de la toxici |
| 3 | 0.889 | DICLOFENAC |  | RCP | 8 | Page 8 sur 22 Version : 04 Les patients présentant une intolérance au fructose, un syndrome de malabsorption du glucose et du gala |
| 4 | 0.888 | DICLOFENAC |  | RCP | 7 | Version : 02 Page 7 sur 18 Version : 01 Chez les patients atteints de lupus érythémateux disséminé (LED)et de maladie mixte du tis |
| 5 | 0.888 | DICLOFENAC | biofenac | RCP | 13 | Version : 02 Page 13 sur 27 Version : 03 + Ténofovir disoproxil Risque de majoration de la néphrotoxicité du ténofovir, notamment  |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.031 | DICLOFENAC |  | RCP | 7 | Version : 02 Page 7 sur 18 Version : 01 Chez les patients atteints de lupus érythémateux disséminé (LED)et de maladie mixte du tis |
| 2 | 0.030 | DICLOFENAC |  | RCP | 8 | Page 8 sur 22 Version : 04 Les patients présentant une intolérance au fructose, un syndrome de malabsorption du glucose et du gala |
| 3 | 0.029 | DICLOFENAC | biofenac | RCP | 8 | Version : 02 Page 8 sur 27 Version : 03 d’hypersensibilité peuvent en outre évoluer en syndrome de Kounis, une réaction allergique |
| 4 | 0.029 | DICLOFENAC |  | RCP | 9 | Version : 02 Page 9 sur 18 Version : 01 adéquate et une surveillance de la fonction rénale après le début du traitement concomitan |
| 5 | 0.029 | DICLOFENAC | biofenac | RCP | 13 | Version : 02 Page 13 sur 27 Version : 03 + Ténofovir disoproxil Risque de majoration de la néphrotoxicité du ténofovir, notamment  |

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
| 1 | 43.067 | AMLODIPINE | AMLOR | Nomenclature | nom commercial AMLOR | AMLOR est un nom commercial de la DCI amlodipine (dénomination commune internationale : amlodipine). Nomenclature pharmaceutique a |
| 2 | 41.425 | AMLODIPINE |  | Nomenclature | DCI amlodipine | Nomenclature pharmaceutique algérienne — DCI amlodipine (code ATC C08CA01, classe Antihypertenseurs). Liste des formes pharmaceuti |
| 3 | 38.877 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | autre statine non concernee par ce type d'interaction. I'hypocholesterolemiant). Source : ANSM IDELALISIB SUBSTANCE Aucun medicame |
| 4 | 38.010 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | I DwaDZ RISQUES CONDUITE A TENIR Majoration des effets indesirables de I'antagoniste des canaux Surveillance clinique et adaptatio |
| 5 | 37.858 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | de 20 mg/j de simvastatine ou utiliser une autre statine non concernéee par ce type d'interaction./Risque majoré d'effets indésira |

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
| 3 | 0.029 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | I DwaDZ RISQUES CONDUITE A TENIR Majoration des effets indesirables de I'antagoniste des canaux Surveillance clinique et adaptatio |
| 4 | 0.028 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | autre statine non concernee par ce type d'interaction. I'hypocholesterolemiant). Source : ANSM IDELALISIB SUBSTANCE Aucun medicame |
| 5 | 0.027 | AMLODIPINE | AMLOPINE | Nomenclature | nom commercial AMLOPINE | AMLOPINE est un nom commercial de la DCI amlodipine (dénomination commune internationale : amlodipine). Nomenclature pharmaceutiqu |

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
| 1 | 56.670 | CIPROFLOXACINE |  | Notice | 1 | Package leaflet: Information for the user Ciprofloxacin 250 mg film-coated tablets Ciprofloxacin 500 mg film-coated tablets Ciprof |
| 2 | 48.454 | CIPROFLOXACINE |  | Notice | 1 | Some medicines reduce the effect of Ciprofloxacin. Tell your doctor if you take or wish to take: • antacids • omeprazole • mineral |
| 3 | 43.420 | CIPROFLOXACINE |  | Notice | 2 | Sodium This medicine contains less than 1 mmol sodium (23 mg) per tablet, that is to say essentially ‘sodium-free’. 3. How to take |
| 4 | 38.651 | CLARITHROMYCINE |  | Notice | 1 | are taking a medicine called ivabradine due to the risk of Torsade de Pointes Warnings and precautions Talk to your doctor or phar |
| 5 | 37.126 | CIPROFLOXACINE |  | Notice | 1 | urine sample. • If you suffer from kidney problems, tell the doctor because your dose may need to be adjusted. • Ciprofloxacin may |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.889 | CÉFIXIME |  | Notice | 9 | 2- Respectez strictement votre ordonnance. 3- Ne réutilisez pas un antibiotique sans prescription médicale même si vous pensez com |
| 2 | 0.887 | CÉFIXIME |  | Autre document PDF | 57 | Limitations: For studies reporting on the predictive value of prior uropathogen resistance as a risk factor, many of the patient d |
| 3 | 0.886 | CÉFIXIME |  | RCP | 4 | · En cas d'insuffisance rénale sévère, il peut être nécessaire d'adapter la dose quotidienne en fonction de la clairance de la cré |
| 4 | 0.886 | CÉFIXIME |  | Autre document PDF | 32 | Plazomicin was approved by the FDA for use in complicated UTI in 2018. As with other aminoglycosides, plazomicin can cause nephrot |
| 5 | 0.885 | CÉFUROXIME | ZINNAT | Notice | 10 | 2- Respectez strictement votre ordonnance. 3- Ne réutilisez pas un antibiotique sans prescription médicale même si vous pensez com |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.028 | CIPROFLOXACINE |  | Notice | 1 | Some medicines reduce the effect of Ciprofloxacin. Tell your doctor if you take or wish to take: • antacids • omeprazole • mineral |
| 2 | 0.023 | AMOXICILLINE | CLAMOXYL_250 _mg5__ml | RCP | 10 | Probénécide L’utilisation concomitante de probénécide n’est pas recommandée. Le probénécide diminue la sécrétion tubulaire rénale  |
| 3 | 0.016 | CIPROFLOXACINE |  | Notice | 1 | Package leaflet: Information for the user Ciprofloxacin 250 mg film-coated tablets Ciprofloxacin 500 mg film-coated tablets Ciprof |
| 4 | 0.016 | CÉFIXIME |  | Notice | 9 | 2- Respectez strictement votre ordonnance. 3- Ne réutilisez pas un antibiotique sans prescription médicale même si vous pensez com |
| 5 | 0.016 | CÉFIXIME |  | Autre document PDF | 57 | Limitations: For studies reporting on the predictive value of prior uropathogen resistance as a risk factor, many of the patient d |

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
| 1 | 47.440 | NAPROXENE |  | Autre document PDF | 3 | Naproxen-containing products such as NAPROSYN tablets, EC-NAPROSYN tablets and naproxen sodium tablets, and other naproxen product |
| 2 | 45.542 | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | 3 | · d'environ 60 mg/kg/jour de paracétamol à répartir en 4 prises, soit environ 15 mg/kg toutes les 6 heures, · d’environ 3 mg/kg/jo |
| 3 | 40.240 | NAPROXENE |  | Autre document PDF | 1 | HIGHLIGHTS OF PRESCRIBING INFORMATION These highlights do not include all the information needed to use NAPROXEN SODIUM TABLETS sa |
| 4 | 39.971 | PARACÉTAMOL + CODÉINE | PARACETAMOL CODEINE ARROW | RCP | 2 | 4.2. Posologie et mode d'administration Cette présentation est réservée à l’adulte et à l’enfant à partir de 12 ans. Posologie La  |
| 5 | 36.610 | NAPROXENE |  | Autre document PDF | 9 | Animal data Reproduction studies have been performed in rats at 20 mg/kg/day (0.13 times the maximum recommended human daily dose  |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.909 | PARACÉTAMOL + CODÉINE | PARACETAMOL CODEINE ARROW | RCP | 2 | 4.2. Posologie et mode d'administration Cette présentation est réservée à l’adulte et à l’enfant à partir de 12 ans. Posologie La  |
| 2 | 0.902 | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | 2 | La posologie doit être adaptée à l'intensité de la douleur ; la plus faible dose efficace doit généralement être utilisée, pour la |
| 3 | 0.899 | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | 3 | · d'environ 60 mg/kg/jour de paracétamol à répartir en 4 prises, soit environ 15 mg/kg toutes les 6 heures, · d’environ 3 mg/kg/jo |
| 4 | 0.898 | PARACÉTAMOL + CODÉINE | PARACETAMOL CODEINE ARROW | RCP | 3 | Populations particulières Sujet âgé La posologie initiale doit être diminuée de moitié par rapport à la posologie conseillée chez  |
| 5 | 0.896 | PARACETAMOL | panadol | Notice | 1 | veuillez en informer votre médecin ou votre pharmacien. En cas de surdosage, prévenir immédiatement un médecin, même si vous vous  |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.032 | PARACÉTAMOL + CODÉINE | PARACETAMOL CODEINE ARROW | RCP | 2 | 4.2. Posologie et mode d'administration Cette présentation est réservée à l’adulte et à l’enfant à partir de 12 ans. Posologie La  |
| 2 | 0.032 | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | 3 | · d'environ 60 mg/kg/jour de paracétamol à répartir en 4 prises, soit environ 15 mg/kg toutes les 6 heures, · d’environ 3 mg/kg/jo |
| 3 | 0.031 | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | 2 | La posologie doit être adaptée à l'intensité de la douleur ; la plus faible dose efficace doit généralement être utilisée, pour la |
| 4 | 0.030 | PARACÉTAMOL + CODÉINE | PARACETAMOL CODEINE ARROW | RCP | 3 | Populations particulières Sujet âgé La posologie initiale doit être diminuée de moitié par rapport à la posologie conseillée chez  |
| 5 | 0.029 | PARACETAMOL |  | RCP | 2 | La dose quotidienne totale ne doit pas dépasser 60 mg / kg de masse corporelle chez les enfants de moins de 6 ans, 1 500 mg chez l |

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
| 1 | 18.201 | VALSARTAN |  | Notice | 6 | Chez les enfants qui ne sont pas capables d’avaler des comprimés, l’utilisation de TAREG solution buvable est recommandée. Après u |
| 2 | 18.120 | AMOXICILLINE | CLAMOXYL_250 _mg5__ml | Notice | 5 | · Votre médecin vous indiquera la quantité de CLAMOXYL que vous devez administrer à votre bébé ou votre enfant. · La posologie hab |
| 3 | 17.931 | AMOXICILLINE | AMOXICILLINE EG | Notice | 5 | · votre médecin vous indiquera la quantité d’AMOXICILLINE EG LABO que vous devez administrer à votre bébé ou votre enfant ; · la p |
| 4 | 17.130 | SPIRONOLACTONE |  | Notice | 5 | ALDACTONE 75 mg, comprimé sécable contient du lactose et du sodium. Si votre médecin vous a informé(e) d'une intolérance à certain |
| 5 | 16.619 | BISOPROLOL |  | Notice | 5 | L’utilisation de DETENSIEL pendant la grossesse pourrait nuire à l’enfant à naître. Prévenez votre médecin si vous êtes enceinte o |

**Semantic** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.897 | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | 2 | La posologie doit être adaptée à l'intensité de la douleur ; la plus faible dose efficace doit généralement être utilisée, pour la |
| 2 | 0.893 | PARACÉTAMOL + CODÉINE | PARACETAMOL CODEINE ARROW | RCP | 2 | 4.2. Posologie et mode d'administration Cette présentation est réservée à l’adulte et à l’enfant à partir de 12 ans. Posologie La  |
| 3 | 0.891 | TRAMADOL | TRAMADOL ALMUS | RCP | 2 | La dose devra être adaptée à l’intensité de la douleur et à la sensibilité individuelle de chaque patient. La posologie minimale e |
| 4 | 0.888 | VALSARTAN |  | Notice | 6 | Chez les enfants qui ne sont pas capables d’avaler des comprimés, l’utilisation de TAREG solution buvable est recommandée. Après u |
| 5 | 0.887 | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | Notice | 9 | * Sauf avis médical. Chez l'adulte 1 comprimé pelliculé, à renouveler si nécessaire au bout de 6 heures. Eventuellement, prendre 2 |

**Hybrid** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.032 | VALSARTAN |  | Notice | 6 | Chez les enfants qui ne sont pas capables d’avaler des comprimés, l’utilisation de TAREG solution buvable est recommandée. Après u |
| 2 | 0.029 | SPIRONOLACTONE |  | Notice | 5 | ALDACTONE 75 mg, comprimé sécable contient du lactose et du sodium. Si votre médecin vous a informé(e) d'une intolérance à certain |
| 3 | 0.028 | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | 3 | · d'environ 60 mg/kg/jour de paracétamol à répartir en 4 prises, soit environ 15 mg/kg toutes les 6 heures, · d’environ 3 mg/kg/jo |
| 4 | 0.016 | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | 2 | La posologie doit être adaptée à l'intensité de la douleur ; la plus faible dose efficace doit généralement être utilisée, pour la |
| 5 | 0.016 | AMOXICILLINE | CLAMOXYL_250 _mg5__ml | Notice | 5 | · Votre médecin vous indiquera la quantité de CLAMOXYL que vous devez administrer à votre bébé ou votre enfant. · La posologie hab |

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
| 1 | 34.610 | CÉLÉCOXIB | CELEBREX | Notice | 2 | 1. QU’EST-CE QUE CELEBREX 100 mg, gélule ET DANS QUELS CAS EST-IL UTILISE ? CELEBREX appartient à la classe des médicaments appelé |
| 2 | 33.564 | COTRIMOXAZOLE |  | Notice | 3 | Conduite de véhicules et utilisation de machines BACTRIM FORTE, comprimé sécable contient moins de 1 mmol de sodium par comprimé,  |
| 3 | 33.002 | AMOXICILLINE | CLAMOXYL_250 _mg5__ml | Notice | 6 | 4. QUELS SONT LES EFFETS INDESIRABLES EVENTUELS ? Comme tous les médicaments, ce médicament peut provoquer des effets indésirables |
| 4 | 31.935 | AMOXICILLINE | AMOXICILLINE EG | Notice | 6 | Si vous arrêtez de prendre AMOXICILLINE EG LABO Sans objet. Si vous avez d’autres questions sur l’utilisation de ce médicament, de |
| 5 | 31.871 | METRONIDAZOLE |  | Notice | 2 | vertiges lors du passage en position debout (voir rubrique 4). Si ces symptômes surviennent, arrêtez d’utiliser ce médicament car  |

**Semantic** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.882 | INDAPAMIDE |  | Notice | 6 | Si vous avez d’autres questions sur l’utilisation de ce médicament, demandez plus d’informations à votre médecin ou à votre pharma |
| 2 | 0.877 | BISOPROLOL |  | Notice | 7 | · sensation de refroidissement ou d’engourdissement des extrémités (par exemple les mains ou les pieds). Peu fréquent (affectant p |
| 3 | 0.871 | CÉLÉCOXIB | CELEBREX | Notice | 9 | · Anémie (diminution des globules rouges pouvant causer de la fatigue et des difficultés respiratoires). · Anxiété, dépression, fa |
| 4 | 0.870 | VALSARTAN |  | Notice | 7 | · gonflement du visage, des lèvres, de la langue ou de la gorge, · difficultés à respirer ou à avaler, · urticaire, démangeaisons. |
| 5 | 0.870 | BISOPROLOL |  | Notice | 3 | · si votre pression artérielle est basse, · si votre rythme cardiaque est lent. Avertissements et précautions Si vous présentez l’ |

**Hybrid** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.030 | AMOXICILLINE | CLAMOXYL_250 _mg5__ml | Notice | 6 | 4. QUELS SONT LES EFFETS INDESIRABLES EVENTUELS ? Comme tous les médicaments, ce médicament peut provoquer des effets indésirables |
| 2 | 0.029 | DOXYCYCLINE |  | Notice | 2 | Adressez-vous à votre médecin ou pharmacien avant de prendre DOXYCYCLINE SANDOZ 100 mg, comprimé sécable. Évitez de vous exposer d |
| 3 | 0.028 | VALSARTAN |  | Notice | 7 | · gonflement du visage, des lèvres, de la langue ou de la gorge, · difficultés à respirer ou à avaler, · urticaire, démangeaisons. |
| 4 | 0.027 | METRONIDAZOLE |  | Notice | 2 | vertiges lors du passage en position debout (voir rubrique 4). Si ces symptômes surviennent, arrêtez d’utiliser ce médicament car  |
| 5 | 0.027 | AMOXICILLINE | AMOXICILLINE EG | Notice | 6 | Si vous arrêtez de prendre AMOXICILLINE EG LABO Sans objet. Si vous avez d’autres questions sur l’utilisation de ce médicament, de |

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
| 1 | 53.085 | TRAMADOL | TRAMEX | Nomenclature | nom commercial TRAMEX | TRAMEX est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature pharmaceutique algé |
| 2 | 29.936 | TRAMADOL |  | Nomenclature | DCI tramadol | Nomenclature pharmaceutique algérienne — DCI tramadol (code ATC N02AX02, classe Antalgiques et anti-inflammatoires). Liste des for |
| 3 | 25.325 | TRAMADOL | TRAMADOL BEKER | Nomenclature | nom commercial TRAMADOL BEKER | TRAMADOL BEKER est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature pharmaceuti |
| 4 | 25.325 | TRAMADOL | TRAMADOL NOVAGENERICS | Nomenclature | nom commercial TRAMADOL NOVAGENERICS | TRAMADOL NOVAGENERICS est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature phar |
| 5 | 25.213 | TRAMADOL | TRAMADOL LS | Nomenclature | nom commercial TRAMADOL LS | TRAMADOL LS est un nom commercial de la DCI tramadol (dénomination commune internationale : tramadol). Nomenclature pharmaceutique |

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
| 1 | 42.394 | NAPROXENE |  | Autre document PDF | 3 | Naproxen-containing products such as NAPROSYN tablets, EC-NAPROSYN tablets and naproxen sodium tablets, and other naproxen product |
| 2 | 36.865 | NAPROXENE |  | Autre document PDF | 1 | HIGHLIGHTS OF PRESCRIBING INFORMATION These highlights do not include all the information needed to use NAPROXEN SODIUM TABLETS sa |
| 3 | 33.970 | AZITHROMYCINE |  | Notice | 2 | P15xxxxx Half Fold : 365 mm Chronic inflammation of the prostate caused by Chlamydia trachomatis bacteria 500 mg/day taken on 3 co |
| 4 | 33.547 | NAPROXENE |  | Autre document PDF | 9 | Animal data Reproduction studies have been performed in rats at 20 mg/kg/day (0.13 times the maximum recommended human daily dose  |
| 5 | 31.603 | AMOXICILLINE | AMOXICILLINE EG | RCP | 5 | Patients hémodialysés AMOXICILLINE EG LABO peut être éliminée de la circulation sanguine par hémodialyse Patients sous dialyse pér |

**Semantic** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.911 | TRAMADOL | TRAMADOL ARROW | RCP | 15 | Le tramadol a un effet antitussif. A l'inverse de la morphine, une large gamme de doses analgésiques de tramadol ne présente pas d |
| 2 | 0.908 | TRAMADOL | TRAMADOL ALMUS | RCP | 2 | La dose devra être adaptée à l’intensité de la douleur et à la sensibilité individuelle de chaque patient. La posologie minimale e |
| 3 | 0.905 | PARACÉTAMOL + CODÉINE | PARACETAMOL CODEINE ARROW | RCP | 2 | 4.2. Posologie et mode d'administration Cette présentation est réservée à l’adulte et à l’enfant à partir de 12 ans. Posologie La  |
| 4 | 0.902 | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | 2 | La posologie doit être adaptée à l'intensité de la douleur ; la plus faible dose efficace doit généralement être utilisée, pour la |
| 5 | 0.902 | TRAMADOL | TRAMADOL ARROW | RCP | 2 | Posologie La dose devra être adaptée à l’intensité de la douleur et à la sensibilité individuelle de chaque patient. La posologie  |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.031 | TRAMADOL | TRAMADOL ALMUS | RCP | 2 | La dose devra être adaptée à l’intensité de la douleur et à la sensibilité individuelle de chaque patient. La posologie minimale e |
| 2 | 0.031 | TRAMADOL | TRAMADOL ARROW | RCP | 15 | Le tramadol a un effet antitussif. A l'inverse de la morphine, une large gamme de doses analgésiques de tramadol ne présente pas d |
| 3 | 0.028 | TRAMADOL | TRAMADOL ALMUS | RCP | 14 | Linéarité Le profil pharmacocinétique du tramadol est linéaire dans la plage de doses thérapeutiques. La relation entre les concen |
| 4 | 0.028 | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | 3 | · d'environ 60 mg/kg/jour de paracétamol à répartir en 4 prises, soit environ 15 mg/kg toutes les 6 heures, · d’environ 3 mg/kg/jo |
| 5 | 0.028 | TRAMADOL | TRAMADOL ARROW | RCP | 16 | Population pédiatrique Les profils pharmacocinétiques du tramadol et de l’O-desméthyltramadol après administration par voie orale  |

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
| 1 | 52.861 | AMLODIPINE | mibral | RCP | 4 | 4 Chez l’animal, une fibrillation ventriculaire et un collapsus cardiovasculaire létaux ont été observés en association avec une h |
| 2 | 52.659 | AMLODIPINE |  | RCP | OCR — pagination non précisée | avec du pamplemousse ou du jus de pamplemousse n'est pas une augmentation des effets hypotenseurs. ###### + Dantrolene (perfusion) |
| 3 | 36.243 | NAPROXENE |  | Autre document PDF | 13 | Advise females of reproductive potential who desire pregnancy that NSAIDs, including naproxen sodium, may be associated with a rev |
| 4 | 33.647 | AMLODIPINE | mibral | Autre document PDF | OCR — pagination non précisée | Diminution des concentrations plasmatiques Precaution d'emploi : Surveillance clinique et de I'antagoniste du calcium par augmenta |
| 5 | 33.055 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | DCI medicament(s) enregistré(s) contenant AMLODIPINE SOUS FORMEBESYLATE9 Interactions médicamenteuses Interactions de la substance |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.891 | AMLODIPINE | mibral | RCP | 10 | 10 supplémentaire, notamment : antécédents d’infarctus du myocarde ou d’accident vasculaire cérébral (plus de six mois avant l’inc |
| 2 | 0.887 | AMLODIPINE | mibral | RCP | 3 | 3 pas été établies. Patients atteints d’insuffisance cardiaque Les patients atteints d’insuffisance cardiaque doivent être traités |
| 3 | 0.883 | AMLODIPINE | mibral | RCP | 2 | 2 Populations particulières Patients âgés MIBRAL® utilisé à des doses similaires montre une bonne tolérance équivalente chez les p |
| 4 | 0.883 | AMLODIPINE |  | RCP | OCR — pagination non précisée | pour la prevention des évenements cliniques chez les patients atteints de coronaropathies a été évaluée au cours d'une étude indép |
| 5 | 0.882 | AMLODIPINE | mibral | Autre document PDF | OCR — pagination non précisée | Diminution des concentrations plasmatiques Precaution d'emploi : Surveillance clinique et de I'antagoniste du calcium par augmenta |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.031 | AMLODIPINE | mibral | Autre document PDF | OCR — pagination non précisée | Diminution des concentrations plasmatiques Precaution d'emploi : Surveillance clinique et de I'antagoniste du calcium par augmenta |
| 2 | 0.029 | AMLODIPINE | mibral | RCP | 4 | 4 Chez l’animal, une fibrillation ventriculaire et un collapsus cardiovasculaire létaux ont été observés en association avec une h |
| 3 | 0.029 | AMLODIPINE | mibral | RCP | 3 | 3 pas été établies. Patients atteints d’insuffisance cardiaque Les patients atteints d’insuffisance cardiaque doivent être traités |
| 4 | 0.028 | AMLODIPINE |  | RCP | OCR — pagination non précisée | avec du pamplemousse ou du jus de pamplemousse n'est pas une augmentation des effets hypotenseurs. ###### + Dantrolene (perfusion) |
| 5 | 0.027 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | de 20 mg/j de simvastatine ou utiliser une autre statine non concernéee par ce type d'interaction./Risque majoré d'effets indésira |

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
| 1 | 23.098 | NAPROXENE |  | Autre document PDF | 8 | risks, limit dose and duration of naproxen sodium use between about 20 and 30 weeks of gestation, and avoid naproxen sodium use at |
| 2 | 22.695 | LOSARTAN |  | RCP | 8 | BasedeDonneesPubliquedesMedicaments la concentration du metabolite actif du losartan, ce qui peut réduire I'effet therapeutique. L |
| 3 | 21.995 | LOSARTAN |  | Autre document PDF | 8 | La prudence s'impose en cas de co-administration de lithium et de losartan. Si cette association s'avère indispensable, il est rec |
| 4 | 20.392 | LOSARTAN |  | Autre document PDF | 6 | Comme avec d'autres traitements antihypertenseurs, une baisse trop importante de la pression artérielle chez les patients atteints |
| 5 | 20.197 | NAPROXENE |  | Autre document PDF | 9 | If an NSAID is necessary at about 20 weeks gestation or later in pregnancy, limit the use to the lowest effective dose and shortes |

**Semantic** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.908 | LOSARTAN |  | Autre document PDF | 9 | L'exposition à un traitement par antagoniste de l'angiotensine II pendant les 2ème et 3ème trimestres de la grossesse est connue p |
| 2 | 0.900 | LOSARTAN |  | Autre document PDF | 6 | Comme avec d'autres traitements antihypertenseurs, une baisse trop importante de la pression artérielle chez les patients atteints |
| 3 | 0.890 | LOSARTAN |  | RCP | 8 | BasedeDonneesPubliquedesMedicaments la concentration du metabolite actif du losartan, ce qui peut réduire I'effet therapeutique. L |
| 4 | 0.886 | LOSARTAN |  | Autre document PDF | 3 | BasedeDonneesPubliquedesMedicaments Autres informations ↑ TitulairedeI'autorisation:EGLABO-LaboratoiresEuroGenerics Conditions de  |
| 5 | 0.886 | LOSARTAN |  | RCP | 6 | BasedeDonneesPubliquedesMedicaments Comme avec d'autres médicaments qui agissent surle systeme renine-angiotensine, il existe un r |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.032 | LOSARTAN |  | RCP | 8 | BasedeDonneesPubliquedesMedicaments la concentration du metabolite actif du losartan, ce qui peut réduire I'effet therapeutique. L |
| 2 | 0.032 | LOSARTAN |  | Autre document PDF | 6 | Comme avec d'autres traitements antihypertenseurs, une baisse trop importante de la pression artérielle chez les patients atteints |
| 3 | 0.030 | LOSARTAN |  | Autre document PDF | 9 | L'exposition à un traitement par antagoniste de l'angiotensine II pendant les 2ème et 3ème trimestres de la grossesse est connue p |
| 4 | 0.030 | LOSARTAN |  | Autre document PDF | 5 | une réduction de la posologie doit être envisagée chez les patients ayant des antécédents d'insuffisance hépatique. Il n'y a pas d |
| 5 | 0.030 | LOSARTAN |  | RCP | 6 | BasedeDonneesPubliquedesMedicaments Comme avec d'autres médicaments qui agissent surle systeme renine-angiotensine, il existe un r |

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
| 1 | 71.228 | NAPROXENE |  | Autre document PDF | 2 | FULL PRESCRIBING INFORMATION: CONTENTS* WARNING: RISK OF SERIOUS CARDIOVASCULAR AND GASTROINTESTINAL EVENTS RECENT MAJOR CHANGES 1 |
| 2 | 64.662 | NAPROXENE |  | Autre document PDF | 4 | Observational studies conducted in the Danish National Registry have demonstrated that patients treated with NSAIDs in the post-MI |
| 3 | 55.353 | NAPROXENE |  | Autre document PDF | 3 | sodium tablets followed by 275 mg every 8 hours. 2.6 Non-Interchangeability with Other Formulations of Naproxen Different dose str |
| 4 | 54.098 | NAPROXENE |  | Autre document PDF | 1 | HIGHLIGHTS OF PRESCRIBING INFORMATION These highlights do not include all the information needed to use NAPROXEN SODIUM TABLETS sa |
| 5 | 53.865 | NAPROXENE |  | Autre document PDF | 5 | REACTIONS The following adverse reactions are discussed in greater detail in other sections of the labeling: Cardiovascular Thromb |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.904 | NAPROXENE |  | Autre document PDF | 4 | Observational studies conducted in the Danish National Registry have demonstrated that patients treated with NSAIDs in the post-MI |
| 2 | 0.900 | CÉLÉCOXIB | CELEBREX | RCP | 19 | intégrant la sécurité du célécoxib versus l’ibuprofène ou le naproxène (Etude PRECISION – Prospective randomized evaluation of cel |
| 3 | 0.899 | DICLOFENAC | biofenac | Notice | 10 | 4. QUELS SONT LES EFFETS INDESIRABLES EVENTUELS ? Comme tous les médicaments, ce médicament peut provoquer des effets indésirables |
| 4 | 0.893 | NAPROXENE |  | Autre document PDF | 3 | aspirin and an NSAID, such as naproxen, increases the risk of serious gastrointestinal (GI) events [see Warnings and Precautions ( |
| 5 | 0.892 | CÉLÉCOXIB | CELEBREX | RCP | 20 | l’inclusion, près de la moitié des sujets prenaient de l’aspirine. Les critères d’évaluation secondaires et tertiaires comprenaien |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.033 | NAPROXENE |  | Autre document PDF | 4 | Observational studies conducted in the Danish National Registry have demonstrated that patients treated with NSAIDs in the post-MI |
| 2 | 0.031 | NAPROXENE |  | Autre document PDF | 3 | aspirin and an NSAID, such as naproxen, increases the risk of serious gastrointestinal (GI) events [see Warnings and Precautions ( |
| 3 | 0.029 | CÉLÉCOXIB | CELEBREX | RCP | 19 | intégrant la sécurité du célécoxib versus l’ibuprofène ou le naproxène (Etude PRECISION – Prospective randomized evaluation of cel |
| 4 | 0.028 | NAPROXENE |  | Autre document PDF | 5 | REACTIONS The following adverse reactions are discussed in greater detail in other sections of the labeling: Cardiovascular Thromb |
| 5 | 0.027 | DICLOFENAC |  | RCP | 5 | Version : 02 Page 5 sur 18 Version : 01 Effets gastro-intestinaux : Des hémorragies gastro-intestinales (hématémèse, méléna), des  |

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
| 1 | 59.029 | AZITHROMYCINE |  | Notice | 1 | laboratory follow- up tests to monitor the success of therapy. Children and adolescents This medicinal product is not recommended  |
| 2 | 47.766 | CIPROFLOXACINE |  | Notice | 1 | Some medicines reduce the effect of Ciprofloxacin. Tell your doctor if you take or wish to take: • antacids • omeprazole • mineral |
| 3 | 31.851 | CLARITHROMYCINE |  | Notice | 1 | such as using a condom. Pregnancy, breast-feeding and fertility If you are pregnant or breast-feeding, think you may be pregnant o |
| 4 | 31.040 | CLARITHROMYCINE |  | Notice | 1 | Package leaflet: Information for the user Clarithromycin 250 mg film-coated tablets Clarithromycin 500 mg film-coated tablets clar |
| 5 | 30.685 | NAPROXENE |  | Autre document PDF | 13 | should only be used: exactly as prescribed at the lowest dose possible for your treatment for the shortest time needed What are NS |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.892 | PARACETAMOL |  | Notice | 1 | les graisses du san~. 'Certains médicamenls qui affectent la coagulation du sang (warfarine ou d'autres substances contrecarrant l |
| 2 | 0.891 | TRAMADOL | TRAMADOL ALMUS | RCP | 8 | Dans un nombre limité d'études, l'application pré- ou post-opératoire de l'antagoniste antiémétique 5- HT3 ondansétron a augmenté  |
| 3 | 0.887 | INDAPAMIDE |  | Notice | 4 | · halofantrine (antiparasitaire utilisé pour traiter certains types de paludisme), · pentamidine (utilisé pour traiter certains ty |
| 4 | 0.883 | TRAMADOL | TRAMADOL ALMUS | Notice | 6 | Enfants et adolescents Utilisation chez les enfants présentant des problèmes respiratoires : Le tramadol n’est pas recommandé chez |
| 5 | 0.882 | TRAMADOL | TRAMADOL ARROW | Notice | 7 | o des médicaments pour traiter la maladie de Parkinson ; car cela peut augmenter le risque d’effets indésirables tels que constipa |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.031 | TRAMADOL | TRAMADOL ALMUS | RCP | 8 | Dans un nombre limité d'études, l'application pré- ou post-opératoire de l'antagoniste antiémétique 5- HT3 ondansétron a augmenté  |
| 2 | 0.016 | AZITHROMYCINE |  | Notice | 1 | laboratory follow- up tests to monitor the success of therapy. Children and adolescents This medicinal product is not recommended  |
| 3 | 0.016 | PARACETAMOL |  | Notice | 1 | les graisses du san~. 'Certains médicamenls qui affectent la coagulation du sang (warfarine ou d'autres substances contrecarrant l |
| 4 | 0.016 | CIPROFLOXACINE |  | Notice | 1 | Some medicines reduce the effect of Ciprofloxacin. Tell your doctor if you take or wish to take: • antacids • omeprazole • mineral |
| 5 | 0.016 | CLARITHROMYCINE |  | Notice | 1 | such as using a condom. Pregnancy, breast-feeding and fertility If you are pregnant or breast-feeding, think you may be pregnant o |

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
| 1 | 20.299 | CIPROFLOXACINE |  | Notice | 2 | Sodium This medicine contains less than 1 mmol sodium (23 mg) per tablet, that is to say essentially ‘sodium-free’. 3. How to take |
| 2 | 19.416 | NAPROXENE |  | Autre document PDF | 3 | aspirin and an NSAID, such as naproxen, increases the risk of serious gastrointestinal (GI) events [see Warnings and Precautions ( |
| 3 | 17.322 | CLARITHROMYCINE |  | Notice | 2 | P1543930 Half Fold: 290 mm d. One Clarithromycin 500 mg tablet taken twice a day together with amoxycillin, 1000 mg taken twice a  |
| 4 | 17.272 | NAPROXENE |  | Autre document PDF | 13 | should only be used: exactly as prescribed at the lowest dose possible for your treatment for the shortest time needed What are NS |
| 5 | 16.882 | CLARITHROMYCINE |  | Notice | 1 | are taking a medicine called ivabradine due to the risk of Torsade de Pointes Warnings and precautions Talk to your doctor or phar |

**Semantic** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.873 | LOSARTAN |  | Autre document PDF | 4 | • Hypersensibilité à la substance active ou à l'un des excipients cités dans la rubrique 6.1 « liste des excipients ». • Deuxième  |
| 2 | 0.873 | INDAPAMIDE |  | RCP | 5 | le plus rapidement possible. Un recours rapide à un traitement médicamenteux ou à la chirurgie peut s'avérer nécessaire si la pres |
| 3 | 0.872 | INDAPAMIDE |  | RCP | 3 | En cas d’atteinte hépatique, les diurétiques apparentés aux thiazidiques peuvent induire, particulièrement en cas de déséquilibre  |
| 4 | 0.869 | ATÉNOLOL |  | RCP | 9 | Prendre les topiques ou antiacides, adsorbants à distance de ces substances (plus de 2 heures, si possible). Associations à prendr |
| 5 | 0.868 | BISOPROLOL |  | Notice | 4 | Ne prenez pas les médicaments suivants en même temps que DETENSIEL sans avoir consulté spécifiquement votre médecin à ce sujet : · |

**Hybrid** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.028 | LOSARTAN |  | Autre document PDF | 3 | utilisés (par exemple sulfamides hypoglycémiants, glitazones et inhibiteurs de la glucosidase). Insuffisance cardiaque La posologi |
| 2 | 0.016 | CIPROFLOXACINE |  | Notice | 2 | Sodium This medicine contains less than 1 mmol sodium (23 mg) per tablet, that is to say essentially ‘sodium-free’. 3. How to take |
| 3 | 0.016 | LOSARTAN |  | Autre document PDF | 4 | • Hypersensibilité à la substance active ou à l'un des excipients cités dans la rubrique 6.1 « liste des excipients ». • Deuxième  |
| 4 | 0.016 | INDAPAMIDE |  | RCP | 5 | le plus rapidement possible. Un recours rapide à un traitement médicamenteux ou à la chirurgie peut s'avérer nécessaire si la pres |
| 5 | 0.016 | NAPROXENE |  | Autre document PDF | 3 | aspirin and an NSAID, such as naproxen, increases the risk of serious gastrointestinal (GI) events [see Warnings and Precautions ( |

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
| 1 | 24.823 | INDAPAMIDE |  | RCP | 7 | Dans le cas d’une association rationnelle, utile pour certains patients, la survenue d’une hypokaliémie ou d’une hyperkaliémie (en |
| 2 | 20.896 | INDAPAMIDE |  | Notice | 4 | · halofantrine (antiparasitaire utilisé pour traiter certains types de paludisme), · pentamidine (utilisé pour traiter certains ty |
| 3 | 18.582 | VALSARTAN |  | RCP | 20 | L’utilisation de l’association d’un IEC avec un ARA II a été analysée au cours de deux larges essais randomisés et contrôlés ((ONT |
| 4 | 18.133 | COTRIMOXAZOLE |  | RCP | 3 | dihydrofolate réductase bactérienne est utilisée comme protéine de liaison. Cependant, il n'y a pas d'interférence si le méthotrex |
| 5 | 17.136 | LOSARTAN |  | Autre document PDF | 17 | Dans l'étude ELITE II, 50 mg de losartan une fois par jour (dose initiale de 12,5 mg, augmentée à 25 mg puis à 50 mg une fois par  |

**Semantic** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.877 | MÉTHYLDOPA |  | RCP | 2 | Chez l'adulte : débuter habituellement par 250 mg de méthyldopa 2 ou 3 fois par jour pendant les 48 premières heures. Ensuite adap |
| 2 | 0.874 | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | Notice | 10 | Sujet âgé La posologie initiale est habituellement diminuée de moitié par rapport à la posologie conseillée chez l'adulte. Votre m |
| 3 | 0.874 | NÉBIVOLOL |  | RCP | 3 | Le traitement de l'insuffisance cardiaque chronique stable doit être débuté par une phase de titration jusqu'à l'atteinte de la do |
| 4 | 0.873 | CÉLÉCOXIB | CELEBREX | RCP | 22 | Il convient d’administrer avec précaution le célécoxib aux patients connus ou suspectés d’être des métaboliseurs lents du CYP2C9 d |
| 5 | 0.871 | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | RCP | 20 | L'absorption du paracétamol par voie orale est complète et rapide. Les concentrations plasmatiques maximales sont atteintes 30 à 6 |

**Hybrid** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.028 | VALSARTAN |  | RCP | 20 | L’utilisation de l’association d’un IEC avec un ARA II a été analysée au cours de deux larges essais randomisés et contrôlés ((ONT |
| 2 | 0.028 | INDAPAMIDE |  | RCP | 7 | Dans le cas d’une association rationnelle, utile pour certains patients, la survenue d’une hypokaliémie ou d’une hyperkaliémie (en |
| 3 | 0.016 | MÉTHYLDOPA |  | RCP | 2 | Chez l'adulte : débuter habituellement par 250 mg de méthyldopa 2 ou 3 fois par jour pendant les 48 premières heures. Ensuite adap |
| 4 | 0.016 | INDAPAMIDE |  | Notice | 4 | · halofantrine (antiparasitaire utilisé pour traiter certains types de paludisme), · pentamidine (utilisé pour traiter certains ty |
| 5 | 0.016 | PARACÉTAMOL + CODÉINE | DAFALGAN_CODEINE | Notice | 10 | Sujet âgé La posologie initiale est habituellement diminuée de moitié par rapport à la posologie conseillée chez l'adulte. Votre m |

### Q17 - Interaction et niveau source
**Original question:** Que rapporte la source du corpus sur l’association entre l’amlodipine et la lercanidipine ? Indique le niveau d’interaction uniquement s’il est explicitement écrit dans le passage.
**French question after normalization:** Que rapporte la source du corpus sur l’association entre l’amlodipine et la lercanidipine ? Indique le niveau d’interaction uniquement s’il est explicitement écrit dans le passage.
**English translation:** Not used (same query as evalue_hit3.py)
**English dictionary terms:** amlodipine, interactions, drug interactions, other medicines, concomitant use
**BM25 query:** Que rapporte la source du corpus sur l’association entre l’amlodipine et la lercanidipine ? Indique le niveau d’interaction uniquement s’il est explicitement écrit dans le passage. amlodipine interactions drug interactions other medicines concomitant use
**Semantic query:** Que rapporte la source du corpus sur l’association entre l’amlodipine et la lercanidipine ? Indique le niveau d’interaction uniquement s’il est explicitement écrit dans le passage. amlodipine interactions drug interactions other medicines concomitant use

**BM25** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 32.663 | AMLODIPINE | mibral | RCP | 4 | 4 Chez l’animal, une fibrillation ventriculaire et un collapsus cardiovasculaire létaux ont été observés en association avec une h |
| 2 | 31.872 | AMLODIPINE |  | RCP | OCR — pagination non précisée | avec du pamplemousse ou du jus de pamplemousse n'est pas une augmentation des effets hypotenseurs. ###### + Dantrolene (perfusion) |
| 3 | 31.486 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | DCI medicament(s) enregistré(s) contenant AMLODIPINE SOUS FORMEBESYLATE9 Interactions médicamenteuses Interactions de la substance |
| 4 | 30.955 | AMLODIPINE | mibral | Autre document PDF | OCR — pagination non précisée | Seul un professionnel de santé peut conseiller dans votre situation //P/résentations de MIB/RAL enregistrées/ /---/---/---/---/ /C |
| 5 | 29.281 | NAPROXENE |  | Autre document PDF | 8 | Intervention: During concomitant use of naproxen sodium and pemetrexed, in patients with renal impairment whose creatinine clearan |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.871 | LÉVOFLOXACINE |  | RCP | OCR — pagination non précisée | pharmacocinétique de la lévofloxacine n’était pas significativement affectée d’un point de vue clinique lorsqu’elle était administ |
| 2 | 0.870 | AMLODIPINE | mibral | RCP | 3 | 3 pas été établies. Patients atteints d’insuffisance cardiaque Les patients atteints d’insuffisance cardiaque doivent être traités |
| 3 | 0.869 | MELOXICAM |  | RCP | 10 | Lors de l'utilisation concomitante de méloxicam avec le pémétrexed chez les patients présentant une clairance de la créatinine all |
| 4 | 0.868 | AMLODIPINE | mibral | RCP | 8 | 8 Classe pharmacothérapeutique : inhibiteur calcique sélectif à principalement effet vasculaire, code ATC : C08 CA01. L’amlodipine |
| 5 | 0.866 | AMLODIPINE |  | RCP | OCR — pagination non précisée | avec du pamplemousse ou du jus de pamplemousse n'est pas une augmentation des effets hypotenseurs. ###### + Dantrolene (perfusion) |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.032 | AMLODIPINE |  | RCP | OCR — pagination non précisée | avec du pamplemousse ou du jus de pamplemousse n'est pas une augmentation des effets hypotenseurs. ###### + Dantrolene (perfusion) |
| 2 | 0.031 | AMLODIPINE | mibral | RCP | 4 | 4 Chez l’animal, une fibrillation ventriculaire et un collapsus cardiovasculaire létaux ont été observés en association avec une h |
| 3 | 0.030 | AMLODIPINE | mibral | Autre document PDF | OCR — pagination non précisée | Seul un professionnel de santé peut conseiller dans votre situation //P/résentations de MIB/RAL enregistrées/ /---/---/---/---/ /C |
| 4 | 0.030 | AMLODIPINE | mibral | RCP | 3 | 3 pas été établies. Patients atteints d’insuffisance cardiaque Les patients atteints d’insuffisance cardiaque doivent être traités |
| 5 | 0.029 | AMLODIPINE |  | RCP | OCR — pagination non précisée | de la dihydropyridine ou a I'un des excipients mentionnés a la rubrique 6.1 ; ·une hypotension sévere ; •un choc (y compris choc c |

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
| 1 | 32.994 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | DCI medicament(s) enregistré(s) contenant AMLODIPINE SOUS FORMEBESYLATE9 Interactions médicamenteuses Interactions de la substance |
| 2 | 32.963 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | prescription. Ces interactions ne remplacent pas I'avis d'un medecin ou d'un pharmacien. Substances analysees : AMLODIPINE et leur |
| 3 | 32.950 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | I'ANSM (France). Elles valent pour toutes les spécialités qui contiennent cette substance. Information, pas une prescription. Ces  |
| 4 | 32.351 | AMLODIPINE | mibral | Autre document PDF | OCR — pagination non précisée | Seul un professionnel de santé peut conseiller dans votre situation //P/résentations de MIB/RAL enregistrées/ /---/---/---/---/ /C |
| 5 | 31.226 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | Interactions médicamenteuses Interactions de la substance active avec d'autres médicaments, selon le Thesaurus de I'ANSM (France). |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.869 | AMLODIPINE | mibral | RCP | 8 | 8 Classe pharmacothérapeutique : inhibiteur calcique sélectif à principalement effet vasculaire, code ATC : C08 CA01. L’amlodipine |
| 2 | 0.863 | AMLODIPINE | mibral | RCP | 4 | 4 Chez l’animal, une fibrillation ventriculaire et un collapsus cardiovasculaire létaux ont été observés en association avec une h |
| 3 | 0.862 | AMOXICILLINE | CLAMOXYL_250 _mg5__ml | RCP | 11 | 4.7. Effets sur l'aptitude à conduire des véhicules et à utiliser des machines Aucune étude n’a été réalisée concernant l’aptitude |
| 4 | 0.862 | AMLODIPINE | mibral | RCP | 7 | 7 Affections des organes de reproduction et du sein Peu fréquent Impuissance, gynécomastie Troubles généraux et anomalies au site  |
| 5 | 0.861 | TRAMADOL | TRAMADOL ALMUS | RCP | 11 | Affections musculosquelettique et systémique Rare : faiblesse musculaire. Affections hépatobiliaires Dans quelques cas isolés, une |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.030 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | prescription. Ces interactions ne remplacent pas I'avis d'un medecin ou d'un pharmacien. Substances analysees : AMLODIPINE et leur |
| 2 | 0.029 | AMLODIPINE | mibral | RCP | 5 | 5 tenant compte du bénéfice de l’allaitement pour l’enfant et du bénéfice du traitement par l’amlodipine pour la mère. Fertilité D |
| 3 | 0.028 | AMLODIPINE | mibral | Autre document PDF | OCR — pagination non précisée | Seul un professionnel de santé peut conseiller dans votre situation //P/résentations de MIB/RAL enregistrées/ /---/---/---/---/ /C |
| 4 | 0.028 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | DCI medicament(s) enregistré(s) contenant AMLODIPINE SOUS FORMEBESYLATE9 Interactions médicamenteuses Interactions de la substance |
| 5 | 0.028 | AMLODIPINE | mibral | RCP | 8 | 8 Classe pharmacothérapeutique : inhibiteur calcique sélectif à principalement effet vasculaire, code ATC : C08 CA01. L’amlodipine |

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
| 1 | 33.288 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | Interactions médicamenteuses Interactions de la substance active avec d'autres médicaments, selon le Thesaurus de I'ANSM (France). |
| 2 | 32.591 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | DCI medicament(s) enregistré(s) contenant AMLODIPINE SOUS FORMEBESYLATE9 Interactions médicamenteuses Interactions de la substance |
| 3 | 32.517 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | I'ANSM (France). Elles valent pour toutes les spécialités qui contiennent cette substance. Information, pas une prescription. Ces  |
| 4 | 31.593 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | prescription. Ces interactions ne remplacent pas I'avis d'un medecin ou d'un pharmacien. Substances analysees : AMLODIPINE et leur |
| 5 | 30.576 | AMLODIPINE | mibral | Autre document PDF | OCR — pagination non précisée | Seul un professionnel de santé peut conseiller dans votre situation //P/résentations de MIB/RAL enregistrées/ /---/---/---/---/ /C |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.870 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | Interactions médicamenteuses Interactions de la substance active avec d'autres médicaments, selon le Thesaurus de I'ANSM (France). |
| 2 | 0.870 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | I'ANSM (France). Elles valent pour toutes les spécialités qui contiennent cette substance. Information, pas une prescription. Ces  |
| 3 | 0.868 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | prescription. Ces interactions ne remplacent pas I'avis d'un medecin ou d'un pharmacien. Substances analysees : AMLODIPINE et leur |
| 4 | 0.864 | AMLODIPINE | mibral | RCP | 4 | 4 Chez l’animal, une fibrillation ventriculaire et un collapsus cardiovasculaire létaux ont été observés en association avec une h |
| 5 | 0.863 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | DCI medicament(s) enregistré(s) contenant AMLODIPINE SOUS FORMEBESYLATE9 Interactions médicamenteuses Interactions de la substance |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.033 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | Interactions médicamenteuses Interactions de la substance active avec d'autres médicaments, selon le Thesaurus de I'ANSM (France). |
| 2 | 0.032 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | I'ANSM (France). Elles valent pour toutes les spécialités qui contiennent cette substance. Information, pas une prescription. Ces  |
| 3 | 0.032 | AMLODIPINE | amlibon | Autre document PDF | OCR — pagination non précisée | DCI medicament(s) enregistré(s) contenant AMLODIPINE SOUS FORMEBESYLATE9 Interactions médicamenteuses Interactions de la substance |
| 4 | 0.031 | AMLODIPINE | amlodal | Autre document PDF | OCR — pagination non précisée | prescription. Ces interactions ne remplacent pas I'avis d'un medecin ou d'un pharmacien. Substances analysees : AMLODIPINE et leur |
| 5 | 0.031 | AMLODIPINE | mibral | Autre document PDF | OCR — pagination non précisée | Seul un professionnel de santé peut conseiller dans votre situation //P/résentations de MIB/RAL enregistrées/ /---/---/---/---/ /C |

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
| 1 | 18.865 | DICLOFENAC | biofenac | RCP | 22 | Version : 02 Page 22 sur 27 Version : 03 d’utilisation d’une dose de diclofénac de 2 à 3 mg/kg de poids corporel ont été comparées |
| 2 | 18.028 | DICLOFENAC |  | RCP | 19 | Page 19 sur 22 Version : 04 BIOFENAC® LP 75mg, permet également d’administrer la dose maximale de 150mg /jour, en deux prises dist |
| 3 | 16.211 | MÉTHYLDOPA |  | RCP | 5 | Surveillance de la tension artérielle et adaptation posologique de l'antihypertenseur si nécessaire. + Lithium Augmentation de la  |
| 4 | 14.563 | DICLOFENAC | biofenac | RCP | 10 | Version : 02 Page 10 sur 27 Version : 03 Précautions d’emploi Au cours de traitement prolongé, il est recommandé de contrôler la f |
| 5 | 14.017 | DICLOFENAC |  | RCP | 16 | Version : 02 Page 16 sur 18 Version : 01 Les comprimés de diclofénac ont un début d'action rapide et conviennent donc au traitemen |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.870 | VALSARTAN |  | RCP | 24 | Lors des études non cliniques de sécurité, l’administration chez le rat de fortes doses de valsartan (200 à 600 mg/kg de poids cor |
| 2 | 0.869 | SPIRONOLACTONE |  | RCP | 5 | conversion (IEC), antagonistes de l’angiotensine II (ARA II), anti-inflammatoires non stéroïdiens (y compris inhibiteurs sélectifs |
| 3 | 0.869 | DICLOFENAC |  | RCP | 9 | Version : 02 Page 9 sur 18 Version : 01 adéquate et une surveillance de la fonction rénale après le début du traitement concomitan |
| 4 | 0.867 | DICLOFENAC |  | RCP | 10 | Page 10 sur 22 Version : 04 Associations faisant l'objet de précautions d’emploi + Anticoagulants (autres que les anticoagulants o |
| 5 | 0.865 | VALSARTAN |  | RCP | 23 | Chez certaines personnes âgées, des concentrations sanguines du valsartan légèrement plus élevées que chez des sujets jeunes ont é |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.030 | DICLOFENAC |  | RCP | 10 | Page 10 sur 22 Version : 04 Associations faisant l'objet de précautions d’emploi + Anticoagulants (autres que les anticoagulants o |
| 2 | 0.027 | DICLOFENAC | biofenac | RCP | 10 | Version : 02 Page 10 sur 27 Version : 03 Précautions d’emploi Au cours de traitement prolongé, il est recommandé de contrôler la f |
| 3 | 0.027 | NÉBIVOLOL |  | RCP | 14 | Les deux énantiomères du nébivolol sont rapidement absorbés après administration orale. L'absorption du nébivolol n'est pas influe |
| 4 | 0.026 | DICLOFENAC | biofenac | RCP | 12 | Version : 02 Page 12 sur 27 Version : 03 hémorragique chez des patients traités par une association concomitante de diclofénac et  |
| 5 | 0.025 | METRONIDAZOLE |  | Notice | 2 | vertiges lors du passage en position debout (voir rubrique 4). Si ces symptômes surviennent, arrêtez d’utiliser ce médicament car  |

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
| 1 | 18.865 | DICLOFENAC | biofenac | RCP | 22 | Version : 02 Page 22 sur 27 Version : 03 d’utilisation d’une dose de diclofénac de 2 à 3 mg/kg de poids corporel ont été comparées |
| 2 | 18.028 | DICLOFENAC |  | RCP | 19 | Page 19 sur 22 Version : 04 BIOFENAC® LP 75mg, permet également d’administrer la dose maximale de 150mg /jour, en deux prises dist |
| 3 | 16.211 | MÉTHYLDOPA |  | RCP | 5 | Surveillance de la tension artérielle et adaptation posologique de l'antihypertenseur si nécessaire. + Lithium Augmentation de la  |
| 4 | 14.728 | DICLOFENAC | biofenac | RCP | 10 | Version : 02 Page 10 sur 27 Version : 03 Précautions d’emploi Au cours de traitement prolongé, il est recommandé de contrôler la f |
| 5 | 14.017 | DICLOFENAC |  | RCP | 16 | Version : 02 Page 16 sur 18 Version : 01 Les comprimés de diclofénac ont un début d'action rapide et conviennent donc au traitemen |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.867 | DICLOFENAC |  | RCP | 9 | Version : 02 Page 9 sur 18 Version : 01 adéquate et une surveillance de la fonction rénale après le début du traitement concomitan |
| 2 | 0.866 | SPIRONOLACTONE |  | RCP | 5 | conversion (IEC), antagonistes de l’angiotensine II (ARA II), anti-inflammatoires non stéroïdiens (y compris inhibiteurs sélectifs |
| 3 | 0.865 | VALSARTAN |  | RCP | 23 | Chez certaines personnes âgées, des concentrations sanguines du valsartan légèrement plus élevées que chez des sujets jeunes ont é |
| 4 | 0.865 | IBUPROFENE | gelfen | RCP | 7 | 7 6. Données pharmaceutiques 6.1. Liste des excipients Carbomère, Triethanolamine, Alcool Ethylique, Propylène Glycol, eau purifié |
| 5 | 0.864 | VALSARTAN |  | RCP | 24 | Lors des études non cliniques de sécurité, l’administration chez le rat de fortes doses de valsartan (200 à 600 mg/kg de poids cor |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.030 | DICLOFENAC | biofenac | RCP | 10 | Version : 02 Page 10 sur 27 Version : 03 Précautions d’emploi Au cours de traitement prolongé, il est recommandé de contrôler la f |
| 2 | 0.029 | METRONIDAZOLE |  | Notice | 2 | vertiges lors du passage en position debout (voir rubrique 4). Si ces symptômes surviennent, arrêtez d’utiliser ce médicament car  |
| 3 | 0.025 | PARACETAMOL |  | RCP | 7 | personnes hémophiles. Il n’affecte pas le niveau d’acide urique et son élimination dans l’urine. Il peut être utilisé dans tous le |
| 4 | 0.024 | DICLOFENAC |  | RCP | 8 | Page 8 sur 22 Version : 04 Les patients présentant une intolérance au fructose, un syndrome de malabsorption du glucose et du gala |
| 5 | 0.016 | DICLOFENAC | biofenac | RCP | 22 | Version : 02 Page 22 sur 27 Version : 03 d’utilisation d’une dose de diclofénac de 2 à 3 mg/kg de poids corporel ont été comparées |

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
| 1 | 34.918 | CLINDAMYCINE | clinaram | Autre document PDF | 5 | CLINARAM150mggelule:équivalentsenAlgerie/DwaDZ Controle plus fréquent de I'INR. Adaptation AugmentationdeI'effetdeI'antivitamineK  |
| 2 | 34.331 | CLINDAMYCINE | derma-t | Autre document PDF | 5 | DERMA-T1%(10mg/ml):équivalentsenAlgerie/DwaDZ Précaution d'emploi Aucunmedicamentacettesubstancedanslanomenclature SUBSTANCE ANTIV |
| 3 | 34.331 | CLINDAMYCINE | derma-t | Autre document PDF | 5 | DERMA-T1%(10mg/ml):équivalentsenAlgerie/DwaDZ Précaution d'emploi Aucunmedicamentacettesubstancedanslanomenclature SUBSTANCE ANTIV |
| 4 | 32.917 | CLINDAMYCINE | acnestop | Autre document PDF | 5 | ACNESTOP 1% (10 mg/ml): équivalents en Algerie/ DwaDZ ADSORBANTS Précaution d'emploi Aucun médicament a cette substance dansla nom |
| 5 | 26.823 | GENTAMICINE | s_genta | Autre document PDF | 6 | S-GENTA 10 mg/ml :équivalents en Algerie/DwaDZ CONDUITE A TENIR RISQUES Surveillance delafonction renale. L'augmentation de la nep |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.871 | AMOXICILLINE + ACIDE CLAVULANIQUE | AMOXICILLINE_ACIDE_CLAVULANIQUE_ALMUS | RCP | 17 | Les concentrations sériques d’amoxicilline et d’acide clavulanique obtenues avec l’association amoxicilline/acide clavulanique son |
| 2 | 0.867 | CLINDAMYCINE |  | RCP | 5 | BasedeDonnéesPubliquedesMedicaments ·Curarisants Potentialisation des curares lorsque I'antibiotique est administre par voie paren |
| 3 | 0.867 | COTRIMOXAZOLE |  | RCP | 3 | manifestations précoces d’une activation immunitaire pathologique doivent être immédiatement examinés. Si le diagnostic de lymphoh |
| 4 | 0.864 | CLINDAMYCINE |  | RCP | 9 | BasedeDonneesPubliquedesMedicaments Corynebacterium jeikeium Enterocoques(autres que Enterococcusfaecium) Listeria Nocardiaasteroi |
| 5 | 0.864 | AMOXICILLINE + ACIDE CLAVULANIQUE | AMOXICILLINE_ACIDE_CLAVULANIQUE_ALMUS | RCP | 5 | L’association amoxicilline/acide clavulanique doit être évitée en cas de suspicion de mononucléose infectieuse, car la survenue d’ |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.031 | CLINDAMYCINE | clinaram | Autre document PDF | 5 | CLINARAM150mggelule:équivalentsenAlgerie/DwaDZ Controle plus fréquent de I'INR. Adaptation AugmentationdeI'effetdeI'antivitamineK  |
| 2 | 0.031 | CLINDAMYCINE |  | RCP | 5 | BasedeDonnéesPubliquedesMedicaments ·Curarisants Potentialisation des curares lorsque I'antibiotique est administre par voie paren |
| 3 | 0.030 | CLINDAMYCINE |  | RCP | 9 | BasedeDonneesPubliquedesMedicaments Corynebacterium jeikeium Enterocoques(autres que Enterococcusfaecium) Listeria Nocardiaasteroi |
| 4 | 0.029 | CLINDAMYCINE |  | RCP | 10 | BasedeDonneesPubliquedesMedicaments sujet sain. La demi-vie biologique moyenne est de 2,5 heures. Liaisonauxproteinesplasmatiques  |
| 5 | 0.016 | AMOXICILLINE + ACIDE CLAVULANIQUE | AMOXICILLINE_ACIDE_CLAVULANIQUE_ALMUS | RCP | 17 | Les concentrations sériques d’amoxicilline et d’acide clavulanique obtenues avec l’association amoxicilline/acide clavulanique son |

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
| 1 | 34.965 | GENTAMICINE | gentacine | Autre document PDF | 4 | GENTACINE40mg/ml(80mg/2ml):équivalents/DwaDZ D06AX D06A antibiotiques et agents D autres antibiotiques a usage < antibiotiques a u |
| 2 | 34.272 | GENTAMICINE | genta_80 | Autre document PDF | 4 | GENTA 80 40 mg/ml(80 mg/2 ml) :équivalents/ DwaDZ Classification ATC Anatomical TherapeuticChemical—ClassificationOMS D06 D06AX D0 |
| 3 | 33.868 | GENTAMICINE | gentacine | Autre document PDF | 4 | GENTACINE40mg/ml(80mg/2ml):équivalents/DwaDZ D06AX D06A antibiotiques et agents D autres antibiotiques a usage < antibiotiques a u |
| 4 | 33.206 | GENTAMICINE | genta_80 | Autre document PDF | 4 | GENTA 80 40 mg/ml(80 mg/2 ml) :équivalents/ DwaDZ Classification ATC Anatomical TherapeuticChemical—ClassificationOMS D06 D06AX D0 |
| 5 | 30.174 | NAPROXENE |  | Autre document PDF | 8 | Intervention: During concomitant use of naproxen sodium and pemetrexed, in patients with renal impairment whose creatinine clearan |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.859 | TRAMADOL | TRAMADOL ARROW | RCP | 5 | En cas de suspicion de syndrome sérotoninergique, une réduction de dose ou un arrêt du traitement devra être envisagé(e) en foncti |
| 2 | 0.859 | ENALAPRIL |  | RCP | 12 | BasedeDonnéesPubliquedesMedicaments Les nouveau-nes de meres traitées par IEC doivent étre étroitement surveillés sur le plan tens |
| 3 | 0.857 | LÉVOFLOXACINE |  | RCP | OCR — pagination non précisée | pharmacocinétique de la lévofloxacine n’était pas significativement affectée d’un point de vue clinique lorsqu’elle était administ |
| 4 | 0.856 | DICLOFENAC |  | RCP | 9 | Version : 02 Page 9 sur 18 Version : 01 adéquate et une surveillance de la fonction rénale après le début du traitement concomitan |
| 5 | 0.855 | PARACETAMOL |  | RCP | 3 | de doses élevées de paracétamol, en particulier en association avec du dextropropoxyphène ou de la codéine. La prudence est recomm |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.026 | TRAMADOL | TRAMADOL ARROW | RCP | 9 | L'administration simultanée ou antérieure de carbamazépine (inducteur enzymatique) peut réduire les effets analgésiques et raccour |
| 2 | 0.025 | NÉFOPAM |  | RCP | 4 | + Autres médicaments sédatifs Dérivés morphiniques (analgésiques, antitussifs et traitements de substitution), neuroleptiques, bar |
| 3 | 0.016 | GENTAMICINE | gentacine | Autre document PDF | 4 | GENTACINE40mg/ml(80mg/2ml):équivalents/DwaDZ D06AX D06A antibiotiques et agents D autres antibiotiques a usage < antibiotiques a u |
| 4 | 0.016 | TRAMADOL | TRAMADOL ARROW | RCP | 5 | En cas de suspicion de syndrome sérotoninergique, une réduction de dose ou un arrêt du traitement devra être envisagé(e) en foncti |
| 5 | 0.016 | ENALAPRIL |  | RCP | 12 | BasedeDonnéesPubliquedesMedicaments Les nouveau-nes de meres traitées par IEC doivent étre étroitement surveillés sur le plan tens |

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
| 1 | 21.455 | GENTAMICINE | genta_80 | Autre document PDF | 5 | GENTA 80 40 mg/ml(80mg/2ml) :équivalents/ DwaDZ A prendre en compte Contre-indication CLASSE AUTRESAMINOSIDES CONDUITE A TENIR RIS |
| 2 | 21.414 | GENTAMICINE | genta_80 | Autre document PDF | 5 | GENTA 80 40 mg/ml(80mg/2ml) :équivalents/ DwaDZ A prendre en compte Contre-indication CLASSE AUTRESAMINOSIDES CONDUITE A TENIR RIS |
| 3 | 18.724 | GENTAMICINE | genta_80 | RCP | 6 | BasedeDonneesPubliquedesMedicaments ·Cirrhose de grades B et C selon la classification de Child-Pugh, · Myasthénie, d'injection, · |
| 4 | 17.862 | GENTAMICINE | s_genta | Autre document PDF | 5 | S-GENTA 10 mg/ml : équivalents en Algerie/DwaDZ Aucune conduite spécifique indiquée par la Risque de potentialisation de la toxici |
| 5 | 17.500 | GENTAMICINE | s_genta | Autre document PDF | 5 | S-GENTA 10 mg/ml : équivalents en Algerie/DwaDZ Aucune conduite spécifique indiquée par la Risque de potentialisation de la toxici |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.858 | GENTAMICINE | genta_80 | RCP | 6 | BasedeDonneesPubliquedesMedicaments ·Cirrhose de grades B et C selon la classification de Child-Pugh, · Myasthénie, d'injection, · |
| 2 | 0.855 | DICLOFENAC |  | RCP | 9 | Version : 02 Page 9 sur 18 Version : 01 adéquate et une surveillance de la fonction rénale après le début du traitement concomitan |
| 3 | 0.854 | AMOXICILLINE + ACIDE CLAVULANIQUE | AMOXICILLINE_ACIDE_CLAVULANIQUE_ALMUS | RCP | 5 | L’association amoxicilline/acide clavulanique doit être évitée en cas de suspicion de mononucléose infectieuse, car la survenue d’ |
| 4 | 0.852 | GENTAMICINE | genta_80 | RCP | 3 | BasedeDonneesPubliquedesMedicaments Les schémas d'administration sont identiques pour la voie intraveineuse et pour la voie intram |
| 5 | 0.852 | CÉLÉCOXIB | CELEBREX | RCP | 3 | Le risque d’effets indésirables dose-dépendants étant plus élevé, il convient d’administrer avec précaution le célécoxib aux patie |

**Hybrid** - Hit@3: True

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.032 | GENTAMICINE | genta_80 | RCP | 6 | BasedeDonneesPubliquedesMedicaments ·Cirrhose de grades B et C selon la classification de Child-Pugh, · Myasthénie, d'injection, · |
| 2 | 0.030 | GENTAMICINE | gentacine | Autre document PDF | 5 | GENTACINE40mg/ml(80mg/2ml):équivalents/DwaDZ A prendre en compte : -en cas d'administrations successives Substances de la classe ( |
| 3 | 0.029 | GENTAMICINE | gentacine | Autre document PDF | 5 | GENTACINE40mg/ml(80mg/2ml):équivalents/DwaDZ A prendre en compte : -en cas d'administrations successives Substances de la classe ( |
| 4 | 0.028 | GENTAMICINE | s_genta | Autre document PDF | 6 | S-GENTA 10 mg/ml :équivalents en Algerie/DwaDZ CONDUITE A TENIR RISQUES Surveillance delafonction renale. L'augmentation de la nep |
| 5 | 0.016 | GENTAMICINE | genta_80 | Autre document PDF | 5 | GENTA 80 40 mg/ml(80mg/2ml) :équivalents/ DwaDZ A prendre en compte Contre-indication CLASSE AUTRESAMINOSIDES CONDUITE A TENIR RIS |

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
| 1 | 31.922 | NIFEDIPINE |  | Autre document PDF | OCR — pagination non précisée | Drug Interactions Nifedipine is mainly eliminated by metabolism and is a substrate of CYP3A. Inhibitors and inducers of CYP3A can  |
| 2 | 30.174 | NAPROXENE |  | Autre document PDF | 8 | Intervention: During concomitant use of naproxen sodium and pemetrexed, in patients with renal impairment whose creatinine clearan |
| 3 | 29.525 | NAPROXENE |  | Autre document PDF | 13 | Advise females of reproductive potential who desire pregnancy that NSAIDs, including naproxen sodium, may be associated with a rev |
| 4 | 29.358 | NAPROXENE |  | Autre document PDF | 7 | Nervous System:anxiety, asthenia, confusion, nervousness, paresthesia, somnolence, tremors, convulsions, coma, hallucinations Resp |
| 5 | 27.644 | CLINDAMYCINE | derma-t | Autre document PDF | 4 | DERMA-T 1%(10 mg/ml):équivalents en Algerie/DwaDZ clindamycine Autres médicaments avec la meme DCI médicament(s)enregistré(s)conte |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.869 | MELOXICAM |  | Notice | 17 | MINISTÈRE DU TRAVAIL, DE LA SANTÉ, DES SOLIDARITÉS ET DES FAMILLES https:// /medicament/66904340/extrait#tab-notice 17/17 |
| 2 | 0.866 | MELOXICAM |  | RCP | 10 | Lors de l'utilisation concomitante de méloxicam avec le pémétrexed chez les patients présentant une clairance de la créatinine all |
| 3 | 0.866 | NÉFOPAM |  | Autre document PDF | 8 | formulation, the gap in regulation regarding oral use of intravenous form, and the established practice based on empirical experie |
| 4 | 0.865 | DICLOFENAC | biofenac | Notice | 14 | 08013 BARCELONE ESPAGNE Noms du médicament dans les Etats membres de l'Espace Economique Européen Sans objet. La dernière date à l |
| 5 | 0.864 | ENALAPRIL |  | Notice | 13 | Base de DonneesPublique des Medicaments Sans objet. La derniere date a laquelle cette notice a étérevisee est: [acompleterulterieu |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.016 | MELOXICAM |  | Notice | 17 | MINISTÈRE DU TRAVAIL, DE LA SANTÉ, DES SOLIDARITÉS ET DES FAMILLES https:// /medicament/66904340/extrait#tab-notice 17/17 |
| 2 | 0.016 | NIFEDIPINE |  | Autre document PDF | OCR — pagination non précisée | Drug Interactions Nifedipine is mainly eliminated by metabolism and is a substrate of CYP3A. Inhibitors and inducers of CYP3A can  |
| 3 | 0.016 | MELOXICAM |  | RCP | 10 | Lors de l'utilisation concomitante de méloxicam avec le pémétrexed chez les patients présentant une clairance de la créatinine all |
| 4 | 0.016 | NAPROXENE |  | Autre document PDF | 8 | Intervention: During concomitant use of naproxen sodium and pemetrexed, in patients with renal impairment whose creatinine clearan |
| 5 | 0.016 | NAPROXENE |  | Autre document PDF | 13 | Advise females of reproductive potential who desire pregnancy that NSAIDs, including naproxen sodium, may be associated with a rev |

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
| 1 | 48.354 | SPIRONOLACTONE |  | Notice | 2 | 1. QU’EST-CE QUE ALDACTONE 75 mg, comprimé sécable ET DANS QUELS CAS EST-IL UTILISE ? Classe pharmacothérapeutique : Diurétiques é |
| 2 | 44.323 | SPIRONOLACTONE |  | RCP | 6 | Hypotension et altération de la fonction rénale Une diurèse excessive peut entraîner une déshydratation symptomatique, une hypoten |
| 3 | 40.951 | SPIRONOLACTONE |  | Notice | 4 | · médicaments de la même famille que la spironolactone (diurétiques épargneurs de potassium : tels que l’amiloride, le canrénoate  |
| 4 | 40.930 | SPIRONOLACTONE |  | RCP | 4 | Ce médicament ne doit jamais être utilisé en cas de : · insuffisance rénale sévère ou aiguë notamment : anurie, dysfonctionnement  |
| 5 | 40.912 | LOSARTAN |  | Autre document PDF | 2 | DailyMed-LOSARTANPOTASSIUM 25 MG-losartan potassium tablet,film coated LOSARTAN POTASSIUM 50 MG-losarta... BOXEDWARNING (WHAT IS T |

**Semantic** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.895 | DICLOFENAC | biofenac | RCP | 10 | Version : 02 Page 10 sur 27 Version : 03 Précautions d’emploi Au cours de traitement prolongé, il est recommandé de contrôler la f |
| 2 | 0.895 | SPIRONOLACTONE |  | RCP | 4 | Ce médicament ne doit jamais être utilisé en cas de : · insuffisance rénale sévère ou aiguë notamment : anurie, dysfonctionnement  |
| 3 | 0.894 | SPIRONOLACTONE |  | RCP | 7 | Hyperkaliémie potentiellement létale notamment chez l'insuffisant rénal (addition des effets hyperkaliémiants). Contre-indiquée sa |
| 4 | 0.890 | LOSARTAN |  | Autre document PDF | 4 | • Hypersensibilité à la substance active ou à l'un des excipients cités dans la rubrique 6.1 « liste des excipients ». • Deuxième  |
| 5 | 0.889 | SPIRONOLACTONE |  | Notice | 2 | 1. QU’EST-CE QUE ALDACTONE 75 mg, comprimé sécable ET DANS QUELS CAS EST-IL UTILISE ? Classe pharmacothérapeutique : Diurétiques é |

**Hybrid** - Hit@3: False

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.032 | SPIRONOLACTONE |  | Notice | 2 | 1. QU’EST-CE QUE ALDACTONE 75 mg, comprimé sécable ET DANS QUELS CAS EST-IL UTILISE ? Classe pharmacothérapeutique : Diurétiques é |
| 2 | 0.032 | SPIRONOLACTONE |  | RCP | 4 | Ce médicament ne doit jamais être utilisé en cas de : · insuffisance rénale sévère ou aiguë notamment : anurie, dysfonctionnement  |
| 3 | 0.030 | SPIRONOLACTONE |  | RCP | 6 | Hypotension et altération de la fonction rénale Une diurèse excessive peut entraîner une déshydratation symptomatique, une hypoten |
| 4 | 0.030 | SPIRONOLACTONE |  | RCP | 13 | Des troubles électrolytiques et une hyponatrémie peuvent être observés. Sous spironolactone, le potassium sérique peut augmenter m |
| 5 | 0.030 | SPIRONOLACTONE |  | RCP | 7 | Hyperkaliémie potentiellement létale notamment chez l'insuffisant rénal (addition des effets hyperkaliémiants). Contre-indiquée sa |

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
| 1 | 32.850 | NAPROXENE |  | Autre document PDF | 8 | Intervention: During concomitant use of naproxen sodium and pemetrexed, in patients with renal impairment whose creatinine clearan |
| 2 | 32.301 | NAPROXENE |  | Autre document PDF | 7 | Nervous System:anxiety, asthenia, confusion, nervousness, paresthesia, somnolence, tremors, convulsions, coma, hallucinations Resp |
| 3 | 30.990 | LOSARTAN |  | Autre document PDF | 8 | La prudence s'impose en cas de co-administration de lithium et de losartan. Si cette association s'avère indispensable, il est rec |
| 4 | 30.961 | NAPROXENE |  | Autre document PDF | 13 | Advise females of reproductive potential who desire pregnancy that NSAIDs, including naproxen sodium, may be associated with a rev |
| 5 | 29.220 | PIROXICAM |  | RCP | 3 | Page 3 sur 8 Page 3 sur 8 néphrotique et d'insuffisance rénale ont également été rapportés avec le piroxicam pour application loca |

**Semantic** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.875 | LOSARTAN |  | Autre document PDF | 7 | blocage du SRAA par co-administration d’un IEC, d’un antagoniste des récepteurs de l'angiotensine II ou de l’aliskiren n'est donc  |
| 2 | 0.875 | LOSARTAN |  | Autre document PDF | 17 | Dans l'étude ELITE II, 50 mg de losartan une fois par jour (dose initiale de 12,5 mg, augmentée à 25 mg puis à 50 mg une fois par  |
| 3 | 0.875 | LOSARTAN |  | Autre document PDF | 15 | (p = 0,021, intervalle de confiance à 95 % 0,77-0,98) par rapport à l'aténolol pour le critère composite principal. Cette réductio |
| 4 | 0.873 | LOSARTAN |  | Autre document PDF | 6 | Comme avec d'autres traitements antihypertenseurs, une baisse trop importante de la pression artérielle chez les patients atteints |
| 5 | 0.870 | LOSARTAN |  | Autre document PDF | 19 | placebo. Aucune corrélation significative n'a été notée entre la diminution de la protéinurie et celle de la pression artérielle,  |

**Hybrid** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.031 | LOSARTAN |  | Autre document PDF | 7 | blocage du SRAA par co-administration d’un IEC, d’un antagoniste des récepteurs de l'angiotensine II ou de l’aliskiren n'est donc  |
| 2 | 0.029 | LOSARTAN |  | Autre document PDF | 8 | La prudence s'impose en cas de co-administration de lithium et de losartan. Si cette association s'avère indispensable, il est rec |
| 3 | 0.025 | MELOXICAM |  | RCP | 10 | Lors de l'utilisation concomitante de méloxicam avec le pémétrexed chez les patients présentant une clairance de la créatinine all |
| 4 | 0.024 | VALSARTAN |  | RCP | 9 | Une surveillance des concentrations plasmatiques de potassium est recommandée en cas d’association jugée nécessaire de valsartan a |
| 5 | 0.016 | NAPROXENE |  | Autre document PDF | 8 | Intervention: During concomitant use of naproxen sodium and pemetrexed, in patients with renal impairment whose creatinine clearan |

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
| 1 | 45.463 | LOSARTAN | COZZAR | Nomenclature | nom commercial COZZAR | COZZAR est un nom commercial de la DCI losartan (dénomination commune internationale : losartan). Nomenclature pharmaceutique algé |
| 2 | 44.190 | LOSARTAN POTASSIUM | COZZAR / COZAAR | Nomenclature | nom commercial COZZAR / COZAAR | COZZAR / COZAAR est un nom commercial de la DCI Losartan potassium (dénomination commune internationale : Losartan potassium). Nom |
| 3 | 36.636 | LOSARTAN |  | Nomenclature | DCI losartan | Nomenclature pharmaceutique algérienne — DCI losartan (code ATC C09CA01, classe Antihypertenseurs). Liste des formes pharmaceutiqu |
| 4 | 34.819 | LOSARTAN POTASSIUM |  | Nomenclature | DCI Losartan potassium | Nomenclature pharmaceutique algérienne — DCI Losartan potassium (code ATC , classe ). Liste des formes pharmaceutiques, dosages et |
| 5 | 32.888 | LOSARTAN | cozzar | Autre document PDF | 1 | COZZAR50mg:équivalentsenAlgerie/DwaDZ DwaDZ — DCI-DENOMINATIONCOMMUNEINTERNATIONALE Medicament actif LOSARTANPOTASSIQUE COZZAR 50  |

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
| 1 | 41.076 | CLINDAMYCINE | ACNESTOP | Nomenclature | nom commercial ACNESTOP | ACNESTOP est un nom commercial de la DCI clindamycine (dénomination commune internationale : clindamycine). Nomenclature pharmaceu |
| 2 | 39.634 | CLINDAMYCINE | acnestop | Autre document PDF | OCR — pagination non précisée | ACNESTOP 1% (10 mg/ml) : é quivalents en Algerie I DwaDZ s une interface claire sur PC. WPS PDF DwaDZ MedicamentactifV ACNESTOP 1% |
| 3 | 37.758 | CLINDAMYCINE | acnestop | Autre document PDF | OCR — pagination non précisée | substance activedeACNESTOP1%(10MG/ML) La substance active de ACNESTOP 1% (1OMG/ML) est CLINDAMYCINE PHOSPHATE EXPRIME EN .CLINDAMY |
| 4 | 37.100 | CLINDAMYCINE | acnestop | Autre document PDF | 2 | ACNESTOP1%(10mg/ml):équivalentsenAlgerie/DwaDZ IDENTIFICATION REPERES CLINDAMYCINE DCI (Substance PPA PHOSPHATE EXPRIME active) Pr |
| 5 | 35.267 | CLINDAMYCINE | acnestop | Autre document PDF | 4 | ACNESTOP1%(10mg/ml):équivalents enAlgerie/DwaDZ anti-infectieuxpourle préparations anti-acneiques a préparations anti-acnéiques pr |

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
| 3 | 0.030 | CLINDAMYCINE | acnestop | Autre document PDF | 7 | ACNESTOP1%(10mg/ml):équivalentsenAlgerie/DwaDZ https://www. /medicament/enregistrement/1821/acnestop-1-10mg-ml-gel-dermique#intera |
| 4 | 0.030 | CLINDAMYCINE | acnestop | Autre document PDF | OCR — pagination non précisée | Interactions médicamenteuses Interactions de la substance active avec d'autres médicaments, selon le Thesaurus de I'ANsM (France). |
| 5 | 0.029 | CLINDAMYCINE | acnestop | Autre document PDF | 2 | ACNESTOP1%(10mg/ml):équivalentsenAlgerie/DwaDZ IDENTIFICATION REPERES CLINDAMYCINE DCI (Substance PPA PHOSPHATE EXPRIME active) Pr |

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
| 1 | 20.689 | SPIRONOLACTONE |  | Notice | 5 | ALDACTONE 75 mg, comprimé sécable contient du lactose et du sodium. Si votre médecin vous a informé(e) d'une intolérance à certain |
| 2 | 18.903 | PARACETAMOL | panadol | RCP | 2 | 2 Le paracétamol doit être administré avec précautions dans les situations suivantes :  Contient du paracétamol. Ne pas utiliser  |
| 3 | 18.831 | PIROXICAM |  | RCP | 3 | Page 3 sur 8 Page 3 sur 8 néphrotique et d'insuffisance rénale ont également été rapportés avec le piroxicam pour application loca |
| 4 | 18.804 | PERINDOPRIL | coversyl | Autre document PDF | 2 | COVERSYL10mg:équivalentsenAlgerie/DwaDZ DATES & ENREGISTREMENT Date 2009-08-27 d'enregistrement Date de fin de 2025-07-20 validite |
| 5 | 18.687 | CLINDAMYCINE | acnestop | Autre document PDF | OCR — pagination non précisée | Interactions médicamenteuses Interactions de la substance active avec d'autres médicaments, selon le Thesaurus de I'ANsM (France). |

**Semantic** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.848 | NÉFOPAM |  | Notice | 8 | MINISTÈRE DU TRAVAIL, DE LA SANTÉ, DES SOLIDARITÉS ET DES FAMILLES https:// /medicament/68701965/extrait#tab-notice 8/8 |
| 2 | 0.848 | NÉFOPAM |  | Autre document PDF | 8 | formulation, the gap in regulation regarding oral use of intravenous form, and the established practice based on empirical experie |
| 3 | 0.846 | MELOXICAM |  | RCP | 5 | lésions des muqueuses) sont présents, le traitement par méloxicam doit être arrêté. Le diagnostic précoce et l’arrêt immédiat de t |
| 4 | 0.845 | LÉVOFLOXACINE |  | RCP | OCR — pagination non précisée | pharmacocinétique de la lévofloxacine n’était pas significativement affectée d’un point de vue clinique lorsqu’elle était administ |
| 5 | 0.844 | MELOXICAM |  | Notice | 17 | MINISTÈRE DU TRAVAIL, DE LA SANTÉ, DES SOLIDARITÉS ET DES FAMILLES https:// /medicament/66904340/extrait#tab-notice 17/17 |

**Hybrid** - Hit@3: Not applicable

| # | score | DCI | product | document | page | excerpt |
|---|---|---|---|---|---|---|
| 1 | 0.026 | COTRIMOXAZOLE |  | RCP | 3 | dihydrofolate réductase bactérienne est utilisée comme protéine de liaison. Cependant, il n'y a pas d'interférence si le méthotrex |
| 2 | 0.016 | NÉFOPAM |  | Notice | 8 | MINISTÈRE DU TRAVAIL, DE LA SANTÉ, DES SOLIDARITÉS ET DES FAMILLES https:// /medicament/68701965/extrait#tab-notice 8/8 |
| 3 | 0.016 | SPIRONOLACTONE |  | Notice | 5 | ALDACTONE 75 mg, comprimé sécable contient du lactose et du sodium. Si votre médecin vous a informé(e) d'une intolérance à certain |
| 4 | 0.016 | NÉFOPAM |  | Autre document PDF | 8 | formulation, the gap in regulation regarding oral use of intravenous form, and the established practice based on empirical experie |
| 5 | 0.016 | PARACETAMOL | panadol | RCP | 2 | 2 Le paracétamol doit être administré avec précautions dans les situations suivantes :  Contient du paracétamol. Ne pas utiliser  |
