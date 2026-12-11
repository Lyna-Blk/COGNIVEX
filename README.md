# Cognivex-Pharmaazor

**Assistant documentaire sur les médicaments référencés en Algérie**  
Projet RCR — M1 IA — Université Constantine 2 – Abdelhamid Mehri

## Présentation

Pharmaazor est un assistant documentaire qui aide à rechercher des informations sur les médicaments à partir de documents et de sources identifiés.

Le projet vise à retrouver les passages utiles et à indiquer les documents utilisés. Lorsque les sources disponibles ne permettent pas de vérifier une information, le système doit le signaler au lieu de la compléter par une supposition.

## Objectifs

- Identifier les médicaments par leur DCI et leurs noms commerciaux.
- Organiser les informations disponibles : forme, dosage et laboratoire.
- Retrouver les passages pertinents dans les documents collectés.
- Accompagner les réponses de références vérifiables.
- Signaler les informations manquantes, les différences entre sources et les limites de la recherche.

## Sources documentaires

Les documents sont conservés avec leurs références lorsque celles-ci sont disponibles : nom de la source, lien, pays et date de consultation.

- **ANPP** : source prioritaire pour les RCP et notices algériens disponibles.
- **Nomenclature du MIPH** : informations sur les produits enregistrés, notamment leurs noms commerciaux, formes et dosages.
- **Sources officielles étrangères** : utilisées en complément lorsque le document algérien recherché n’a pas été trouvé. Le pays d’origine est précisé ; elles ne sont pas présentées comme des documents algériens.
- **Sources secondaires** : identifiées comme telles dans le corpus et dans les réponses.

Lorsqu’un document n’est pas trouvé sur le portail de l’ANPP, l’équipe note les termes recherchés, la méthode et la date de recherche. La mention « document ANPP non trouvé » décrit le résultat de cette recherche ; elle ne prouve pas que le document n’existe pas.

## Limites

Pharmaazor est un outil documentaire. Il ne remplace pas un médecin ou un pharmacien et ne pose pas de diagnostic.

Il ne recommande pas de traitement ni de substitution. Une information absente des sources disponibles ne doit pas être présentée comme vérifiée.

## Format prévu des réponses

Quand les documents le permettent, la réponse présente :

1. Une réponse courte.
2. Une explication simple.
3. Le document, la source et le passage utilisés.
4. Les limites ou les informations qui n’ont pas pu être vérifiées.

## Technologies

- Python
- API Groq avec le modèle imposé `openai/gpt-oss-120b`
- PyMuPDF, pypdf, RapidOCR : lecture des PDF et OCR
- `sentence-transformers` (`intfloat/multilingual-e5-small`) et ChromaDB : recherche sémantique
- BM25 : recherche par mots-clés
- RapidFuzz : correspondance approchée des noms commerciaux
- NetworkX : graphe de connaissances (GraphML)
- python-dotenv : lecture de la clé `GROQ_API_KEY` dans le fichier `.env`

## Installation

Depuis le dossier du projet, installez les dépendances :

```bash
python -m pip install -r requirements.txt
```

Pour les étapes qui appellent le LLM, créer à la racine un fichier `.env` (non versionné) contenant `GROQ_API_KEY=...`. 

## Avancement du projet

| Semaine | Contenu | Statut |
|---|---|---|
| Semaine 1 | Collecte et préparation du corpus (audit, OCR, nettoyage, métadonnées) ; réponses du LLM seul, sans RAG | Terminée |
| Semaine 2 | Chunks, embeddings, base vectorielle, comparaison mots-clés / sémantique / hybride (Hit@3 par passage), normalisation des noms commerciaux, tableau de provenance par DCI (40 DCI) | Terminée |
| Semaine 3 | Graphe de connaissances : ontologie minimale (4 classes, 4 relations), construction depuis la nomenclature MIPH, 759 nœuds et 3 258 relations toutes sourcées, 3 requêtes d'exemple (1 et 2 sauts) | Terminée |
| Semaine 4 | Raisonnement : règles de sécurité R1–R8 ; extraction des interactions médicamenteuses avec leur source (782 passages, 39 DCI) ; moteur de chaînes multi-étapes sur le graphe (9/9 tests) ; contrôle de la réponse du LLM (13/13 tests) | Terminée  |
| Semaine 5 | Traces structurées et explicabilité sur le graphe ; outil de vérification des relations confirmées ; évaluation Q1–Q30 (LLM seul, RAG seul, configuration C : RAG BM25 + graphe + règles R1–R8) ; validation documentaire de 30 relations d'interaction (lot 2 + 15 relations) ; audit et réconciliation des chiffres | Terminée |

### Semaine 1 — Préparation du corpus

Le corpus (`data/corpus/`) n’est jamais modifié ; les résultats sont écrits dans `data/processed/` et `data/processed_corpus/`.

| Étape | Script | Rôle |
|---|---|---|
| 1. Audit | `src/audit_corpus.py` | Détecte les PDF scannés, vides ou corrompus, les doublons (SHA-256) et le bruit (en-têtes/pieds de page répétés). Écrit `corpus_audit_report.json` et `.txt`. |
| 2. OCR et nettoyage | `src/ocr_pipeline.py` | OCR (RapidOCR) des PDF scannés et des images, extraction et nettoyage des PDF avec texte. Produit un Markdown par document, avec un titre `## Page N` pour citer la page. Reprend là où il s’est arrêté. |
| 3. Métadonnées | `src/generate_corpus_metadata.py` | Regroupe par DCI les fiches DCI, les fichiers, le type de source, le niveau d’autorité et la qualité du texte dans `corpus_metadata.json`. |

### Semaine 2 — Recherche par mots-clés, sémantique et hybride (avec normalisation des noms commerciaux)

| Étape | Fichier | Rôle |
|---|---|---|
| 1. Table des noms commerciaux | `src/noms_commerciaux.py` | Construit `data/processed/table_noms_commerciaux.csv` (455 noms commerciaux → DCI, forme, dosage, laboratoire, niveau de source) et `data/processed/paires_noms_proches_lasa.csv`. Fournit `etendre_question()` : « CARDENSIEL » devient « CARDENSIEL (DCI : bisoprolol) » avant la recherche, et signale les noms proches non reconnus (risque LASA, ex. ANTALGEN ≈ ANTALGAN). Correspondance exacte d'abord, puis approchée (RapidFuzz), avec signalement des cas ambigus. |
| 2. Chunks | `src/build_chunks.py` | Découpe les documents en passages avec DCI, marque, type de document, fichier, page et section. Ajoute les passages de nomenclature. Taille selon `EXPERIENCE` dans `rag_config.py` (ou variable `COGNIVEX_EXP`). |
| 3. Embeddings + base | `src/build_vectordb.py` | Calcule les embeddings (`--recalculer` après chaque `build_chunks.py`) et monte une base ChromaDB par découpage. |
| 4. Hybride | `src/recherche_hybride.py` | Fusion RRF des classements BM25 et sémantique. |
| 5. Expansion FR→EN | `src/traduction_fr_en.py` | Ajoute à la requête les termes anglais correspondants, pour les RCP et notices rédigés en anglais. |
| 6. Comparaison | `src/compare_search.py` | Compare BM25, sémantique et hybride, avec normalisation et expansion. Références : `docs/evaluation/references_hit_at_3.json`. |
| 7. Hit@3 par passage | `src/evalue_hit3.py` | Évalue chaque passage retrouvé (Top 10) pour les 16 questions et les 3 découpages. Écrit `docs/evaluation/hit3/`. |
| 8. Provenance | `src/tableau_provenance.py` | Génère le tableau de provenance par DCI (sources, URL, date, statut) dans `docs/evaluation/semaine2/`. |

```bash
python src/noms_commerciaux.py
python src/build_chunks.py
python src/build_vectordb.py --recalculer
python src/compare_search.py
python src/evalue_hit3.py
python src/tableau_provenance.py
```

#### Résultats — comparaison des trois découpages

Chiffres recalculés à partir des fichiers finaux `data/processed/chunks_exp*.jsonl` (via `rag_config.charger_chunks()`) et `data/processed/embeddings/embeddings_exp*.npy`. Pour chaque découpage, le nombre d'embeddings est égal au nombre de chunks.

| Expérience | Taille / chevauchement | Chunks | Embeddings | Longueur moyenne (mots) | Min–max (mots) |
|---|---|---:|---:|---:|---:|
| 1 | 120 / 20 | 5 286 | 5 286 | 98,3 | 2–120 |
| 2 | 240 / 40 | 3 159 | 3 159 | 158,3 | 2–240 |
| 3 | 500 / 75 | 2 171 | 2 171 | 214,5 | 2–500 |

Les chunks couvrent 40 DCI et 153 fichiers sources.

#### Résultats — Hit@3 par passage

Le critère est le **passage de référence** (et non la DCI) : un passage est pertinent s'il correspond à une entrée de `references_hit_at_3.json`. Les 16 premières questions comprennent Q1–Q16 (dont 4 refus N/A → **12 questions avec réponse**) ; l'évaluation complète Q1–Q30 couvre **24 questions avec réponse** et 6 refus N/A. Détail par question et réconciliation complète : [`hit_par_question.md`](docs/evaluation/hit3/hit_par_question.md) et [`rapport_chiffres_unifie.md`](docs/evaluation/semaine%205/rapport_chiffres_unifie.md).

Sur Q1–Q16 (12 questions avec réponse, via `evalue_hit3.py`) :

| Méthode | 120/20 — Hit@1 / Hit@3 | 240/40 — Hit@1 / Hit@3 | 500/75 — Hit@1 / Hit@3 |
|---|---|---|---|
| BM25 | 7/12 · 9/12 | 7/12 · 9/12 | 7/12 · 9/12 |
| Sémantique | 6/12 · 10/12 | 6/12 · 9/12 | 6/12 · 7/12 |
| Hybride | 7/12 · 10/12 | 7/12 · 9/12 | 8/12 · 10/12 |

Sur Q1–Q30 (24 questions avec réponse, `hit_par_question.md`) :

| Méthode | 120/20 — Hit@3 | 240/40 — Hit@3 | 500/75 — Hit@3 |
|---|---:|---:|---:|
| BM25 | 13/24 | 14/24 | 15/24 |
| Sémantique | 12/24 | 12/24 | 9/24 |
| Hybride | 13/24 | 14/24 | 15/24 |

Observations :

- Pour BM25 et l'hybride, l'écart entre découpages est faible sur Q1–Q16 (1 question sur 12 au plus : 9/12 à 10/12). En revanche, **pour la recherche sémantique, l'écart entre `120/20` (10/12) et `500/75` (7/12) est de 3 questions sur 12** (et de 3 questions sur 24 sur Q1–Q30 : 12/24 vs 9/24) : les grands passages 500/75 dégradent nettement la recherche sémantique seule.
- Q6 (dose maximale de paracétamol) n'est pas retrouvée dans le Top 3 en BM25 ni en hybride ; Q14 (azithromycine, source en anglais) échoue en sémantique seule.
- Les différences entre `hit_at_3_exp*.csv` (`compare_search.py`) et `hit_par_question.md` (`evalue_hit3.py`) sont expliquées dans [`rapport_chiffres_unifie.md`](docs/evaluation/semaine%205/rapport_chiffres_unifie.md).

#### Tableau de provenance

[`tableau_provenance.md`](docs/evaluation/semaine2/tableau_provenance.md) et `.csv` : pour chacune des 40 DCI, sources, officielles, URL, date et statut. 39 DCI respectent la règle (au moins 3 sources dont une officielle). L'**hydrochlorothiazide** est marquée « introuvable » : aucun RCP ni notice dans le corpus (3 sources officielles consultées, listées avec leur date).

À compléter : la colonne « vérifié oui/non » pour les sources citées par le LLM seul (OMS, Micromedex, SmPC) et le détail des termes recherchés pour l'hydrochlorothiazide.

### Semaine 3 — Graphe de connaissances

Le graphe est construit par `src/build_kg.py` à partir de la nomenclature MIPH (Excel, août 2026), au niveau de la **présentation** : une ligne de la nomenclature = un nœud Produit avec forme et dosage. **Chaque relation porte sa source** (ligne Excel). Les interactions médicamenteuses ne sont pas encore dans le graphe (prévu semaine 4).

```bash
python src/build_kg.py
```

Sorties dans `data/kg/` : `kg_graph.graphml`, `relations_graph.csv` (sujet, prédicat, objet, source). Rapport : [`docs/evaluation/semaine 3/kg_graph.md`](docs/evaluation/semaine%203/kg_graph.md), régénéré par `build_kg.py`.

#### Ontologie minimale

| Classe | Rôle | Identifiant |
|---|---|---|
| Produit | une présentation commerciale (nom, forme, dosage) | `prod:<ligne Excel>` |
| DCI | substance active | `dci:<nom normalisé>` |
| CodeATC | code ATC de la substance | `atc:<code>` |
| ClasseTherapeutique | classe de la liste des 40 médicaments | `classe:<nom normalisé>` |

| Relation | Domaine → Portée | Sens |
|---|---|---|
| aPourDCI | Produit → DCI | orientée |
| aPourATC | DCI → CodeATC | orientée |
| appartientAClasse | DCI → ClasseTherapeutique | orientée |
| memeDCIMemeDosage | Produit ↔ Produit | symétrique |

#### Résultats

Le graphe contient **759 nœuds** et **3 258 relations**, dont 0 sans source.

| Classe de nœuds | Nombre |
|---|---:|
| Produit | 676 |
| DCI | 40 |
| CodeATC | 40 |
| ClasseTherapeutique | 3 |

| Relation | Nombre | Source de chaque relation |
|---|---:|---|
| aPourDCI | 676 | ligne de la nomenclature du produit |
| aPourATC | 40 | 1re ligne de la DCI dans la nomenclature |
| appartientAClasse | 40 | 1re ligne de la DCI |
| memeDCIMemeDosage (équivalences) | 2 502 | les deux lignes qui s'équivalent |
| **Total** | **3 258** | |

Les équivalences sont stockées une seule fois par paire (relation symétrique). Même DCI et même dosage ne prouvent pas un générique officiel : à vérifier par un pharmacien.

Les chiffres de référence de l'enseignant (757 nœuds, 4 210 relations) ne sont pas reproductibles avec le fichier Excel fourni : avec « même DCI + même dosage », on obtient 759 nœuds et 3 258 relations.

**Requêtes d'exemple**

| Requête | Sauts | Résultat |
|---|---|---|
| R1 — produits de la DCI bisoprolol | 1 | 26 présentations, 17 noms distincts (BISOPROLOL BEKER, CARDENSIEL, BONACOR…) |
| R2 — équivalents d'AMLOR 5 mg | 2 (équivalences) | 15 équivalents (AMLODAL figure deux fois : deux lignes Excel distinctes) |
| R3 — code ATC et classe de CARDENSIEL | 2 (classification) | bisoprolol → C07AB07, Antihypertenseurs |

### Semaine 4 — Raisonnement (en cours)

Objectif : écrire des règles explicites, les combiner au raisonnement du LLM et réussir des chaînes multi-étapes sur le graphe. Les règles de sécurité R1–R8 sont décrites dans [`regles_securite.md`](docs/evaluation/semaine%204/regles_securite.md) et appliquées dans `src/garde_fous.py`, `src/graph_reasoning.py` et `src/pipeline_securite_llm.py`.

| Étape | Script | Rôle |
|---|---|---|
| 1. Extraction des interactions | `src/extraire_interactions.py` | Lit `data/processed_corpus/` (Markdown avec `## Page N`), repère la section « Interactions » (4.5 des RCP, « Autres médicaments et … » des notices, 7 des DailyMed), la découpe en passages **littéraux** et écrit `interactions_tous.csv`. **Sans LLM, sans clé API.** |
| 2. Raisonnement sur le graphe | `src/graph_reasoning.py` | Classe `MoteurGraphe` : résout les noms commerciaux (sans jamais deviner un cas LASA), exécute des requêtes à 1, 2, 3 et 4 sauts et ajoute la couche d'interactions sous contrôle des règles de sécurité. Deux modes : `confirmed_only` (seules les lignes `statut_revision = valide`) et `audit_candidates` (lignes avec interactant et preuve littérale, toujours signalées « à vérifier »). |
| 3. Évaluation des chaînes | `src/eval_graph_chains.py` | Exécute les 9 cas de `graph_queries_tests.json` et écrit `graph_chains_report.md`. |
| 4. Garde-fous + LLM | `src/eval_llm_securite.py` | Teste les garde-fous avant le LLM (hors périmètre, dépassement de dose, LASA, DCI sans document, substance hors projet), l'injection graphe + R1–R8 dans le prompt, et le contrôle de la réponse après génération. Écrit `llm_securite_report.md`. |
| 5. Interface | `src/interface_web.py` | Interface Streamlit : recherche (hybride, BM25, sémantique) + réponse Groq à partir des passages affichés. |

```bash
python src/extraire_interactions.py --tout        # tous les DCI
python src/extraire_interactions.py --dci amlodipine losartan
python src/eval_graph_chains.py                    # rapport des chaînes multi-étapes
python src/eval_llm_securite.py                    # rapport garde-fous + LLM
streamlit run src/interface_web.py
```

#### Extraction des interactions

Pour chaque ligne du CSV : le passage, la ligne qui nomme l'interactant (`preuve`), le fichier, la page, le niveau **tel qu'écrit dans la source** (jamais deviné), l'autorité (officielle, officielle étrangère, secondaire), la date de la source, la date de consultation et l'URL lorsqu'elles existent.

| Indicateur | Valeur |
|---|---|
| Lignes extraites | 782 (91 fichiers sources, 39 DCI) |
| Lignes avec interactant identifié | 714 (68 sans interactant à compléter manuellement) |
| Arêtes candidates vérifiées littéralement (`verifie_litteral = oui`) | 709 (RCP : 439, notices : 146, autres documents : 124) |
| Lignes validées dans `interactions_tous.csv` | 0 : les 782 lignes sont `a_reviser` (lots manuels dans `docs/evaluation/semaine 5/`) |
| Niveaux des 709 arêtes candidates | mentionnée 402, précaution d'emploi 114, à prendre en compte 89, association déconseillée 83, contre-indication 21 |

#### Chaînes multi-étapes sur le graphe

Le graphe MIPH compte **759 nœuds** et **3 258 arêtes**. Couche interactions : **0** arête confirmée (mode `confirmed_only`) et **709** arêtes candidates (mode `audit_candidates`). Résultat : **9 tests sur 9** réussis ([rapport](docs/evaluation/semaine%204/graph_chains_report.md)).

| Test | Ce qui est vérifié | Résultat |
|---|---|---|
| T1 | COZZAR → losartan → C09CA01 → Antihypertenseurs (2 sauts) | PASS |
| T2, T3 | Équivalents de même DCI et même dosage (ACNESTOP, AMLOR 5 mg) | PASS |
| T4 | BIOFENAC FAST + ASPIRINE CARDIO (3–4 sauts, conflit conservé selon la dose) | PASS |
| T5 | ALDACTONE + ASPIRINE CARDIO (3 sauts, `précaution d'emploi`, `a_verifier`) | PASS |
| T6 | ALDACTONE + COVERSYL via le préfixe ATC C09AA (4 sauts, conflit de sources conservé) | PASS |
| T7 | COZZAR + sacubitril : abstention (R5) | PASS |
| T8 | ALDACTONE + ASPIRINE CARDIO en `confirmed_only` : aucune ligne `a_reviser` présentée comme fait (R8) | PASS |
| T9 | Antalgen : blocage LASA (ANTALGAN / ANTALFEN) | PASS |

#### Règles de sécurité, outil de vérification et LLM

- [`llm_securite_report.md`](docs/evaluation/semaine%204/llm_securite_report.md) : garde-fous avant LLM 5/5, injection graphe + R1–R8 dans le prompt (Groq `openai/gpt-oss-120b`) 5/5, contrôle après génération (source, niveau, R5/R8) 3/3.
- `src/interface_web.py` intègre `src/pipeline_securite_llm.py` et `src/graph_reasoning.py` (modes `confirmed_only` / `audit_candidates`, chaînes multi-étapes, conflits, sources, preuves littérales et garde-fous).
- `src/verifier_interactions.py` (Semaine 5) : outil de vérification autonome interrogeant uniquement les relations confirmées (`statut_revision = valide`, `verifie_litteral = oui` ; affiche `passage`, `page`, `niveau`, `date_source`, `fichier`, ou s'abstient en l'absence de preuve confirmée).
- [`traces_exemples.md`](docs/evaluation/semaine%205/traces_exemples.md) (Semaine 5) : format de trace structurée et 3 exemples réels exécutés sur `MoteurGraphe` avec sources, dates/versions et statuts de validation.

#### Limites actuelles

- **Interactant** : 68 lignes sur 782 ont encore un `interactant` vide ; 73 lignes au total sont écartées en mode `audit_candidates`.
- **Validation humaine (R8)** : tant que les lots validés manuellement ne sont pas reportés en `statut_revision = valide` dans `interactions_tous.csv`, le mode strict `confirmed_only` renvoie 0 arête d'interaction.
- **Vérification littérale** : `verifie_litteral = oui` signifie que la preuve est copiée du passage, pas qu'une personne l'a relue.
- **Effet** : le champ `effet` regroupe les phrases du passage qui contiennent un mot d'effet ; quand un passage cite plusieurs médicaments, l'effet peut concerner un autre interactant. Il ne doit pas être lu comme un fait par médicament.
- **Sources incomplètes (R6)** : sur 782 lignes, 140 n'ont pas de date de source, 212 pas d'URL et 213 pas de date de consultation (signalées « non précisée » conformément à R6).
- **Niveau `mentionnée` (R4)** : attribué à 402 des 709 arêtes candidates, alors que R4 demande une validation humaine avant ce classement (`niveau_effectif = non précisé (mentionnée sans libellé explicite)` lorsque `niveau_source` est absent).
- **Couverture** : `hydrochlorothiazide` n'a aucun RCP ni notice dans le corpus.

### Semaine 5 — Évaluation finale, traces et vérification

Objectif : rendre le raisonnement explicable (traces), vérifier les relations d'interaction contre les documents d'origine, et comparer les configurations sur les 30 questions de test. Les détails sont dans `docs/evaluation/semaine 5/`.

| Livrable | Fichiers | Contenu |
|---|---|---|
| Traces et explicabilité | [`traces_exemples.md`](docs/evaluation/semaine%205/traces_exemples.md) | Format de trace structurée de `MoteurGraphe` et 3 exemples réels : classification à 2 sauts (COZZAR), interaction à 4 sauts avec conflit de sources (ALDACTONE + COVERSYL), abstention R5 (COZZAR + sacubitril). |
| Outil de vérification | `src/verifier_interactions.py`, [`outil_verification_exemples.md`](docs/evaluation/semaine%205/outil_verification_exemples.md), [`exemples_relations_confirmees.csv`](docs/evaluation/semaine%205/exemples_relations_confirmees.csv) | Interroge uniquement les relations `valide` + `verifie_litteral = oui` (R8). 6 exemples d'exécution : 3 abstentions sur la base réelle (R8, R5, LASA) et 3 réponses confirmées sur 5 relations de démonstration. |
| Audit des chiffres | [`rapport_chiffres_unifie.md`](docs/evaluation/semaine%205/rapport_chiffres_unifie.md) | Chiffres officiels recalculés sur les fichiers finaux (chunks, graphe, interactions), Hit@3 par question, explication des écarts entre rapports. |
| Évaluation Q1–Q30 | [`eval_q1_q30.md`](docs/evaluation/semaine%205/eval_q1_q30.md), `eval_q1_q30.csv`, `evaluation_llm_seul_q1_q30.csv`, `evaluation_rag_only_q1_30.csv`, `rag_only_q1_30_hybrid.csv` | Trois configurations comparées (voir ci-dessous). |
| Validation des relations | `validation_lot2.csv`, `validation_relations_15.csv`, [`evaluation_30_relations.md`](docs/evaluation/semaine%205/evaluation_30_relations.md) | Relecture de 30 relations contre les PDF d'origine. |
| Synthèse Personne 2 | [`RAPPORT_FINAL_PERSONNE2.md`](docs/evaluation/semaine%205/RAPPORT_FINAL_PERSONNE2.md) | RAG seul Q1–Q30 et examen des 15 relations. |

#### Évaluation Q1–Q30 : trois configurations

| Configuration | Exacte | Fausse | Abstention |
|---|---:|---:|---:|
| A — LLM seul, sans RAG (Groq `openai/gpt-oss-120b`) | 2/30 | 19/30 | 9/30 |
| B — RAG seul (hybride, top 5, même LLM) | non chiffré : 30/30 réponses générées, relecture humaine terminée | | |
| C1 — RAG BM25 (240/40, top 5) + graphe + R1–R8, `confirmed_only` | 18/30 | 1/30 | 11/30 |
| C2 — même configuration, `audit_candidates` | 17/30 | 2/30 | 11/30 |

- **A** : classement par rapport au corrigé (`corrige_questions1-30.md`). Seules Q9 et Q30 sont exactes ; la plupart des réponses sont fausses ou ajoutent des informations non vérifiées dans les sources.
- **B** : les 30 réponses sont générées (statut technique OK) et relues par une personne. La colonne `attention_niveau` signale 14 questions (Q17–Q30) où le niveau d'interaction ou l'abstention doivent être revérifiés. Le statut OK ne garantit pas l'exactitude médicale.
- **C** : le LLM n'est pas appelé. Pour Q17–Q26, une réponse est *exacte* si l'interactant et le niveau attendus figurent dans la preuve fournie (graphe, sinon passages du top 5), *fausse* si le graphe donne un autre niveau, *abstention* s'il n'y a aucune preuve exploitable. C mesure donc la preuve disponible, pas un texte généré : la comparaison directe avec A doit être nuancée.
- **Abstentions de C (11)** : 6 sont attendues (Q7, Q8, Q15, Q16, Q27, Q30) ; Q6 est bloquée par le garde-fou de dépassement de dose ; les 4 autres (Q20, Q21, Q22, Q25) viennent de la règle R8 (aucune ligne validée) ou d'une preuve absente du top 5.
- **Erreurs de C** : Q29 (éléments `denacine` et `derma` absents du graphe) dans les deux variantes ; Q18 en C2 (le graphe donne `mentionnée` au lieu de « précaution d'emploi » : l'extraction ou l'attendu est à corriger).

#### Validation documentaire de 30 relations

Les 30 relations (lot 2 et 15 relations) sont relues contre les PDF d'origine. Les fichiers `validation_lot2.csv` et `validation_relations_15.csv` ont la même structure.

| Résultat | Nombre | Part |
|---|---:|---:|
| Validé (niveau et interactant à contrôler) | 14 | 46,7 % |
| Rejeté : interactant invalide (faux positif ou fragment) | 4 | 13,3 % |
| Rejeté : non confirmé dans le RCP original | 12 | 40 % |
| **Total** | **30** | 100 % |

| Lot | Validé | Faux positif | Non confirmé |
|---|---:|---:|---:|
| Lot 2 | 11 | 4 | 0 |
| 15 relations | 3 | 0 | 12 |

- Sur les relations vérifiables (hors 12 sans RCP original), **14/18 = 77,8 %** sont validées.
- Le niveau `mentionnée` est le plus fragile : 4 relations sur 5 sont des faux positifs, issues surtout de notices (ex. `naproxene / bottleof60tablets`, `losartan / losartan`).
- Les 10 relations du périndopril sont toutes non confirmées : aucun RCP original exploitable n'a été identifié.
- `source_texte`, `sujet_dans_source` et `niveau_dans_source` valent 30/30 et `objet_dans_source` 26/30. Ces valeurs viennent du vérificateur automatique, qui s'est trompé au moins une fois (atenolol / ozanimod) : à lire avec prudence.
- « Validé » signifie que le passage est retrouvé dans le PDF ; le niveau exact reste à contrôler.

#### Limites de la semaine 5

- Les lignes validées de ces deux lots ne sont pas encore reportées en `statut_revision = valide` dans `interactions_tous.csv` ; le mode `confirmed_only` renvoie donc 0 arête (R8).
- Les 15 relations contiennent 12 cas non confirmés faute de RCP original ; ce n'est pas la preuve que ces interactions n'existent pas.
- La configuration B n'a pas de décompte exacte/fausse : seule la relecture humaine est consignée.
- Les chiffres A et C reposent sur des règles de notation différentes (réponse générée contre preuve fournie).

## Documentation

### 1. Présentation du projet

- [Cahier des charges](docs/CDC_Projet_2_Pharmeazor_FINAL.pdf)

### 2. Questions de test

- [Questions posées au LLM](docs/evaluation/semaine%201/questions_llm.md)

### 3. Évaluation du LLM
- [Semaine 1 — Réponses du LLM seul (sans RAG)](docs/evaluation/semaine%201/reponses_sans_RAG.md)

- [Semaine 1 — Analyse des réponses du LLM sans RAG](docs/evaluation/semaine%201/analyse_reponses_sans_RAG(1-8).md)

### 4. Recherche

- [Semaine 2/5 — Hit@k par question et par découpage (Q1–Q30)](docs/evaluation/hit3/hit_par_question.md)
- [Semaine 2 — Synthèse Hit@3 par passage](docs/evaluation/hit3/synthese_hit3_par_passage.md)
- [Semaine 2 — Comparaison BM25 / sémantique / hybride — expérience 1 (120/20)](docs/evaluation/semaine2/comparaison_recherche_exp1.md)
- [Semaine 2 — Comparaison BM25 / sémantique / hybride — expérience 2 (240/40)](docs/evaluation/semaine2/comparaison_recherche_exp2.md)
- [Semaine 2 — Comparaison BM25 / sémantique / hybride — expérience 3 (500/75)](docs/evaluation/semaine2/comparaison_recherche_exp3.md)
- [Semaine 2 — Synthèse de la comparaison des tailles de chunks](docs/evaluation/semaine2/comparaison_tailles_chunks.md)
- [Semaine 2 — Références Hit@3](docs/evaluation/references_hit_at_3.json)
- [Semaine 2 — Notebook : embeddings et base vectorielle](notebooks/recherche.ipynb)

### 5. Provenance des sources

- [Tableau de provenance par DCI (Markdown)](docs/evaluation/semaine2/tableau_provenance.md)
- [Tableau de provenance par DCI (CSV)](docs/evaluation/semaine2/tableau_provenance.csv)

### 6. Graphe de connaissances

- [Semaine 3 — Rapport du graphe : relations par type, sources, requêtes d'exemple](docs/evaluation/semaine%203/knowledge_graph.md)
- [Semaine 3 — Relations avec leur source (CSV)](data/knowledge_graph/relations_graph.csv)
- [Semaine 3 — Graphe (GraphML)](data/knowledge_graph/knowledge_graph.graphml)

### 7. Raisonnement et interactions (Semaine 4)

- [Semaine 4 — Règles de sécurité R1–R8](docs/evaluation/semaine%204/regles_securite.md)
- [Semaine 4 — Passages candidats d'interactions (CSV)](docs/evaluation/semaine%204/interactions_tous.csv)
- [Semaine 4 — Cas de test des chaînes multi-étapes (JSON)](docs/evaluation/semaine%204/graph_queries_tests.json)
- [Semaine 4 — Rapport des chaînes multi-étapes sur le graphe](docs/evaluation/semaine%204/graph_chains_report.md)
- [Semaine 4 — Rapport règles de sécurité + graphe + LLM](docs/evaluation/semaine%204/llm_securite_report.md)

### 8. Traces, explicabilité, vérification et évaluation finale (Semaine 5)

- [Semaine 5 — Traces structurées et exemples de requêtes sur le graphe](docs/evaluation/semaine%205/traces_exemples.md)
- [Semaine 5 — Rapport d'audit et de chiffres unifiés](docs/evaluation/semaine%205/rapport_chiffres_unifie.md)
- [Semaine 5 — Exemples de l'outil de vérification confirmée](docs/evaluation/semaine%205/outil_verification_exemples.md)
- [Semaine 5 — Relations confirmées d'exemple (CSV)](docs/evaluation/semaine%205/exemples_relations_confirmees.csv)
- [Semaine 5 — Évaluation Q1–Q30 configuration C](docs/evaluation/semaine%205/eval_q1_q30.md)
- [Semaine 5 — Validation lot 2](docs/evaluation/semaine%205/validation_lot2.csv)
- [Semaine 5 — Validation de 15 relations](docs/evaluation/semaine%205/validation_relations_15.csv)
- [Semaine 5 — Évaluation de la précision des 30 relations](docs/evaluation/semaine%205/evaluation_30_relations.md)
- [Semaine 5 — Évaluation Q1–Q30 configuration C (CSV)](docs/evaluation/semaine%205/eval_q1_q30.csv)
- [Semaine 5 — Évaluation du LLM seul Q1–Q30 (CSV)](docs/evaluation/semaine%205/evaluation_llm_seul_q1_q30.csv)
- [Semaine 5 — Réponses du RAG seul Q1–Q30 (CSV)](docs/evaluation/semaine%205/rag_only_q1_30_hybrid.csv)
- [Semaine 5 — Évaluation et relecture du RAG seul Q1–Q30 (CSV)](docs/evaluation/semaine%205/evaluation_rag_only_q1_30.csv)
- [Semaine 5 — Rapport final Personne 2](docs/evaluation/semaine%205/RAPPORT_FINAL_PERSONNE2.md)

## Équipe
- Lyna Anfel BELKHAIRI
- Ibtihal BOUFENNARA
- Oumeima DREIBINE
- Hadil KERSOUHI
- Aya BECHKRI