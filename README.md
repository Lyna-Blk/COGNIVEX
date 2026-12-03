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
| Semaine 4 | Raisonnement : règles explicites combinées au LLM ; chaînes multi-étapes sur le graphe ; extraction des interactions médicamenteuses avec leur source | Terminée |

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

Objectif : écrire des règles explicites, les combiner au raisonnement du LLM et réussir des chaînes multi-étapes sur le graphe. Les règles de sécurité sont dans `src/garde_fous.py`.

**Extraction des interactions (personne 3)** — `src/extraire_interactions.py` lit `data/processed_corpus/` (Markdown avec `## Page N`) et fonctionne en deux étapes :

| Étape | Rôle |
|---|---|
| A. Règles (sans LLM) | Repère la section « Interactions » de chaque RCP ou notice, la découpe en passages **littéraux** et garde pour chacun : fichier, page, date de la version de la source, date de consultation, niveau cité par la source (jamais deviné : « non precise » sinon) et autorité de la source (officielle, officielle étrangère, secondaire). |
| B. LLM (`--llm`) | Le LLM (`openai/gpt-oss-120b`) lit un passage et propose l'interactant et l'effet. La ligne n'est gardée que si l'interactant et la phrase citée existent mot pour mot dans le passage. |

```bash
python src/extraire_interactions.py --tout        # tous les DCI
python src/extraire_interactions.py               # DCI de la personne 3 (2e moitié alphabétique)
python src/extraire_interactions.py --dci amlodipine losartan
python src/extraire_interactions.py --llm --max 5 # test de l'étape B sur 5 passages
```

Sorties dans `docs/evaluation/semaine 4/` : `interactions_candidats_*.csv` (étape A) et `interactions_*.csv` (étape B, lignes vérifiées).

Résultat provisoire de l'étape A sur tous les DCI : **380 passages candidats** (327 avec un mot-clé d'interaction, 53 marqués `mot_cle_interaction = non` à relire). Limites connues :

- Aucune section d'interactions trouvée pour la lévofloxacine et la nifédipine ; le RCP du ramipril n'a pas de titre « Interactions » (à relire à la main).
- Les RCP EMC de l'azithromycine, de la ciprofloxacine et de la clarithromycine sont des pages tronquées (titres d'onglets seulement) : à recollecter.
- Les pages `secondaire` (capture OCR de dzair-pharma, par exemple perindopril) sont bruitées et doivent être relues.
- L'étape B n'a pas encore été exécutée : les colonnes `interactant`, `effet` et `verifie_litteral` sont vides tant qu'elle n'a pas tourné.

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

- [Semaine 4 — Passages candidats d'interactions (CSV)](docs/evaluation/semaine%204/interactions_candidats_tous.csv)

## Équipe
- Lyna Anfel BELKHAIRI
- Ibtihal BOUFENNARA
- Oumeima DREIBINE
- Hadil KERSOUHI
- Aya BECHKRI