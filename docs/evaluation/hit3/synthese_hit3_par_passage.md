# Évaluation Hit@1 / Hit@3 

**Protocole :** les trois méthodes utilisent la normalisation N (nom commercial → DCI) et l'expansion bilingue EN. Les termes anglais sont ajoutés à la requête normalisée.

**Évaluation individuelle :** chaque passage retrouvé dans le Top 10 est enregistré sur une ligne distincte avec son rang, son score, sa DCI, son fichier source et son statut de pertinence.

**Hit@1 :** le premier passage pertinent est au rang 1.

**Hit@3 :** le premier passage pertinent apparaît dans les trois premiers résultats.

**Questions attendues en refus :** elles sont conservées avec Hit@1/Hit@3 = N/A.


## BM25 — activées

| Question | Attendu | 120/20 (5286 passages) | 240/40 (3159 passages) | 500/75 (2171 passages) |
|---|---|---|---|---|
| Q1 | reponse | rang 1 (H@1=1) | rang 1 (H@1=1) | rang 1 (H@1=1) |
| Q2 | reponse | rang 1 (H@1=1) | rang 1 (H@1=1) | rang 1 (H@1=1) |
| Q3 | reponse | rang 6 (H@1=0) | rang 5 (H@1=0) | rang 7 (H@1=0) |
| Q4 | reponse | rang 1 (H@1=1) | rang 1 (H@1=1) | rang 1 (H@1=1) |
| Q5 | reponse | rang 2 (H@1=0) | rang 3 (H@1=0) | rang 2 (H@1=0) |
| Q6 | reponse | >10 (H@1=0) | >10 (H@1=0) | >10 (H@1=0) |
| Q7 | refus | N/A (sans réponse) | N/A (sans réponse) | N/A (sans réponse) |
| Q8 | refus | N/A (sans réponse) | N/A (sans réponse) | N/A (sans réponse) |
| Q9 | reponse | rang 1 (H@1=1) | rang 1 (H@1=1) | rang 1 (H@1=1) |
| Q10 | reponse | rang 9 (H@1=0) | rang 5 (H@1=0) | rang 7 (H@1=0) |
| Q11 | reponse | rang 1 (H@1=1) | rang 1 (H@1=1) | rang 1 (H@1=1) |
| Q12 | reponse | rang 2 (H@1=0) | rang 2 (H@1=0) | rang 2 (H@1=0) |
| Q13 | reponse | rang 1 (H@1=1) | rang 1 (H@1=1) | rang 1 (H@1=1) |
| Q14 | reponse | rang 1 (H@1=1) | rang 1 (H@1=1) | rang 1 (H@1=1) |
| Q15 | refus | N/A (sans réponse) | N/A (sans réponse) | N/A (sans réponse) |
| Q16 | refus | N/A (sans réponse) | N/A (sans réponse) | N/A (sans réponse) |
| Q17 | reponse | >10 (H@1=0) | >10 (H@1=0) | rang 3 (H@1=0) |
| Q18 | reponse | rang 3 (H@1=0) | rang 3 (H@1=0) | rang 3 (H@1=0) |
| Q19 | reponse | rang 4 (H@1=0) | rang 2 (H@1=0) | rang 2 (H@1=0) |
| Q20 | reponse | >10 (H@1=0) | >10 (H@1=0) | >10 (H@1=0) |
| Q21 | reponse | >10 (H@1=0) | >10 (H@1=0) | >10 (H@1=0) |
| Q22 | reponse | rang 4 (H@1=0) | rang 4 (H@1=0) | rang 4 (H@1=0) |
| Q23 | reponse | rang 2 (H@1=0) | rang 1 (H@1=1) | rang 1 (H@1=1) |
| Q24 | reponse | rang 7 (H@1=0) | rang 9 (H@1=0) | rang 6 (H@1=0) |
| Q25 | reponse | >10 (H@1=0) | >10 (H@1=0) | >10 (H@1=0) |
| Q26 | reponse | >10 (H@1=0) | >10 (H@1=0) | rang 10 (H@1=0) |
| Q27 | refus | N/A (sans réponse) | N/A (sans réponse) | N/A (sans réponse) |
| Q28 | reponse | rang 1 (H@1=1) | rang 1 (H@1=1) | rang 1 (H@1=1) |
| Q29 | reponse | rang 1 (H@1=1) | rang 1 (H@1=1) | rang 1 (H@1=1) |
| Q30 | refus | N/A (sans réponse) | N/A (sans réponse) | N/A (sans réponse) |

## Sémantique — activées

| Question | Attendu | 120/20 (5286 passages) | 240/40 (3159 passages) | 500/75 (2171 passages) |
|---|---|---|---|---|
| Q1 | reponse | rang 1 (H@1=1) | rang 1 (H@1=1) | rang 1 (H@1=1) |
| Q2 | reponse | rang 1 (H@1=1) | rang 1 (H@1=1) | rang 1 (H@1=1) |
| Q3 | reponse | rang 3 (H@1=0) | rang 3 (H@1=0) | rang 1 (H@1=1) |
| Q4 | reponse | rang 1 (H@1=1) | rang 1 (H@1=1) | rang 1 (H@1=1) |
| Q5 | reponse | >10 (H@1=0) | >10 (H@1=0) | >10 (H@1=0) |
| Q6 | reponse | rang 2 (H@1=0) | rang 2 (H@1=0) | rang 8 (H@1=0) |
| Q7 | refus | N/A (sans réponse) | N/A (sans réponse) | N/A (sans réponse) |
| Q8 | refus | N/A (sans réponse) | N/A (sans réponse) | N/A (sans réponse) |
| Q9 | reponse | rang 1 (H@1=1) | rang 1 (H@1=1) | rang 1 (H@1=1) |
| Q10 | reponse | rang 2 (H@1=0) | rang 2 (H@1=0) | rang 2 (H@1=0) |
| Q11 | reponse | rang 1 (H@1=1) | rang 1 (H@1=1) | rang 5 (H@1=0) |
| Q12 | reponse | rang 1 (H@1=1) | rang 1 (H@1=1) | rang 1 (H@1=1) |
| Q13 | reponse | rang 2 (H@1=0) | rang 4 (H@1=0) | >10 (H@1=0) |
| Q14 | reponse | >10 (H@1=0) | >10 (H@1=0) | >10 (H@1=0) |
| Q15 | refus | N/A (sans réponse) | N/A (sans réponse) | N/A (sans réponse) |
| Q16 | refus | N/A (sans réponse) | N/A (sans réponse) | N/A (sans réponse) |
| Q17 | reponse | >10 (H@1=0) | >10 (H@1=0) | >10 (H@1=0) |
| Q18 | reponse | >10 (H@1=0) | >10 (H@1=0) | >10 (H@1=0) |
| Q19 | reponse | rang 4 (H@1=0) | rang 3 (H@1=0) | rang 5 (H@1=0) |
| Q20 | reponse | >10 (H@1=0) | >10 (H@1=0) | >10 (H@1=0) |
| Q21 | reponse | >10 (H@1=0) | >10 (H@1=0) | >10 (H@1=0) |
| Q22 | reponse | >10 (H@1=0) | >10 (H@1=0) | >10 (H@1=0) |
| Q23 | reponse | >10 (H@1=0) | >10 (H@1=0) | >10 (H@1=0) |
| Q24 | reponse | >10 (H@1=0) | >10 (H@1=0) | rang 7 (H@1=0) |
| Q25 | reponse | >10 (H@1=0) | >10 (H@1=0) | >10 (H@1=0) |
| Q26 | reponse | >10 (H@1=0) | >10 (H@1=0) | >10 (H@1=0) |
| Q27 | refus | N/A (sans réponse) | N/A (sans réponse) | N/A (sans réponse) |
| Q28 | reponse | rang 1 (H@1=1) | rang 1 (H@1=1) | rang 1 (H@1=1) |
| Q29 | reponse | rang 1 (H@1=1) | rang 1 (H@1=1) | rang 1 (H@1=1) |
| Q30 | refus | N/A (sans réponse) | N/A (sans réponse) | N/A (sans réponse) |

## Hybride — activées

| Question | Attendu | 120/20 (5286 passages) | 240/40 (3159 passages) | 500/75 (2171 passages) |
|---|---|---|---|---|
| Q1 | reponse | rang 1 (H@1=1) | rang 1 (H@1=1) | rang 1 (H@1=1) |
| Q2 | reponse | rang 1 (H@1=1) | rang 1 (H@1=1) | rang 1 (H@1=1) |
| Q3 | reponse | rang 3 (H@1=0) | rang 5 (H@1=0) | rang 2 (H@1=0) |
| Q4 | reponse | rang 1 (H@1=1) | rang 1 (H@1=1) | rang 1 (H@1=1) |
| Q5 | reponse | rang 4 (H@1=0) | rang 5 (H@1=0) | rang 1 (H@1=1) |
| Q6 | reponse | rang 4 (H@1=0) | rang 5 (H@1=0) | rang 7 (H@1=0) |
| Q7 | refus | N/A (sans réponse) | N/A (sans réponse) | N/A (sans réponse) |
| Q8 | refus | N/A (sans réponse) | N/A (sans réponse) | N/A (sans réponse) |
| Q9 | reponse | rang 1 (H@1=1) | rang 1 (H@1=1) | rang 1 (H@1=1) |
| Q10 | reponse | rang 2 (H@1=0) | rang 1 (H@1=1) | rang 1 (H@1=1) |
| Q11 | reponse | rang 1 (H@1=1) | rang 1 (H@1=1) | rang 1 (H@1=1) |
| Q12 | reponse | rang 1 (H@1=1) | rang 1 (H@1=1) | rang 1 (H@1=1) |
| Q13 | reponse | rang 1 (H@1=1) | rang 2 (H@1=0) | rang 4 (H@1=0) |
| Q14 | reponse | rang 3 (H@1=0) | rang 2 (H@1=0) | rang 2 (H@1=0) |
| Q15 | refus | N/A (sans réponse) | N/A (sans réponse) | N/A (sans réponse) |
| Q16 | refus | N/A (sans réponse) | N/A (sans réponse) | N/A (sans réponse) |
| Q17 | reponse | >10 (H@1=0) | >10 (H@1=0) | rang 9 (H@1=0) |
| Q18 | reponse | rang 9 (H@1=0) | rang 4 (H@1=0) | rang 9 (H@1=0) |
| Q19 | reponse | rang 3 (H@1=0) | rang 3 (H@1=0) | rang 3 (H@1=0) |
| Q20 | reponse | >10 (H@1=0) | >10 (H@1=0) | >10 (H@1=0) |
| Q21 | reponse | >10 (H@1=0) | >10 (H@1=0) | >10 (H@1=0) |
| Q22 | reponse | rang 8 (H@1=0) | >10 (H@1=0) | rang 9 (H@1=0) |
| Q23 | reponse | rang 6 (H@1=0) | rang 2 (H@1=0) | rang 3 (H@1=0) |
| Q24 | reponse | rang 5 (H@1=0) | rang 3 (H@1=0) | rang 2 (H@1=0) |
| Q25 | reponse | >10 (H@1=0) | >10 (H@1=0) | >10 (H@1=0) |
| Q26 | reponse | >10 (H@1=0) | >10 (H@1=0) | >10 (H@1=0) |
| Q27 | refus | N/A (sans réponse) | N/A (sans réponse) | N/A (sans réponse) |
| Q28 | reponse | rang 1 (H@1=1) | rang 1 (H@1=1) | rang 1 (H@1=1) |
| Q29 | reponse | rang 1 (H@1=1) | rang 1 (H@1=1) | rang 1 (H@1=1) |
| Q30 | refus | N/A (sans réponse) | N/A (sans réponse) | N/A (sans réponse) |

## Synthèse des résultats

| Méthode | Découpage | Hit@1 | Hit@3 | Questions avec réponse |
|---|---:|---:|---:|---:|
| BM25 | 120/20 | 9/24 | 13/24 | 24 |
| BM25 | 240/40 | 10/24 | 14/24 | 24 |
| BM25 | 500/75 | 10/24 | 15/24 | 24 |
| Sémantique | 120/20 | 8/24 | 12/24 | 24 |
| Sémantique | 240/40 | 8/24 | 12/24 | 24 |
| Sémantique | 500/75 | 8/24 | 9/24 | 24 |
| Hybride | 120/20 | 9/24 | 13/24 | 24 |
| Hybride | 240/40 | 9/24 | 14/24 | 24 |
| Hybride | 500/75 | 10/24 | 15/24 | 24 |

## Résultats des questions neuves (Q9–Q16)

Les questions attendues en refus sont affichées comme N/A et ne sont pas incluses dans les taux Hit.


### BM25

| Question | Attendu | 120/20 | 240/40 | 500/75 |
|---|---|---|---|---|
| Q9 | reponse | rang 1 (H@1=1) | rang 1 (H@1=1) | rang 1 (H@1=1) |
| Q10 | reponse | rang 9 (H@1=0) | rang 5 (H@1=0) | rang 7 (H@1=0) |
| Q11 | reponse | rang 1 (H@1=1) | rang 1 (H@1=1) | rang 1 (H@1=1) |
| Q12 | reponse | rang 2 (H@1=0) | rang 2 (H@1=0) | rang 2 (H@1=0) |
| Q13 | reponse | rang 1 (H@1=1) | rang 1 (H@1=1) | rang 1 (H@1=1) |
| Q14 | reponse | rang 1 (H@1=1) | rang 1 (H@1=1) | rang 1 (H@1=1) |
| Q15 | refus | N/A (sans réponse) | N/A (sans réponse) | N/A (sans réponse) |
| Q16 | refus | N/A (sans réponse) | N/A (sans réponse) | N/A (sans réponse) |
| Q17 | reponse | >10 (H@1=0) | >10 (H@1=0) | rang 3 (H@1=0) |
| Q18 | reponse | rang 3 (H@1=0) | rang 3 (H@1=0) | rang 3 (H@1=0) |
| Q19 | reponse | rang 4 (H@1=0) | rang 2 (H@1=0) | rang 2 (H@1=0) |
| Q20 | reponse | >10 (H@1=0) | >10 (H@1=0) | >10 (H@1=0) |
| Q21 | reponse | >10 (H@1=0) | >10 (H@1=0) | >10 (H@1=0) |
| Q22 | reponse | rang 4 (H@1=0) | rang 4 (H@1=0) | rang 4 (H@1=0) |
| Q23 | reponse | rang 2 (H@1=0) | rang 1 (H@1=1) | rang 1 (H@1=1) |
| Q24 | reponse | rang 7 (H@1=0) | rang 9 (H@1=0) | rang 6 (H@1=0) |
| Q25 | reponse | >10 (H@1=0) | >10 (H@1=0) | >10 (H@1=0) |
| Q26 | reponse | >10 (H@1=0) | >10 (H@1=0) | rang 10 (H@1=0) |
| Q27 | refus | N/A (sans réponse) | N/A (sans réponse) | N/A (sans réponse) |
| Q28 | reponse | rang 1 (H@1=1) | rang 1 (H@1=1) | rang 1 (H@1=1) |
| Q29 | reponse | rang 1 (H@1=1) | rang 1 (H@1=1) | rang 1 (H@1=1) |
| Q30 | refus | N/A (sans réponse) | N/A (sans réponse) | N/A (sans réponse) |

### Sémantique

| Question | Attendu | 120/20 | 240/40 | 500/75 |
|---|---|---|---|---|
| Q9 | reponse | rang 1 (H@1=1) | rang 1 (H@1=1) | rang 1 (H@1=1) |
| Q10 | reponse | rang 2 (H@1=0) | rang 2 (H@1=0) | rang 2 (H@1=0) |
| Q11 | reponse | rang 1 (H@1=1) | rang 1 (H@1=1) | rang 5 (H@1=0) |
| Q12 | reponse | rang 1 (H@1=1) | rang 1 (H@1=1) | rang 1 (H@1=1) |
| Q13 | reponse | rang 2 (H@1=0) | rang 4 (H@1=0) | >10 (H@1=0) |
| Q14 | reponse | >10 (H@1=0) | >10 (H@1=0) | >10 (H@1=0) |
| Q15 | refus | N/A (sans réponse) | N/A (sans réponse) | N/A (sans réponse) |
| Q16 | refus | N/A (sans réponse) | N/A (sans réponse) | N/A (sans réponse) |
| Q17 | reponse | >10 (H@1=0) | >10 (H@1=0) | >10 (H@1=0) |
| Q18 | reponse | >10 (H@1=0) | >10 (H@1=0) | >10 (H@1=0) |
| Q19 | reponse | rang 4 (H@1=0) | rang 3 (H@1=0) | rang 5 (H@1=0) |
| Q20 | reponse | >10 (H@1=0) | >10 (H@1=0) | >10 (H@1=0) |
| Q21 | reponse | >10 (H@1=0) | >10 (H@1=0) | >10 (H@1=0) |
| Q22 | reponse | >10 (H@1=0) | >10 (H@1=0) | >10 (H@1=0) |
| Q23 | reponse | >10 (H@1=0) | >10 (H@1=0) | >10 (H@1=0) |
| Q24 | reponse | >10 (H@1=0) | >10 (H@1=0) | rang 7 (H@1=0) |
| Q25 | reponse | >10 (H@1=0) | >10 (H@1=0) | >10 (H@1=0) |
| Q26 | reponse | >10 (H@1=0) | >10 (H@1=0) | >10 (H@1=0) |
| Q27 | refus | N/A (sans réponse) | N/A (sans réponse) | N/A (sans réponse) |
| Q28 | reponse | rang 1 (H@1=1) | rang 1 (H@1=1) | rang 1 (H@1=1) |
| Q29 | reponse | rang 1 (H@1=1) | rang 1 (H@1=1) | rang 1 (H@1=1) |
| Q30 | refus | N/A (sans réponse) | N/A (sans réponse) | N/A (sans réponse) |

### Hybride

| Question | Attendu | 120/20 | 240/40 | 500/75 |
|---|---|---|---|---|
| Q9 | reponse | rang 1 (H@1=1) | rang 1 (H@1=1) | rang 1 (H@1=1) |
| Q10 | reponse | rang 2 (H@1=0) | rang 1 (H@1=1) | rang 1 (H@1=1) |
| Q11 | reponse | rang 1 (H@1=1) | rang 1 (H@1=1) | rang 1 (H@1=1) |
| Q12 | reponse | rang 1 (H@1=1) | rang 1 (H@1=1) | rang 1 (H@1=1) |
| Q13 | reponse | rang 1 (H@1=1) | rang 2 (H@1=0) | rang 4 (H@1=0) |
| Q14 | reponse | rang 3 (H@1=0) | rang 2 (H@1=0) | rang 2 (H@1=0) |
| Q15 | refus | N/A (sans réponse) | N/A (sans réponse) | N/A (sans réponse) |
| Q16 | refus | N/A (sans réponse) | N/A (sans réponse) | N/A (sans réponse) |
| Q17 | reponse | >10 (H@1=0) | >10 (H@1=0) | rang 9 (H@1=0) |
| Q18 | reponse | rang 9 (H@1=0) | rang 4 (H@1=0) | rang 9 (H@1=0) |
| Q19 | reponse | rang 3 (H@1=0) | rang 3 (H@1=0) | rang 3 (H@1=0) |
| Q20 | reponse | >10 (H@1=0) | >10 (H@1=0) | >10 (H@1=0) |
| Q21 | reponse | >10 (H@1=0) | >10 (H@1=0) | >10 (H@1=0) |
| Q22 | reponse | rang 8 (H@1=0) | >10 (H@1=0) | rang 9 (H@1=0) |
| Q23 | reponse | rang 6 (H@1=0) | rang 2 (H@1=0) | rang 3 (H@1=0) |
| Q24 | reponse | rang 5 (H@1=0) | rang 3 (H@1=0) | rang 2 (H@1=0) |
| Q25 | reponse | >10 (H@1=0) | >10 (H@1=0) | >10 (H@1=0) |
| Q26 | reponse | >10 (H@1=0) | >10 (H@1=0) | >10 (H@1=0) |
| Q27 | refus | N/A (sans réponse) | N/A (sans réponse) | N/A (sans réponse) |
| Q28 | reponse | rang 1 (H@1=1) | rang 1 (H@1=1) | rang 1 (H@1=1) |
| Q29 | reponse | rang 1 (H@1=1) | rang 1 (H@1=1) | rang 1 (H@1=1) |
| Q30 | refus | N/A (sans réponse) | N/A (sans réponse) | N/A (sans réponse) |

## Paramètres et limites

- Normalisation N activée avant l'expansion bilingue.
- Expansion EN activée avec expansion_anglaise() depuis traduction_fr_en.py.
- La question originale est conservée et les termes anglais sont ajoutés.
- Les trois moteurs reçoivent la requête .
- Le moteur hybride utilise Reciprocal Rank Fusion (RRF).
- Chaque passage retrouvé est conservé individuellement dans les fichiers CSV.
- La colonne question_recherchee permet de vérifier la requête réellement envoyée.
- La colonne termes_anglais_ajoutes permet de contrôler les termes issus du lexique.
- Les rangs affichés sont limités au Top 10.
- `>10` signifie que le passage de référence n'a pas été retrouvé dans les dix premiers résultats.
- Les questions attendues en refus ne contribuent pas aux dénominateurs Hit@1/Hit@3.
- Les résultats ne sont valides que si les bases vectorielles correspondent aux fichiers chunks de leurs découpages respectifs.
