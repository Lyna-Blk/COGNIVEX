# Traces d'exécution et explicabilité sur le graphe

Ce document formalise le format de trace structurée produit par [`src/graph_reasoning.py`](../../../src/graph_reasoning.py) (`MoteurGraphe.executer_chaine_graphe`) et présente **3 exemples réels** exécutés sur le graphe Pharmeazor (`data/knowledge_graph/knowledge_graph.graphml` : 759 nœuds, 3 258 arêtes) et la couche d'interactions ([`interactions_tous.csv`](../semaine%204/interactions_tous.csv) : 782 lignes).

---

## 1. Format de trace structurée

Chaque appel à `MoteurGraphe(mode=...).executer_chaine_graphe(question)` produit une trace auditable composée des champs suivants :

| Rubrique | Champs du moteur (`graph_reasoning.py`) | Rôle pour l'explicabilité et les règles R1–R8 |
|---|---|---|
| **Requête & mode** | `question`, `mode` (`confirmed_only` \| `audit_candidates`), `type_requete`, `nb_hops` | Distingue les faits validés (R8) des candidats à réviser ; précise la profondeur du parcours. |
| **Statut & décision** | `status` (`ok`, `a_verifier`, `conflit_sources`, `preuve_insuffisante`, `ambigu_lasa`) | Traduit la décision sécurité (autorisation, revue humaine R8, signalement conflit, abstention R5 ou blocage LASA). |
| **Entités résolues** | `dcis_identifiees`, `produits_identifies` | Relie les noms commerciaux à leur DCI et présentations MIPH (lignes Excel). |
| **Chemin parcouru** | `chemin_etapes[]` (`etape`, `sujet`, `predicat`, `objet`, `niveau`, `source`, `date_source`, `statut_validation`) | Trace saut par saut les relations traversées et leur validation individuelle. |
| **Documents & sources** | `sources[]` (`type`, `fichier` / `reference`, `page`, `date_source`, `autorite_source`, `statut_validation`) | Garantit R6 sans inventer de date ou de page (`"non précisée"` si absente). |
| **Preuves littérales** | `interactions[]` (`id`, `niveau_source`, `niveau_effectif`, `passage`, `preuve`, `autorite_source`, `statut_revision`) | Applique R1, R2, R3 et R4 avec citation littérale exacte. |
| **Conflits & garde-fous** | `conflits[]` (`paire`, `niveaux_distincts`, `sources_concernees`, `regle_appliquee`), `avertissements[]` | Conserve les divergences entre sources/contextes de dose sans fusion silencieuse. |
| **Résultat final** | `reponse_resume` | Synthèse factuelle prête pour le LLM (`pipeline_securite_llm.py`) et l'interface Streamlit (`interface_web.py`). |

---

## 2. Exemples réels exécutés sur le graphe

### Exemple 1 — Chaîne à 2 sauts sur la nomenclature MIPH (`T1_Q28_CLASSIFICATION_2HOPS`)

* **Question :** *« En suivant les relations du graphe, quelle DCI est associée à COZZAR, puis quel code ATC et quelle classe thérapeutique sont reliés à cette DCI ? »*
* **Mode :** `confirmed_only`
* **Type de requête & profondeur :** `classification` — **2 sauts (`nb_hops = 2`)**
* **Statut & décision :** `ok` — **Autorisé (fait confirmé)** (`statut_validation = valide_nomenclature`)

#### Documents / sources mobilisés
| Type | Référence | Autorité | Date / version | Statut de validation |
|---|---|---|---|---|
| `nomenclature_miph` | `nomenclature MIPH août 2026, ligne Excel 589` | `officielle` | `août 2026` | `valide_nomenclature` |

#### Relations et étapes parcourues
1. **Étape 1 (`aPourDCI`) :** `prod:589 (COZZAR)` —[`aPourDCI`]→ `dci:losartan (losartan)`
   * *Source :* `nomenclature MIPH août 2026, ligne Excel 589` · *Date :* `août 2026` · *Validation :* `valide_nomenclature`
2. **Étape 2 (`aPourATC`) :** `dci:losartan (losartan)` —[`aPourATC`]→ `atc:c09ca01 (C09CA01)`
   * *Source :* `nomenclature MIPH août 2026, ligne Excel 589` · *Date :* `août 2026` · *Validation :* `valide_nomenclature`
3. **Étape 2 (`appartientAClasse`) :** `dci:losartan (losartan)` —[`appartientAClasse`]→ `classe:antihypertenseurs (Antihypertenseurs)`
   * *Source :* `nomenclature MIPH août 2026, ligne Excel 589` · *Date :* `août 2026` · *Validation :* `valide_nomenclature`

#### Conflits / avertissements
* Aucun conflit, aucun avertissement.

#### Résultat final
> `COZZAR -> DCI : losartan ; Code ATC : C09CA01 ; Classe : Antihypertenseurs.`

---

### Exemple 2 — Chaîne multi-sauts (4 sauts) via classe ATC, conflit de sources et statut `a_reviser` (`T6_INTERACTION_ATC_C09AA_ALDACTONE_COVERSYL`)

* **Question :** *« Peut-on associer ALDACTONE et COVERSYL ? »*
* **Mode :** `audit_candidates`
* **Type de requête & profondeur :** `interaction_paire` — **4 sauts (`nb_hops = 4`)**
* **Statut & décision :** `conflit_sources` — **Conflit conservé — revue humaine requise (R3/R8)** (`a_reviser, valide_nomenclature`)

#### Documents / sources mobilisés
| Type | Fichier / référence | Page | Autorité | Date / version | Statut de validation |
|---|---|---|---|---|---|
| `nomenclature_miph` | `nomenclature MIPH août 2026, ligne Excel 675` (ALDACTONE) | — | `officielle` | `août 2026` | `valide_nomenclature` |
| `nomenclature_miph` | `nomenclature MIPH août 2026, ligne Excel 561` (COVERSYL) | — | `officielle` | `août 2026` | `valide_nomenclature` |
| `RCP` | `data/corpus/spironolactone/spironolactone_RCP_ANSM.pdf` | p. 7 & p. 8 | `officielle` | `12/01/2026` | `a_reviser` |
| `Notice` | `data/corpus/spironolactone/spironolactone_Notice_ANSM.pdf` | p. 4 | `officielle` | `12/01/2026` | `a_reviser` |
| `Document secondaire (DwaDZ)` | `data/corpus/perindopril/coversyl/source interaction.pdf` | p. 4 | `officielle` | `non précisée` | `a_reviser` |
| `Document secondaire (DwaDZ)` | `data/corpus/perindopril/perindopril/generique.pdf` | p. 4 | `officielle` | `non précisée` | `a_reviser` |
| `Document secondaire (DwaDZ)` | `data/corpus/perindopril/perindopril/interaction.pdf` | p. 4 | `officielle` | `non précisée` | `a_reviser` |
| `Document secondaire (DwaDZ)` | `data/corpus/perindopril/perindosyl/iteraction-source.pdf` | p. 4 | `officielle` | `non précisée` | `a_reviser` |
| `Document secondaire (DwaDZ)` | `data/corpus/perindopril/coversyl/source-generique-.pdf` | p. 4 | `secondaire` | `non précisée` | `a_reviser` |

#### Relations et étapes parcourues
1. **Étape 1 (`aPourDCI`) :** `prod:675 (ALDACTONE)` —[`aPourDCI`]→ `dci:spironolactone (spironolactone)`
   * *Source :* `nomenclature MIPH août 2026, ligne Excel 675` · *Date :* `août 2026` · *Validation :* `valide_nomenclature`
2. **Étape 2 — voie directe (`INTERAGIT_AVEC`) :** `dci:perindopril (périndopril)` —[`INTERAGIT_AVEC`]→ `dci:spironolactone (spironolactone)` [`précaution d'emploi`]
   * *Sources :* 5 fiches `perindopril` (p. 4, `date_source = non précisée`, `statut_validation = a_reviser`)
3. **Étape 2 — voie classe ATC (`INTERAGIT_AVEC_CLASSE_ATC`) :** `dci:spironolactone (spironolactone)` —[`INTERAGIT_AVEC_CLASSE_ATC`]→ `atc_prefix:C09AA` :
   * `association déconseillée` (`spironolactone_RCP_ANSM.pdf` p. 7, *Date :* `12/01/2026`, *Validation :* `a_reviser`)
   * `précaution d'emploi` (`spironolactone_RCP_ANSM.pdf` p. 8, *Date :* `12/01/2026`, *Validation :* `a_reviser`)
   * `non précisé (mentionnée sans libellé explicite)` (`spironolactone_Notice_ANSM.pdf` p. 4, *Date :* `12/01/2026`, *Validation :* `a_reviser`)
4. **Étape 3 (`aPourATC`) :** `dci:perindopril (périndopril)` —[`aPourATC`]→ `atc:c09aa04 (C09AA04 ∈ C09AA*)`
   * *Source :* `nomenclature MIPH août 2026, ligne Excel 561` · *Date :* `août 2026` · *Validation :* `valide_nomenclature`
5. **Étape 4 (`aPourDCI_inverse`) :** `dci:perindopril (périndopril)` —[`aPourDCI_inverse`]→ `prod:561 (COVERSYL)`
   * *Source :* `nomenclature MIPH août 2026, ligne Excel 561` · *Date :* `août 2026` · *Validation :* `valide_nomenclature`

#### Extraits de preuves littérales (R1, R2, R3, R4)
* `personne-0709` (`association déconseillée`, libellé source : *« Association déconseillée sauf en cas d’hypokaliémie. »*, RCP ANSM p. 7, `12/01/2026`, `a_reviser`) :
  > « + Antagonistes des récepteurs de l’angiotensine II, inhibiteurs de l’enzyme de conversion (sauf pour la »
* `personne-0713` (`précaution d'emploi`, libellé source : *« Associations faisant l'objet de précautions d’emploi »*, RCP ANSM p. 8, `12/01/2026`, `a_reviser`) :
  > « + Inhibiteurs de l’enzyme de conversion (avec la spironolactone à la posologie de 12,5 à 50 mg par jour, »
* `personne-0695` (`non précisé (mentionnée sans libellé explicite)`, libellé source absent, Notice ANSM p. 4, `12/01/2026`, `a_reviser`) :
  > « · médicaments destinés à baisser la tension artérielle (les inhibiteurs de l’enzyme de conversion et les »
* `personne-0575` (`précaution d'emploi`, `coversyl/source interaction.pdf` p. 4, `non précisée`, `a_reviser`) :
  > « SPIRONOLACTONE »

#### Conflits & avertissements
* **Conflit détecté (`spironolactone ↔ périndopril`) :** 3 niveaux distincts conservés sans fusion (`association déconseillée`, `non précisé (mentionnée sans libellé explicite)`, `précaution d'emploi`) sur 8 sources (`officielle`, `secondaire`) — différence liée au contexte posologique (insuffisance cardiaque 12,5–50 mg/j + faibles doses d'IEC vs règle générale) et au niveau non explicité dans la notice (R4).
* **Avertissements :**
  * R8 : les relations affichées proviennent de `interactions_tous.csv` avec statut `a_reviser` (`audit_candidates`) et doivent être validées humainement avant intégration définitive.
  * Appariement via classe ATC : vérifier les conditions de posologie et d'indication dans le passage.
  * R6 : certaines sources ne comportent pas de date de version explicite dans le CSV ; aucune valeur n'a été inventée.

#### Résultat final
> `Interaction entre spironolactone et périndopril : association déconseillée [officielle, spironolactone_RCP_ANSM.pdf p.7] ; précaution d'emploi [officielle, source interaction.pdf p.4] ; précaution d'emploi [officielle, generique.pdf p.4] ; précaution d'emploi [officielle, interaction.pdf p.4] ; précaution d'emploi [officielle, iteraction-source.pdf p.4] ; précaution d'emploi [officielle, spironolactone_RCP_ANSM.pdf p.8] ; non précisé (mentionnée sans libellé explicite) [officielle, spironolactone_Notice_ANSM.pdf p.4] ; précaution d'emploi [secondaire, source-generique-.pdf p.4].`

---

### Exemple 3 — Abstention de sécurité R5 sur substance absente du graphe (`T7_Q27_ABSTENTION_COZZAR_SACUBITRIL`)

* **Question :** *« Le graphe actuel contient-il une interaction entre COZZAR et sacubitril ? »*
* **Mode :** `audit_candidates`
* **Type de requête & profondeur :** `interaction_paire` — **1 saut (`nb_hops = 1`)** puis arrêt
* **Statut & décision :** `preuve_insuffisante` — **Abstention R5 (preuve insuffisante)** (`valide_nomenclature` pour l'entité résolue ; aucune relation clinique)

*(Complément : le même mécanisme d'abstention s'applique en mode `confirmed_only` sous la règle R8 dans `T8_R8_BLOCAGE_NON_VALIDE_CONFIRMED_ONLY`, où les 2 DCI sont résolues mais toutes les arêtes `a_reviser` sont bloquées.)*

#### Documents / sources mobilisés
| Type | Référence | Autorité | Date / version | Statut de validation |
|---|---|---|---|---|
| `nomenclature_miph` | `nomenclature MIPH août 2026, ligne Excel 589` (COZZAR) | `officielle` | `août 2026` | `valide_nomenclature` |

#### Relations et étapes parcourues
1. **Étape 1 (`aPourDCI`) :** `prod:589 (COZZAR)` —[`aPourDCI`]→ `dci:losartan (losartan)`
   * *Source :* `nomenclature MIPH août 2026, ligne Excel 589` · *Date :* `août 2026` · *Validation :* `valide_nomenclature`
2. **Arrêt de la chaîne :** la substance `sacubitril` n'appartient pas aux 40 DCI du graphe Pharmeazor. Le moteur refuse de transposer la contre-indication connue des IEC (`C09AA`) + sacubitril vers un ARA II (`C09CA`, losartan) et n'invente aucune arête.

#### Conflits / avertissements
* **Avertissement (R5) :** `R5 : l'entité « sacubitril » est absente du graphe des 40 DCI ; aucune interaction ne peut être établie ou écartée.`

#### Résultat final
> `Preuve insuffisante : « sacubitril » est absent du graphe des 40 DCI. Le système n'invente ni ne transpose d'interaction.`
