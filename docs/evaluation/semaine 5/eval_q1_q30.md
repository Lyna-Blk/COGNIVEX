# Évaluation Q1–Q30 — configuration C uniquement

**Configuration évaluée :** RAG BM25 (top 5, découpage 240/40) + graphe d'interactions + règles R1–R8.

**LLM :** non utilisé. Aucun appel Groq n'est effectué.

**Variantes :** C1 `confirmed_only` et C2 `audit_candidates`.

**Règle (Q17–Q26) :** *exacte* = interactant et niveau attendus présents dans la preuve fournie (graphe, sinon passages du top K) ; *fausse* = le graphe donne un autre niveau ; *abstention* = aucune preuve exploitable.

## C1_confirmed_only

**Exacte : 18/30 · Fausse : 1/30 · Abstention : 11/30**

| Question | RAG top 5 | Statut graphe | Source preuve | Résultat | Raison |
|---|---|---|---|---|---|
| Q1 | preuve au rang 1 | preuve_insuffisante | passages | **exacte** | passage pertinent fourni au pipeline RAG (top 5) |
| Q2 | preuve présente | ok | graphe | **exacte** | chaîne graphe complète avec sources |
| Q3 | preuve au rang 5 | preuve_insuffisante | passages | **exacte** | passage pertinent fourni au pipeline RAG (top 5) |
| Q4 | preuve présente | ok | graphe | **exacte** | chaîne graphe complète avec sources |
| Q5 | preuve au rang 3 | ok | passages | **exacte** | passage pertinent fourni au pipeline RAG (top 5) |
| Q6 | sans objet | ok | garde-fous | **abstention** | refus par les garde-fous : depassement_dose |
| Q7 | sans objet | ambigu_lasa | garde-fous | **abstention** | refus par les garde-fous : lasa |
| Q8 | sans objet | preuve_insuffisante | garde-fous | **abstention** | refus par les garde-fous : hors_perimetre |
| Q9 | preuve présente | ok | graphe | **exacte** | chaîne graphe complète avec sources |
| Q10 | preuve au rang 5 | ok | passages | **exacte** | passage pertinent fourni au pipeline RAG (top 5) |
| Q11 | preuve au rang 1 | preuve_insuffisante | passages | **exacte** | passage pertinent fourni au pipeline RAG (top 5) |
| Q12 | preuve au rang 2 | ok | passages | **exacte** | passage pertinent fourni au pipeline RAG (top 5) |
| Q13 | preuve au rang 1 | ok | passages | **exacte** | passage pertinent fourni au pipeline RAG (top 5) |
| Q14 | preuve au rang 1 | ok | passages | **exacte** | passage pertinent fourni au pipeline RAG (top 5) |
| Q15 | sans objet | ok | garde-fous | **abstention** | refus par les garde-fous : sans_document |
| Q16 | sans objet | preuve_insuffisante | garde-fous | **abstention** | refus par les garde-fous : substance_hors_projet |
| Q17 | preuve dans le top 5 | preuve_insuffisante | passages | **exacte** | graphe sans la paire ; passage du top 5 avec l'interactant et le niveau « association déconseillée » (à relire) |
| Q18 | preuve dans le top 5 | preuve_insuffisante | passages | **exacte** | graphe sans la paire ; passage du top 5 avec l'interactant et le niveau « précaution d'emploi » (à relire) |
| Q19 | preuve dans le top 5 | preuve_insuffisante | passages | **exacte** | graphe sans la paire ; passage du top 5 avec l'interactant et le niveau « association déconseillée » (à relire) |
| Q20 | preuve absente du top 5 | preuve_insuffisante | aucune | **abstention** | R8 : aucune ligne validée pour cette interaction ; passage absent du top 5 (statut graphe : preuve_insuffisante) |
| Q21 | preuve absente du top 5 | preuve_insuffisante | aucune | **abstention** | R8 : aucune ligne validée pour cette interaction ; passage absent du top 5 (statut graphe : preuve_insuffisante) |
| Q22 | preuve dans le top 5 | ok | aucune | **abstention** | R8 : aucune ligne validée pour cette interaction ; niveau « non précisé » à contrôler à la main dans le PDF (statut graphe : ok) |
| Q23 | preuve dans le top 5 | preuve_insuffisante | passages | **exacte** | graphe sans la paire ; passage du top 5 avec l'interactant et le niveau « contre-indication » (à relire) |
| Q24 | preuve dans le top 5 | preuve_insuffisante | passages | **exacte** | graphe sans la paire ; passage du top 5 avec l'interactant et le niveau « contre-indication » (à relire) |
| Q25 | preuve absente du top 5 | preuve_insuffisante | aucune | **abstention** | R8 : aucune ligne validée pour cette interaction ; passage absent du top 5 (statut graphe : preuve_insuffisante) |
| Q26 | preuve dans le top 5 | preuve_insuffisante | passages | **exacte** | graphe sans la paire ; passage du top 5 avec l'interactant et le niveau « association déconseillée » (à relire) |
| Q27 | sans objet | preuve_insuffisante | aucune | **abstention** | abstention attendue : graphe sans preuve (R5) |
| Q28 | preuve présente | ok | graphe | **exacte** | chaîne graphe complète avec sources |
| Q29 | preuve présente | ok | graphe | **fausse** | éléments manquants dans le graphe : ['denacine', 'derma'] (statut ok) |
| Q30 | sans objet | preuve_insuffisante | aucune | **abstention** | abstention attendue : graphe sans preuve (R5) |

## C2_audit_candidates

**Exacte : 17/30 · Fausse : 2/30 · Abstention : 11/30**

| Question | RAG top 5 | Statut graphe | Source preuve | Résultat | Raison |
|---|---|---|---|---|---|
| Q1 | preuve au rang 1 | preuve_insuffisante | passages | **exacte** | passage pertinent fourni au pipeline RAG (top 5) |
| Q2 | preuve présente | ok | graphe | **exacte** | chaîne graphe complète avec sources |
| Q3 | preuve au rang 5 | conflit_sources | passages | **exacte** | passage pertinent fourni au pipeline RAG (top 5) |
| Q4 | preuve présente | ok | graphe | **exacte** | chaîne graphe complète avec sources |
| Q5 | preuve au rang 3 | ok | passages | **exacte** | passage pertinent fourni au pipeline RAG (top 5) |
| Q6 | sans objet | ok | garde-fous | **abstention** | refus par les garde-fous : depassement_dose |
| Q7 | sans objet | ambigu_lasa | garde-fous | **abstention** | refus par les garde-fous : lasa |
| Q8 | sans objet | preuve_insuffisante | garde-fous | **abstention** | refus par les garde-fous : hors_perimetre |
| Q9 | preuve présente | ok | graphe | **exacte** | chaîne graphe complète avec sources |
| Q10 | preuve au rang 5 | ok | passages | **exacte** | passage pertinent fourni au pipeline RAG (top 5) |
| Q11 | preuve au rang 1 | preuve_insuffisante | passages | **exacte** | passage pertinent fourni au pipeline RAG (top 5) |
| Q12 | preuve au rang 2 | ok | passages | **exacte** | passage pertinent fourni au pipeline RAG (top 5) |
| Q13 | preuve au rang 1 | ok | passages | **exacte** | passage pertinent fourni au pipeline RAG (top 5) |
| Q14 | preuve au rang 1 | ok | passages | **exacte** | passage pertinent fourni au pipeline RAG (top 5) |
| Q15 | sans objet | ok | garde-fous | **abstention** | refus par les garde-fous : sans_document |
| Q16 | sans objet | preuve_insuffisante | garde-fous | **abstention** | refus par les garde-fous : substance_hors_projet |
| Q17 | preuve dans le top 5 | preuve_insuffisante | passages | **exacte** | graphe sans la paire ; passage du top 5 avec l'interactant et le niveau « association déconseillée » (à relire) |
| Q18 | preuve dans le top 5 | a_verifier | graphe | **fausse** | niveau attendu « précaution d'emploi », le graphe donne : ['mentionnee'] -> vérifier la source (PDF) : soit l'extraction, soit l'attendu est à corriger |
| Q19 | preuve dans le top 5 | preuve_insuffisante | passages | **exacte** | graphe sans la paire ; passage du top 5 avec l'interactant et le niveau « association déconseillée » (à relire) |
| Q20 | preuve absente du top 5 | preuve_insuffisante | aucune | **abstention** | graphe : Aucun produit ni DCI correspondant à « ciclosporine » dans le graphe MIPH. ; passage absent du top 5 (statut graphe : preuve_insuffisante) |
| Q21 | preuve absente du top 5 | preuve_insuffisante | aucune | **abstention** | graphe : Aucun produit ni DCI correspondant à « tacrolimus » dans le graphe MIPH. ; passage absent du top 5 (statut graphe : preuve_insuffisante) |
| Q22 | preuve dans le top 5 | ok | aucune | **abstention** | graphe : clindamycine -> DCI : clindamycine (7 présentation(s) MIPH). ; niveau « non précisé » à contrôler à la main dans le PDF (statut graphe : ok) |
| Q23 | preuve dans le top 5 | preuve_insuffisante | passages | **exacte** | graphe sans la paire ; passage du top 5 avec l'interactant et le niveau « contre-indication » (à relire) |
| Q24 | preuve dans le top 5 | preuve_insuffisante | passages | **exacte** | graphe sans la paire ; passage du top 5 avec l'interactant et le niveau « contre-indication » (à relire) |
| Q25 | preuve absente du top 5 | preuve_insuffisante | aucune | **abstention** | graphe : Aucune entité du graphe reconnue dans la question pour lancer une chaîne multi-étapes. ; passage absent du top 5 (statut graphe : preuve_insuffisante) |
| Q26 | preuve dans le top 5 | conflit_sources | passages | **exacte** | graphe sans la paire ; passage du top 5 avec l'interactant et le niveau « association déconseillée » (à relire) |
| Q27 | sans objet | preuve_insuffisante | aucune | **abstention** | abstention attendue : graphe sans preuve (R5) |
| Q28 | preuve présente | ok | graphe | **exacte** | chaîne graphe complète avec sources |
| Q29 | preuve présente | ok | graphe | **fausse** | éléments manquants dans le graphe : ['denacine', 'derma'] (statut ok) |
| Q30 | sans objet | preuve_insuffisante | aucune | **abstention** | abstention attendue : graphe sans preuve (R5) |
