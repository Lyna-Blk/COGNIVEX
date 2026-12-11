# Rapport d'audit et de chiffres unifiés (Personne 5 — Semaine 5)

Ce document réconcilie les chiffres officiels issus des **fichiers finaux du dépôt**, complète le détail question par question de l'expérience **500/75** (`docs/evaluation/semaine2/hit_at_3_exp3.csv`), corrige l'écart signalé dans le `README.md` et explique les différences entre les rapports du projet.

---

## 1. Chiffres officiels vérifiés sur les fichiers finaux

### 1.1 Corpus, découpages et vecteurs

Vérification directe sur `data/processed/chunks_exp*.jsonl` (via `rag_config.charger_chunks()`) et `data/processed/embeddings/embeddings_exp*.npy` :

| Expérience | Taille / chevauchement | Chunks (`jsonl`) | Embeddings (`.npy`) | Longueur moyenne (mots) | Min–max (mots) | DCI couvertes | Fichiers sources |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | `120 / 20` | **5 286** | (5 286, 384) | 98,3 | 2–120 | 40 | 153 |
| 2 | `240 / 40` | **3 159** | (3 159, 384) | 158,3 | 2–240 | 40 | 153 |
| 3 | `500 / 75` | **2 171** | (2 171, 384) | 214,5 | 2–500 | 40 | 153 |

> **Explication des écarts historiques :**
> - `README.md` affichait encore des totaux d'une exécution antérieure (`5 615`, `3 333`, `2 282`, 152 fichiers) avant la mise à jour de `chunks_exp*.jsonl` (commit `884824f`) ; il a été corrigé.
> - `docs/evaluation/semaine2/comparaison_tailles_chunks.md` et `.csv` ont été alignés sur `5 286`, `3 159`, `2 171` chunks, `40` DCI et `153` fichiers (seules quelques moyennes/min de mots de l'ancienne passe à `106,3 / 302,1` y subsistent hors `158,3` en exp. 2 du CSV).
> - Les fichiers finaux actuels mesurés directement font foi : **5 286 / 3 159 / 2 171** (`98,3 / 158,3 / 214,5` mots en moyenne après nettoyage `rag_config.charger_chunks()`).

---

### 1.2 Graphe de connaissances MIPH et couche interactions

Vérification directe sur `data/knowledge_graph/knowledge_graph.graphml`, `data/knowledge_graph/relations_graph.csv`, `docs/evaluation/semaine 4/interactions_tous.csv` et `src/graph_reasoning.py` :

| Composant | Fichier source final | Chiffres exacts |
|---|---|---|
| Nœuds du graphe MIPH | `data/knowledge_graph/knowledge_graph.graphml` | **759 nœuds** (`676` Produit, `40` DCI, `40` CodeATC, `3` ClasseTherapeutique) |
| Arêtes du graphe MIPH | `knowledge_graph.graphml` & `relations_graph.csv` | **3 258 arêtes** (`676` `aPourDCI`, `40` `aPourATC`, `40` `appartientAClasse`, `2 502` `memeDCIMemeDosage`) |
| Extraction d'interactions | `docs/evaluation/semaine 4/interactions_tous.csv` | **782 lignes** (`91` fichiers, `39` DCI ; `714` avec `interactant` non vide, `68` vides ; `709` avec `verifie_litteral = oui`, `73` à `non`) |
| Graphe en mode `audit_candidates` | `MoteurGraphe(mode="audit_candidates")` | **709 arêtes candidates** actives, `73` lignes écartées |
| Graphe en mode `confirmed_only` (R8) | `MoteurGraphe(mode="confirmed_only")` | **0 arête confirmée**, `782` lignes écartées (toutes au statut `a_reviser` tant que la revue humaine des lots 1 et 2 n'y est pas reportée en `valide`) |
| Tests multi-étapes | `docs/evaluation/semaine 4/graph_chains_report.md` | **9/9 PASS** |

> **Explication de l'écart avec les chiffres de référence de l'enseignant (757 nœuds, 4 210 relations) :**
> 1. **Nœuds (759 vs 757) :** le graphe construit à partir de `Liste 40 medicaments final.xlsx` crée un nœud `Produit` par ligne de présentation (`676`), un nœud `DCI` par substance (`40`), un nœud `CodeATC` (`40`) et `3` classes thérapeutiques (`676 + 40 + 40 + 3 = 759`). L'écart de 2 nœuds provient d'une version antérieure ou d'un dédoublonnage différent du fichier Excel (2 présentations ou 2 codes/classes regroupés).
> 2. **Relations (3 258 vs 4 210) :** `src/build_kg.py` stocke `memeDCIMemeDosage` **une seule fois par paire symétrique** (`2 502` arêtes non orientées sur la base « même DCI + même dosage »). Une modélisation orientée dans les deux sens (A→B et B→A) ou une équivalence élargie à « même DCI quel que soit le dosage » génère davantage d'arêtes (~4 210). Aucun fichier final du dépôt ne contient 757 nœuds / 4 210 arêtes : les fichiers finaux (`knowledge_graph.graphml` et `relations_graph.csv`) concordent exactement à **759 nœuds et 3 258 arêtes**.

---

## 2. Hit@3 question par question — Expérience 3 (`500/75`)

### 2.1 Détail par question (`hit_at_3_exp3.csv` vs `hit3_par_passage/500_75/`)

Sur les **30 questions** (`Q1`–`Q30`), **6 questions** sont attendues en refus (`Q7`, `Q8`, `Q15`, `Q16`, `Q27`, `Q30` → `N/A`) et **24 questions** attendent une réponse avec passage de référence (`Q1`–`Q6`, `Q9`–`Q14`, `Q17`–`Q26`, `Q28`–`Q29`).

| Question | Attendu | `hit_at_3_exp3.csv` (BM25 / Sém. / Hybride) | Rang `evalue_hit3.py` (BM25 / Sém. / Hybride) | Hit@3 `evalue_hit3.py` (BM25 / Sém. / Hybride) |
|---|---|---|---|---|
| Q1 | réponse | True / False / True | 1 / 1 / 1 | True / True / True |
| Q2 | réponse | True / True / True | 1 / 1 / 1 | True / True / True |
| Q3 | réponse | True / False / True | 7 / 1 / 2 | False / True / True |
| Q4 | réponse | True / True / True | 1 / 1 / 1 | True / True / True |
| Q5 | réponse | True / False / True | 2 / — / 1 | True / False / True |
| Q6 | réponse | False / False / False | — / 8 / 7 | False / False / False |
| Q7 | refus | N/A | N/A | N/A |
| Q8 | refus | N/A | N/A | N/A |
| Q9 | réponse | True / True / True | 1 / 1 / 1 | True / True / True |
| Q10 | réponse | True / True / True | 7 / 2 / 1 | False / True / True |
| Q11 | réponse | True / False / False | 1 / 5 / 1 | True / False / True |
| Q12 | réponse | True / True / True | 2 / 1 / 1 | True / True / True |
| Q13 | réponse | True / True / True | 1 / — / 4 | True / False / False |
| Q14 | réponse | True / True / True | 1 / — / 2 | True / False / True |
| Q15 | refus | N/A | N/A | N/A |
| Q16 | refus | N/A | N/A | N/A |
| Q17 | réponse | True / False / False | 3 / — / 9 | True / False / False |
| Q18 | réponse | False / False / False | 3 / — / 9 | True / False / False |
| Q19 | réponse | True / False / True | 2 / 5 / 3 | True / False / True |
| Q20 | réponse | False / False / False | — / — / — | False / False / False |
| Q21 | réponse | False / False / False | — / — / — | False / False / False |
| Q22 | réponse | False / False / False | 4 / — / 9 | False / False / False |
| Q23 | réponse | True / False / True | 1 / — / 3 | True / False / True |
| Q24 | réponse | False / False / False | 6 / 7 / 2 | False / False / True |
| Q25 | réponse | False / False / False | — / — / — | False / False / False |
| Q26 | réponse | False / False / False | 10 / — / — | False / False / False |
| Q27 | refus | N/A | N/A | N/A |
| Q28 | réponse | True / False / True | 1 / 1 / 1 | True / True / True |
| Q29 | réponse | True / False / True | 1 / 1 / 1 | True / True / True |
| Q30 | refus | N/A | N/A | N/A |

### 2.2 Récapitulatif comparé des totaux Hit@3 (120/20, 240/40, 500/75)

| Source / Périmètre | Découpage | BM25 Hit@3 | Sémantique Hit@3 | Hybride Hit@3 |
|---|---|---:|---:|---:|
| `compare_search.py` (`hit_at_3_exp1.csv`, 24 rép.) | 120/20 | 12/24 | 9/24 | 12/24 |
| `compare_search.py` (`hit_at_3_exp2.csv`, 24 rép.) | 240/40 | 16/24 | 8/24 | 16/24 |
| `compare_search.py` (`hit_at_3_exp3.csv`, 24 rép.) | **500/75** | **16/24** | **7/24** | **14/24** |
| `evalue_hit3.py` (`hit_par_question.md`, 24 rép.) | 120/20 | 13/24 | 12/24 | 13/24 |
| `evalue_hit3.py` (`hit_par_question.md`, 24 rép.) | 240/40 | 14/24 | 12/24 | 14/24 |
| `evalue_hit3.py` (`hit_par_question.md`, 24 rép.) | **500/75** | **15/24** | **9/24** | **15/24** |
| `evalue_hit3.py` (sous-ensemble Q1–Q16, 12 rép.) | 120/20 | 9/12 | **10/12** | 10/12 |
| `evalue_hit3.py` (sous-ensemble Q1–Q16, 12 rép.) | 240/40 | 9/12 | 9/12 | 9/12 |
| `evalue_hit3.py` (sous-ensemble Q1–Q16, 12 rép.) | **500/75** | 9/12 | **7/12** | 10/12 |

### 2.3 Pourquoi ces écarts existent (explication technique)

1. **Correction de l'affirmation du `README.md` (`10/12` vs `7/12`) :**
   Le `README.md` écrivait *« L'écart entre les découpages est faible (une question sur 12 au plus...) »*. C'est faux pour la recherche sémantique : entre `120/20` (`10/12`) et `500/75` (`7/12`), l'écart est de **3 questions sur 12** (et sur 24 questions Q1–Q30 dans `hit_par_question.md`, il passe de `12/24` à `9/24`, soit toujours **3 questions**). Ce texte a été corrigé dans `README.md`.
2. **Pourquoi `hit_at_3_exp*.csv` (`compare_search.py`) diffère de `hit_par_question.md` (`evalue_hit3.py`) :**
   - `compare_search.py` appelle `construire_requetes` : pour la recherche **sémantique**, il remplace la question française par `traduire_en(question_etendue)` (qui peut perdre des noms de marques ou DCI français comme *COZZAR*, *ACNESTOP*, *amoxicilline* sans clé Groq), et pour **BM25** il répète les termes anglais non dédoublonnés sur `K_SEARCH = 3`.
   - `evalue_hit3.py` garde au contraire la **question française étendue + termes anglais dédoublonnés** pour les trois méthodes (exploitant le caractère multilingue de `intfloat/multilingual-e5-small`) et évalue `TOP_K = 10` avant de calculer `Hit@3` (`rang ≤ 3`).

---

## 3. Déclaration des outils d'IA (conformité)

- **LLM utilisé dans le code :** API **Groq** avec le modèle `openai/gpt-oss-120b` (dans `src/pipeline_securite_llm.py`, `src/interface_web.py`, `src/eval_llm_securite.py`, `src/test_llm_sans_RAG.py`, `src/traduction_fr_en.py`).
- **Embeddings locaux :** `intfloat/multilingual-e5-small` (`sentence-transformers` + `ChromaDB`).
- **OCR local :** `PyMuPDF` + `RapidOCR` (`onnxruntime`).
