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
| Semaine 5 | Traces structurées & explicabilité sur le graphe ([`traces_exemples.md`](docs/evaluation/semaine%205/traces_exemples.md)) ; évaluation Q1–Q30 configuration C ([`eval_q1_q30.md`](docs/evaluation/semaine%205/eval_q1_q30.md)) | En cours |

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

Chiffres recalculés à partir des fichiers `data/processed/chunks_exp*.jsonl`. Pour chaque découpage, le nombre d'embeddings et le nombre de vecteurs ChromaDB sont égaux au nombre de chunks.

| Expérience | Taille / chevauchement | Chunks | Embeddings | Vecteurs ChromaDB | Longueur moyenne (mots) | Min–max (mots) |
|---|---|---:|---:|---:|---:|---:|
| 1 | 120 / 20 | 5 615 | 5 615 | 5 615 | 98,5 | 2–120 |
| 2 | 240 / 40 | 3 333 | 3 333 | 3 333 | 159,5 | 2–240 |
| 3 | 500 / 75 | 2 282 | 2 282 | 2 282 | 216,7 | 2–500 |

Les chunks couvrent 40 DCI et 152 fichiers sources.

#### Résultats — Hit@3 par passage

Le critère est le **passage de référence** (et non la DCI) : un passage est pertinent s'il correspond à une entrée de `references_hit_at_3.json`. Les 16 questions comprennent les 8 questions initiales (Q1–Q8) et 8 questions neuves (Q9–Q16). Les 4 questions attendues en refus (Q7, Q8, Q15, Q16) sont notées N/A et ne comptent pas dans les taux : il reste **12 questions avec réponse** (Q1–Q6, Q9–Q14). Normalisation et expansion anglaise activées pour les trois méthodes. Détail par question : [`synthese_hit3_par_passage.md`](docs/evaluation/hit3/synthese_hit3_par_passage.md).

| Méthode | 120/20 — Hit@1 / Hit@3 | 240/40 — Hit@1 / Hit@3 | 500/75 — Hit@1 / Hit@3 |
|---|---|---|---|
| BM25 | 7/12 · 9/12 | 7/12 · 9/12 | 7/12 · 9/12 |
| Sémantique | 6/12 · 10/12 | 6/12 · 9/12 | 6/12 · 7/12 |
| Hybride | 7/12 · 10/12 | 7/12 · 9/12 | 8/12 · 10/12 |

Hit@3 sur les 6 questions neuves avec réponse (Q9–Q14) :

| Méthode | 120/20 | 240/40 | 500/75 |
|---|---:|---:|---:|
| BM25 | 5/6 | 5/6 | 5/6 |
| Sémantique | 5/6 | 4/6 | 3/6 |
| Hybride | 6/6 | 6/6 | 5/6 |

Observations :

- L'écart entre les découpages est faible (une question sur 12 au plus pour BM25 et l'hybride). Le découpage 500/75 garde le meilleur Hit@1 en hybride (8/12) et reste à 10/12 en Hit@3 ; la recherche sémantique seule y est la moins bonne (7/12).
- Q6 (dose maximale de paracétamol) n'est retrouvée par aucune méthode hybride ni BM25 dans le Top 10 ; Q14 (azithromycine, source en anglais) échoue en sémantique seule.
- L'ancien score « 8/8 » mesurait la bonne DCI en tête. Il est remplacé par ces résultats au niveau du passage.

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
| Lignes avec interactant identifié | 714 (68 à compléter manuellement) |
| Arêtes candidates vérifiées littéralement (`verifie_litteral = oui`) | 709 (RCP : 439, notices : 146, autres documents : 124) |
| Lignes validées par un humain | 0 : les 782 lignes sont `a_reviser` |
| Niveaux des 709 arêtes candidates | mentionnée 402, précaution d'emploi 114, à prendre en compte 89, association déconseillée 83, contre-indication 21 |

#### Chaînes multi-étapes sur le graphe

Le graphe MIPH compte 759 nœuds et 3 258 arêtes. Couche interactions : **0** arête confirmée (mode `confirmed_only`) et **709** arêtes candidates (mode `audit_candidates`). Résultat : **9 tests sur 9** réussis ([rapport](docs/evaluation/semaine%204/graph_chains_report.md)).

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

#### Règles de sécurité et LLM

[`llm_securite_report.md`](docs/evaluation/semaine%204/llm_securite_report.md) : garde-fous avant LLM 5/5, injection graphe + R1–R8 dans le prompt 5/5, contrôle après génération (source, niveau, R5/R8) 3/3, avec appels Groq réels.

#### Limites actuelles

- **Interactant** : 68 lignes sur 782 ont encore un `interactant` vide ; 73 lignes au total sont écartées en mode `audit_candidates`.
- **Effet** : le champ `effet` regroupe les phrases du passage qui contiennent un mot d'effet ; quand un passage cite plusieurs médicaments, l'effet peut concerner un autre interactant. Il ne doit pas être lu comme un fait par médicament.
- **Vérification littérale** : `verifie_litteral = oui` signifie que la preuve est copiée du passage, pas qu'une personne l'a relue.
- **Sources incomplètes** : sur 782 lignes, 140 n'ont pas de date de source, 212 pas d'URL et 213 pas de date de consultation (signalées « non précisée » conformément à R6).
- **Niveau `mentionnée`** : attribué à 402 des 709 arêtes candidates, alors que R4 demande une validation humaine avant ce classement (`niveau_effectif = non précisé (mentionnée sans libellé explicite)` lorsque `niveau_source` est absent).
- **Couverture** : `hydrochlorothiazide` n'a aucun document d'interaction dans le corpus.
- **Graphe** : aucune arête d'interaction n'est confirmée tant que les lignes ne sont pas relues et passées en `statut_revision = valide`.
- **Interface** : `src/interface_web.py` intègre `MoteurGraphe` et `pipeline_securite_llm` (affichage des étapes, conflits, sources et preuves littérales).

## Documentation

### 1. Présentation du projet

- [Cahier des charges](docs/CDC_Projet_2_Pharmeazor_FINAL.pdf)

### 2. Questions de test

- [Questions posées au LLM](docs/evaluation/questions_llm.md)

### 3. Évaluation du LLM
- [Semaine 1 — Réponses du LLM seul (sans RAG)](docs/evaluation/reponses_sans_RAG.md)

- [Semaine 1 — Analyse du réponses du LLM sans RAG ](docs/evaluation/analyse_reponses_sans_RAG.md)

### 4. Recherche

- [Semaine 2 — Hit@3 par passage : 16 questions × 3 méthodes × 3 découpages](docs/evaluation/hit3/synthese_hit3_par_passage.md)
- [Semaine 2 — Comparaison BM25 / sémantique / hybride — expérience 1 (120/20)](docs/evaluation/semaine2/comparaison_recherche_exp1.md)
- [Semaine 2 — Comparaison BM25 / sémantique / hybride — expérience 2 (240/40)](docs/evaluation/semaine2/comparaison_recherche_exp2.md)
- [Semaine 2 — Comparaison BM25 / sémantique / hybride — expérience 3 (500/75)](docs/evaluation/semaine2/comparaison_recherche_exp3.md)
- [Semaine 2 — Synthèse de la comparaison des tailles de chunks](docs/evaluation/comparaison_tailles_chunks.md)
- [Semaine 2 — Références Hit@3](docs/evaluation/references_hit_at_3.json)
- [Semaine 2 — Notebook : embeddings et base vectorielle](notebooks/recherche.ipynb)

### 5. Provenance des sources

- [Tableau de provenance par DCI (Markdown)](docs/evaluation/semaine2/tableau_provenance.md)
- [Tableau de provenance par DCI (CSV)](docs/evaluation/semaine2/tableau_provenance.csv)

### 6. Graphe de connaissances

- [Semaine 3 — Rapport du graphe : relations par type, sources, requêtes d'exemple](docs/evaluation/semaine%203/kg_graph.md)
- [Semaine 3 — Relations avec leur source (CSV)](data/kg/relations_graph.csv)
- [Semaine 3 — Graphe (GraphML)](data/kg/kg_graph.graphml)

### 7. Raisonnement et interactions

- [Semaine 4 — Règles de sécurité R1–R8](docs/evaluation/semaine%204/regles_securite.md)
- [Semaine 4 — Passages candidats d'interactions (CSV)](docs/evaluation/semaine%204/interactions_tous.csv)
- [Semaine 4 — Cas de test des chaînes multi-étapes (JSON)](docs/evaluation/semaine%204/graph_queries_tests.json)
- [Semaine 4 — Rapport des chaînes multi-étapes sur le graphe](docs/evaluation/semaine%204/graph_chains_report.md)
- [Semaine 4 — Rapport règles de sécurité + graphe + LLM](docs/evaluation/semaine%204/llm_securite_report.md)

### 8. Traces, explicabilité et évaluation finale (Semaine 5)

- [Semaine 5 — Traces structurées et exemples de requêtes sur le graphe](docs/evaluation/semaine%205/traces_exemples.md)
- [Semaine 5 — Évaluation Q1–Q30 configuration C](docs/evaluation/semaine%205/eval_q1_q30.md)
- [Semaine 5 — Validation lot 2](docs/evaluation/semaine%205/validation_lot2.csv)

## Équipe
- Lyna Anfel BELKHAIRI
- Ibtihal BOUFENNARA
- Oumeima DREIBINE
- Hadil KERSOUHI
- Aya BECHKRI
