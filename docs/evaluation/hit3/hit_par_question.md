# Hit@k par question et par découpage

Le nombre est le rang du premier passage de référence dans le Top 10 (« — » = non retrouvé ; « N/A » = question attendue en refus). Hit@3 = rang ≤ 3 ; Hit@5 = rang ≤ 5.

## Découpage 120/20

| Question | BM25 | Sémantique | Hybride |
|---|---:|---:|---:|
| Q17 | — | — | — |
| Q18 | 3 | — | 9 |
| Q19 | 4 | 4 | 3 |
| Q20 | — | — | — |
| Q21 | — | — | — |
| Q22 | 4 | — | 8 |
| Q23 | 2 | — | 6 |
| Q24 | 8 | — | 4 |
| Q25 | — | — | — |
| Q26 | — | — | — |
| Q27 | N/A | N/A | N/A |
| Q28 | 1 | 1 | 1 |
| Q29 | 1 | 1 | 1 |
| Q30 | N/A | N/A | N/A |

## Découpage 240/40

| Question | BM25 | Sémantique | Hybride |
|---|---:|---:|---:|
| Q17 | — | — | — |
| Q18 | 3 | — | 4 |
| Q19 | 2 | 3 | 3 |
| Q20 | — | — | — |
| Q21 | — | — | — |
| Q22 | 4 | — | — |
| Q23 | 1 | — | 2 |
| Q24 | 9 | — | 3 |
| Q25 | — | — | — |
| Q26 | — | — | — |
| Q27 | N/A | N/A | N/A |
| Q28 | 1 | 1 | 1 |
| Q29 | 1 | 1 | 1 |
| Q30 | N/A | N/A | N/A |

## Découpage 500/75

| Question | BM25 | Sémantique | Hybride |
|---|---:|---:|---:|
| Q17 | 3 | — | 9 |
| Q18 | 2 | — | 9 |
| Q19 | 2 | 5 | 3 |
| Q20 | — | — | — |
| Q21 | — | — | — |
| Q22 | 4 | — | 9 |
| Q23 | 1 | — | 4 |
| Q24 | 6 | 7 | 2 |
| Q25 | — | — | — |
| Q26 | 10 | — | — |
| Q27 | N/A | N/A | N/A |
| Q28 | 1 | 1 | 1 |
| Q29 | 1 | 1 | 1 |
| Q30 | N/A | N/A | N/A |

## Totaux sur les questions avec réponse

| Découpage | Méthode | Hit@1 | Hit@3 | Hit@5 | Hit@10 |
|---|---|---:|---:|---:|---:|
| 120/20 | BM25 | 2/12 | 4/12 | 6/12 | 7/12 |
| 120/20 | Sémantique | 2/12 | 2/12 | 3/12 | 3/12 |
| 120/20 | Hybride | 2/12 | 3/12 | 4/12 | 7/12 |
| 240/40 | BM25 | 3/12 | 5/12 | 6/12 | 7/12 |
| 240/40 | Sémantique | 2/12 | 3/12 | 3/12 | 3/12 |
| 240/40 | Hybride | 2/12 | 5/12 | 6/12 | 6/12 |
| 500/75 | BM25 | 3/12 | 6/12 | 7/12 | 9/12 |
| 500/75 | Sémantique | 2/12 | 2/12 | 3/12 | 4/12 |
| 500/75 | Hybride | 2/12 | 4/12 | 5/12 | 8/12 |

## Questions retrouvées seulement au rang 4 ou 5

Ces cas sont perdus par un Top 3 et retrouvés par un Top 5.

- Q19 : 120/20, BM25, rang 4
- Q22 : 120/20, BM25, rang 4
- Q24 : 120/20, Hybride, rang 4
- Q19 : 120/20, Sémantique, rang 4
- Q22 : 240/40, BM25, rang 4
- Q18 : 240/40, Hybride, rang 4
- Q22 : 500/75, BM25, rang 4
- Q23 : 500/75, Hybride, rang 4
- Q19 : 500/75, Sémantique, rang 5
