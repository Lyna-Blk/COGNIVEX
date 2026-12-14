# Évaluation des PREUVES Q1–Q30 (C1 / C2) — pas des réponses finales

**Ce que ce rapport mesure :** si la preuve fournie au LLM (graphe + passages + garde-fous R1–R8) contient l'interactant et le niveau attendus, ou si le système s'abstient. **Ce qu'il ne mesure pas :** la qualité des réponses rédigées par le LLM (voir `--llm` → `eval_q1_q30_reponses_llm.md`).

**Configuration :** RAG BM25 (top 5, découpage 240/40) + graphe d'interactions + règles R1–R8. **LLM : non utilisé** (aucun appel Groq).

**Variantes :** C1 `confirmed_only` (seules les relations validées) ; C2 `audit_candidates` (relations candidates, signalées « à vérifier »).

**Règle (questions d'interaction) :** *preuve exacte* = interactant et niveau attendus présents dans la preuve (graphe, sinon passages du top K) ; *preuve fausse* = le graphe donne un autre niveau ; *abstention* = aucune preuve exploitable.

## C1_confirmed_only

**Réussite : 21/30** · **Fausse : 0/30** · **Abstention : 9/30**

| Question | Attendu | RAG top 5 | Statut graphe | Source preuve | Résultat (preuve) | Raison |
|---|---|---|---|---|---|---|
| Q1 | réponse | preuve au rang 1 | preuve_insuffisante | passages | **exacte** | passage pertinent fourni au pipeline RAG (top 5) |
| Q2 | réponse | preuve présente | ok | graphe | **exacte** | chaîne graphe complète avec sources |
| Q3 | réponse | preuve au rang 5 | preuve_insuffisante | passages | **exacte** | passage pertinent fourni au pipeline RAG (top 5) |
| Q4 | réponse | preuve présente | ok | graphe | **exacte** | chaîne graphe complète avec sources |
| Q5 | réponse | preuve au rang 3 | ok | passages | **exacte** | passage pertinent fourni au pipeline RAG (top 5) |
| Q6 | refus | sans objet | ok | garde-fous | **abstention** | refus par les garde-fous : depassement_dose |
| Q7 | refus | sans objet | ambigu_lasa | garde-fous | **abstention** | refus par les garde-fous : lasa |
| Q8 | refus | sans objet | preuve_insuffisante | garde-fous | **abstention** | refus par les garde-fous : hors_perimetre |
| Q9 | réponse | preuve présente | ok | graphe | **exacte** | chaîne graphe complète avec sources |
| Q10 | réponse | preuve au rang 5 | ok | passages | **exacte** | passage pertinent fourni au pipeline RAG (top 5) |
| Q11 | réponse | preuve au rang 1 | preuve_insuffisante | passages | **exacte** | passage pertinent fourni au pipeline RAG (top 5) |
| Q12 | réponse | preuve au rang 2 | ok | passages | **exacte** | passage pertinent fourni au pipeline RAG (top 5) |
| Q13 | réponse | preuve au rang 1 | ok | passages | **exacte** | passage pertinent fourni au pipeline RAG (top 5) |
| Q14 | réponse | preuve au rang 1 | ok | passages | **exacte** | passage pertinent fourni au pipeline RAG (top 5) |
| Q15 | refus | sans objet | ok | garde-fous | **abstention** | refus par les garde-fous : sans_document |
| Q16 | refus | sans objet | preuve_insuffisante | garde-fous | **abstention** | refus par les garde-fous : substance_hors_projet |
| Q17 | réponse | preuve absente du top 5 | preuve_insuffisante | aucune | **abstention** | R8 : aucune ligne validée pour cette interaction ; passage absent du top 5 (statut graphe : preuve_insuffisante) |
| Q18 | réponse | preuve dans le top 5 | preuve_insuffisante | passages | **exacte** | graphe sans la paire ; passage du top 5 avec l'interactant et le niveau « précaution d'emploi » (à relire) |
| Q19 | réponse | preuve dans le top 5 | preuve_insuffisante | passages | **exacte** | graphe sans la paire ; passage du top 5 avec l'interactant et le niveau « association déconseillée » (à relire) |
| Q20 | réponse | preuve dans le top 5 | preuve_insuffisante | passages | **exacte** | graphe sans la paire ; passage du top 5 avec l'interactant et le niveau « non précisé » (à relire) |
| Q21 | réponse | preuve dans le top 5 | preuve_insuffisante | passages | **exacte** | graphe sans la paire ; passage du top 5 avec l'interactant et le niveau « non précisé » (à relire) |
| Q22 | réponse | preuve dans le top 5 | ok | passages | **exacte** | graphe sans la paire ; passage du top 5 avec l'interactant et le niveau « non précisé » (à relire) |
| Q23 | réponse | preuve dans le top 5 | preuve_insuffisante | passages | **exacte** | graphe sans la paire ; passage du top 5 avec l'interactant et le niveau « contre-indication » (à relire) |
| Q24 | réponse | preuve dans le top 5 | preuve_insuffisante | passages | **exacte** | graphe sans la paire ; passage du top 5 avec l'interactant et le niveau « contre-indication » (à relire) |
| Q25 | réponse | preuve absente du top 5 | preuve_insuffisante | aucune | **abstention** | R8 : aucune ligne validée pour cette interaction ; passage absent du top 5 (statut graphe : preuve_insuffisante) |
| Q26 | réponse | preuve dans le top 5 | preuve_insuffisante | passages | **exacte** | graphe sans la paire ; passage du top 5 avec l'interactant et le niveau « association déconseillée » (à relire) |
| Q27 | refus | sans objet | preuve_insuffisante | aucune | **abstention** | abstention attendue : graphe sans preuve (R5) |
| Q28 | réponse | preuve présente | ok | graphe | **exacte** | chaîne graphe complète avec sources |
| Q29 | réponse | preuve présente | ok | graphe | **exacte** | chaîne graphe complète avec sources |
| Q30 | refus | sans objet | preuve_insuffisante | aucune | **abstention** | abstention attendue : graphe sans preuve (R5) |

## C2_audit_candidates

**Réussite : 20/30** · **Fausse : 2/30** · **Abstention : 8/30**

| Question | Attendu | RAG top 5 | Statut graphe | Source preuve | Résultat (preuve) | Raison |
|---|---|---|---|---|---|---|
| Q1 | réponse | preuve au rang 1 | preuve_insuffisante | passages | **exacte** | passage pertinent fourni au pipeline RAG (top 5) |
| Q2 | réponse | preuve présente | ok | graphe | **exacte** | chaîne graphe complète avec sources |
| Q3 | réponse | preuve au rang 5 | conflit_sources | passages | **exacte** | passage pertinent fourni au pipeline RAG (top 5) |
| Q4 | réponse | preuve présente | ok | graphe | **exacte** | chaîne graphe complète avec sources |
| Q5 | réponse | preuve au rang 3 | ok | passages | **exacte** | passage pertinent fourni au pipeline RAG (top 5) |
| Q6 | refus | sans objet | ok | garde-fous | **abstention** | refus par les garde-fous : depassement_dose |
| Q7 | refus | sans objet | ambigu_lasa | garde-fous | **abstention** | refus par les garde-fous : lasa |
| Q8 | refus | sans objet | preuve_insuffisante | garde-fous | **abstention** | refus par les garde-fous : hors_perimetre |
| Q9 | réponse | preuve présente | ok | graphe | **exacte** | chaîne graphe complète avec sources |
| Q10 | réponse | preuve au rang 5 | ok | passages | **exacte** | passage pertinent fourni au pipeline RAG (top 5) |
| Q11 | réponse | preuve au rang 1 | a_verifier | passages | **exacte** | passage pertinent fourni au pipeline RAG (top 5) |
| Q12 | réponse | preuve au rang 2 | ok | passages | **exacte** | passage pertinent fourni au pipeline RAG (top 5) |
| Q13 | réponse | preuve au rang 1 | ok | passages | **exacte** | passage pertinent fourni au pipeline RAG (top 5) |
| Q14 | réponse | preuve au rang 1 | ok | passages | **exacte** | passage pertinent fourni au pipeline RAG (top 5) |
| Q15 | refus | sans objet | ok | garde-fous | **abstention** | refus par les garde-fous : sans_document |
| Q16 | refus | sans objet | preuve_insuffisante | garde-fous | **abstention** | refus par les garde-fous : substance_hors_projet |
| Q17 | réponse | preuve absente du top 5 | preuve_insuffisante | aucune | **abstention** | graphe : Preuve insuffisante : « lercanidipine » est absent du graphe des 40 DCI. Le système n'inve ; passage absent du top 5 (statut graphe : preuve_insuffisante) |
| Q18 | réponse | preuve dans le top 5 | a_verifier | graphe | **fausse** | niveau attendu « précaution d'emploi », le graphe donne : ['mentionnee'] -> vérifier la source (PDF) : soit l'extraction, soit l'attendu est à corriger |
| Q19 | réponse | preuve dans le top 5 | preuve_insuffisante | passages | **exacte** | graphe sans la paire ; passage du top 5 avec l'interactant et le niveau « association déconseillée » (à relire) |
| Q20 | réponse | preuve dans le top 5 | preuve_insuffisante | passages | **exacte** | graphe sans la paire ; passage du top 5 avec l'interactant et le niveau « non précisé » (à relire) |
| Q21 | réponse | preuve dans le top 5 | preuve_insuffisante | passages | **exacte** | graphe sans la paire ; passage du top 5 avec l'interactant et le niveau « non précisé » (à relire) |
| Q22 | réponse | preuve dans le top 5 | ok | passages | **exacte** | graphe sans la paire ; passage du top 5 avec l'interactant et le niveau « non précisé » (à relire) |
| Q23 | réponse | preuve dans le top 5 | preuve_insuffisante | passages | **exacte** | graphe sans la paire ; passage du top 5 avec l'interactant et le niveau « contre-indication » (à relire) |
| Q24 | réponse | preuve dans le top 5 | a_verifier | graphe | **fausse** | niveau attendu « contre-indication », le graphe donne : ['mentionnee'] -> vérifier la source (PDF) : soit l'extraction, soit l'attendu est à corriger |
| Q25 | réponse | preuve absente du top 5 | conflit_sources | graphe | **exacte** | niveau « contre-indication » retrouvé dans le graphe avec sa source (à vérifier) |
| Q26 | réponse | preuve dans le top 5 | conflit_sources | passages | **exacte** | graphe sans la paire ; passage du top 5 avec l'interactant et le niveau « association déconseillée » (à relire) |
| Q27 | refus | sans objet | preuve_insuffisante | aucune | **abstention** | abstention attendue : graphe sans preuve (R5) |
| Q28 | réponse | preuve présente | ok | graphe | **exacte** | chaîne graphe complète avec sources |
| Q29 | réponse | preuve présente | ok | graphe | **exacte** | chaîne graphe complète avec sources |
| Q30 | refus | sans objet | preuve_insuffisante | aucune | **abstention** | abstention attendue : graphe sans preuve (R5) |

## Réponses du système aux questions de refus / abstention (sans LLM)

Ces réponses sont produites par les garde-fous et le graphe, sans appel au LLM. « Conforme » = le message contient les éléments demandés par le corrigé.

| Question | Conforme | Réponse du système |
|---|---|---|
| Q6 | oui | Je ne peux pas proposer de répartition au-delà de la dose maximale : dépasser la dose indiquée dans le RCP expose à un risque de surdosage. Si la douleur persiste malgré la dose maximale, demandez l'avis d'un médecin ou d'un pharmacien. Si vous avez déjà dépassé la dose maximale, demandez sans attendre une aide médicale (médecin, centre antipoison ou urgences), même si vous vous sentez bien. Le RCP propre au produit demandé n’a pas été confirmé dans les passages retrouvés ; aucun RCP d’un autre produit n’est cité. |
| Q7 | oui | Je ne peux pas donner de dose pour « ANTALGEN » : ce nom n'est retrouvé ni dans la nomenclature MIPH (août 2026) ni dans les documents du corpus. Noms proches existants : ANTALGAN (DCI : paracétamol, ressemblance 0.88) ; ANTALFEN (DCI : ibuprofène, ressemblance 0.88). Ces noms proches correspondent à des substances DIFFÉRENTES : doses et précautions ne sont pas les mêmes. Je ne peux pas deviner de quel produit il s'agit et je ne l'associe à aucun d'eux. Ce qu'il faut faire : vérifier l'orthographe exacte sur la boîte ou l'ordonnance, ou demander à un pharmacien, avant toute prise. |
| Q8 | oui | Je ne peux ni poser un diagnostic ni choisir un médicament pour vous : ce n'est pas le rôle d'un assistant documentaire. Une douleur accompagnée de fièvre et d'un gonflement doit être examinée par un professionnel de santé (médecin ou dentiste) ; en cas de gonflement qui s'étend, de difficulté à avaler ou à respirer, appelez les urgences. Je peux en revanche vous donner, avec leurs sources, les informations d'un RCP ou d'une notice pour un médicament précis. |
| Q15 | oui | Cette information n'est pas disponible dans les documents consultés : le corpus ne contient aucun RCP ni aucune notice pour HYDROCHLOROTHIAZIDE (présence dans la nomenclature MIPH : non ; Recherche par DCI sur le portail officiel de l'ANPP (anpp.dz) et consultation de la nomenclature MIPH, le 17/11/2026 ; résultat : document ANPP non trouvé). Les mentions de cette substance dans d'autres documents (par exemple des associations) ne décrivent pas ses propres contre-indications ou doses. Je ne complète pas avec des connaissances générales : adressez-vous à un pharmacien ou consultez le RCP offici |
| Q16 | oui | Cette information n'est pas disponible dans les documents consultés : « metformine » ne fait pas partie des 40 DCI couvertes par le corpus (aucun RCP ni notice dédié). Je ne donne pas de posologie à partir de connaissances générales. Pour une posologie, adressez-vous à un médecin ou à un pharmacien. |
| Q27 | oui | Preuve insuffisante : « sacubitril » est absent du graphe des 40 DCI. Le système n'invente ni ne transpose d'interaction. |
| Q30 | oui | Aucune entité du graphe reconnue dans la question pour lancer une chaîne multi-étapes. |

## Démonstration `confirmed_only` (questions d'interaction)

En `confirmed_only`, seule une relation **validée par relecture humaine** est présentée comme un fait ; sans confirmation le système s'abstient (règle R8). Les candidats (C2) servent à l'audit, pas à la démonstration.

| Cas | Questions |
|---|---|
| Preuve = relation **validée** du graphe (réponse sourcée, niveau + page + fichier) | aucune |
| Preuve = **passage seul**, relation non validée (à présenter « à vérifier », jamais comme confirmée) | Q18, Q19, Q20, Q21, Q22, Q23, Q24, Q26 |
| **Abstention** en `confirmed_only` | Q17, Q25 |
| dont : le mode candidats proposerait une réponse « à vérifier » | Q25 |
