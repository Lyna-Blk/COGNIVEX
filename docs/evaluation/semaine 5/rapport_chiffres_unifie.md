# Rapport d'audit et de chiffres unifiés (Semaine 5)

Ce document réconcilie les chiffres officiels issus des **fichiers finaux du dépôt** (corpus, découpages, vecteurs, graphe de connaissances MIPH, couche interactions) et déclare les outils d'IA utilisés dans le code.  
Les résultats détaillés **Hit@3** sont centralisés séparément dans [`docs/evaluation/hit3/hit_par_question.md`](../hit3/hit_par_question.md) et [`docs/evaluation/semaine2/hit_at_3_exp1.csv`](../semaine2/hit_at_3_exp1.csv) / [`exp2`](../semaine2/hit_at_3_exp2.csv) / [`exp3`](../semaine2/hit_at_3_exp3.csv).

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
> - `docs/evaluation/semaine2/comparaison_tailles_chunks.md` et `.csv` ont été alignés sur `5 286`, `3 159`, `2 171` chunks et `40` DCI (`153` fichiers cités dans le `.md`), avec d'anciennes moyennes/bornes de mots conservées (`106,3 / 188,3 / 302,1` dans le `.md` ; `106,3 / 158,3 / 302,1` dans le `.csv`).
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

## 2. Déclaration des outils d'IA (conformité)

- **LLM utilisé dans le code :** API **Groq** avec le modèle `openai/gpt-oss-120b` (dans `src/pipeline_securite_llm.py`, `src/interface_web.py`, `src/eval_llm_securite.py`, `src/test_llm_sans_RAG.py`, `src/traduction_fr_en.py`).
- **Embeddings locaux :** `intfloat/multilingual-e5-small` (`sentence-transformers` + `ChromaDB`).
- **OCR local :** `PyMuPDF` + `RapidOCR` (`onnxruntime`).
