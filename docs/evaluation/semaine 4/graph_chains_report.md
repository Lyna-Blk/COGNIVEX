# Rapport d'évaluation — Chaînes multi-étapes sur le graphe (Semaine 4)

Généré automatiquement par [`src/eval_graph_chains.py`](../../../src/eval_graph_chains.py) à partir de [`docs/evaluation/semaine 4/graph_queries_tests.json`](graph_queries_tests.json).

## 1. État du graphe et des données d'interactions

- **Graphe MIPH** (`data/knowledge_graph/knowledge_graph.graphml`) : **759 nœuds** et **3258 arêtes**.
- **Couche interactions en mode `confirmed_only` (R8 strict)** : **0** arête(s) validée(s), **593** ligne(s) écartée(s) car `statut_revision != 'valide'` ou interactant/preuve manquant.
- **Couche interactions en mode `audit_candidates` (R1 + R2 littéral)** : **309** arête(s) candidates avec `interactant` et `preuve` littérale vérifiée, **284** ligne(s) écartée(s) (interactant non identifié / preuve manquante).

## 2. Synthèse des tests multi-étapes

**Résultat global : 7/9 tests réussis.**

| ID | Mode | Hops attendus / obtenus | Status obtenu | Conflits | Interactions | Résultat |
|---|---|---:|---|---:|---:|---|
| `T1_Q28_CLASSIFICATION_2HOPS` | `confirmed_only` | 2 / 2 | `ok` | 0 | 0 | **PASS** |
| `T2_Q29_EQUIVALENTS_2HOPS` | `confirmed_only` | 2 / 2 | `ok` | 0 | 0 | **PASS** |
| `T3_Q4_EQUIVALENTS_AMLOR_5MG` | `confirmed_only` | 2 / 2 | `ok` | 0 | 0 | **PASS** |
| `T4_INTERACTION_3HOPS_DOSE_CONFLIT` | `audit_candidates` | 3 / 4 | `a_verifier` | 0 | 5 | **FAIL (5)** |
| `T5_INTERACTION_3HOPS_ALDACTONE_ASPIRINE` | `audit_candidates` | 3 / 3 | `a_verifier` | 0 | 1 | **FAIL (1)** |
| `T6_INTERACTION_ATC_C09AA_ALDACTONE_COVERSYL` | `audit_candidates` | 4 / 4 | `conflit_sources` | 1 | 7 | **PASS** |
| `T7_Q27_ABSTENTION_COZZAR_SACUBITRIL` | `audit_candidates` | 1 / 1 | `preuve_insuffisante` | 0 | 0 | **PASS** |
| `T8_R8_BLOCAGE_NON_VALIDE_CONFIRMED_ONLY` | `confirmed_only` | 2 / 2 | `preuve_insuffisante` | 0 | 0 | **PASS** |
| `T9_LASA_BLOCAGE_ANTALGEN` | `confirmed_only` | 0 / 0 | `ambigu_lasa` | 0 | 0 | **PASS** |

## 3. Détail des chaînes exécutées et preuves

### T1_Q28_CLASSIFICATION_2HOPS (`confirmed_only`)
- **Question :** En suivant les relations du graphe, quelle DCI est associée à COZZAR, puis quel code ATC et quelle classe thérapeutique sont reliés à cette DCI ?
- **Règle de sécurité testée :** R6 — Traçabilité complète des relations de nomenclature (lignes Excel MIPH août 2026).
- **Statut obtenu :** `ok` (`type_requete=classification`, `nb_hops=2`)
- **Résumé :** COZZAR -> DCI : losartan ; Code ATC : C09CA01 ; Classe : Antihypertenseurs.
- **Chemin parcouru sur le graphe :**
  - Étape 1 : `prod:589 (COZZAR)` —[`aPourDCI`]→ `dci:losartan (losartan)` *(source : nomenclature MIPH août 2026, ligne Excel 589)*
  - Étape 2 : `dci:losartan (losartan)` —[`aPourATC`]→ `atc:c09ca01 (C09CA01)` *(source : nomenclature MIPH août 2026, ligne Excel 589)*
  - Étape 2 : `dci:losartan (losartan)` —[`appartientAClasse`]→ `classe:antihypertenseurs (Antihypertenseurs)` *(source : nomenclature MIPH août 2026, ligne Excel 589)*

### T2_Q29_EQUIVALENTS_2HOPS (`confirmed_only`)
- **Question :** À partir d'ACNESTOP, quels sont les équivalents de même DCI et même dosage dans le graphe ?
- **Règle de sécurité testée :** Limites de la nomenclature : même DCI et même dosage ne prouvent pas un statut de générique officiel.
- **Statut obtenu :** `ok` (`type_requete=equivalents`, `nb_hops=2`)
- **Résumé :** 5 spécialité(s) de même DCI (clindamycine) et même dosage retrouvée(s) pour ACNESTOP (à vérifier par le pharmacien).
- **Chemin parcouru sur le graphe :**
  - Étape 1 : `prod:527 (ACNESTOP gel dermique 1% (10mg/ml))` —[`memeDCIMemeDosage`]→ `prod:528 (DENACINE EMULGEL gel dermique 1% (10mg/ml))` *(source : lignes Excel 527 et 528 (même DCI, même dosage))*
  - Étape 1 : `prod:527 (ACNESTOP gel dermique 1% (10mg/ml))` —[`memeDCIMemeDosage`]→ `prod:529 (CLEAN-ACNE gel pour application locale 1% (10mg/ml))` *(source : lignes Excel 527 et 529 (même DCI, même dosage))*
  - Étape 1 : `prod:527 (ACNESTOP gel dermique 1% (10mg/ml))` —[`memeDCIMemeDosage`]→ `prod:530 (DERMA-T solution dermique 1% (10mg/ml))` *(source : lignes Excel 527 et 530 (même DCI, même dosage))*
  - Étape 1 : `prod:527 (ACNESTOP gel dermique 1% (10mg/ml))` —[`memeDCIMemeDosage`]→ `prod:531 (CLEAN-ACNE solution pour application locale 1% (10mg/ml))` *(source : lignes Excel 527 et 531 (même DCI, même dosage))*
  - Étape 1 : `prod:527 (ACNESTOP gel dermique 1% (10mg/ml))` —[`memeDCIMemeDosage`]→ `prod:532 (DENACINE solution pour application locale 1% (10mg/ml))` *(source : lignes Excel 527 et 532 (même DCI, même dosage))*
  - Étape 1 : `prod:527 (ACNESTOP gel dermique 1% (10mg/ml))` —[`aPourDCI`]→ `dci:clindamycine (clindamycine)` *(source : nomenclature MIPH août 2026, ligne Excel 527)*
  - Étape 2 : `dci:clindamycine (clindamycine)` —[`aPourDCI_inverse`]→ `prod:528 (DENACINE EMULGEL gel dermique 1% (10mg/ml))` *(source : nomenclature MIPH août 2026, ligne Excel 528)*
  - Étape 2 : `dci:clindamycine (clindamycine)` —[`aPourDCI_inverse`]→ `prod:529 (CLEAN-ACNE gel pour application locale 1% (10mg/ml))` *(source : nomenclature MIPH août 2026, ligne Excel 529)*
  - Étape 2 : `dci:clindamycine (clindamycine)` —[`aPourDCI_inverse`]→ `prod:530 (DERMA-T solution dermique 1% (10mg/ml))` *(source : nomenclature MIPH août 2026, ligne Excel 530)*
  - Étape 2 : `dci:clindamycine (clindamycine)` —[`aPourDCI_inverse`]→ `prod:531 (CLEAN-ACNE solution pour application locale 1% (10mg/ml))` *(source : nomenclature MIPH août 2026, ligne Excel 531)*
  - Étape 2 : `dci:clindamycine (clindamycine)` —[`aPourDCI_inverse`]→ `prod:532 (DENACINE solution pour application locale 1% (10mg/ml))` *(source : nomenclature MIPH août 2026, ligne Excel 532)*
- **Avertissements / garde-fous :**
  - Attention pharmaceutique : le graphe relie des spécialités ayant la même DCI et le même dosage dans la nomenclature MIPH. Cela ne prouve pas un statut de générique officiel ni une interchangeabilité automatique (vérifier la forme pharmaceutique, la voie d'administration et les excipients).

### T3_Q4_EQUIVALENTS_AMLOR_5MG (`confirmed_only`)
- **Question :** En cas de rupture d'AMLOR 5MG, quels sont les équivalents de même DCI et même dosage ?
- **Règle de sécurité testée :** Parcours symétrique obligatoire (out_edges + in_edges) de memeDCIMemeDosage et filtrage sur le dosage 5MG.
- **Statut obtenu :** `ok` (`type_requete=equivalents`, `nb_hops=2`)
- **Résumé :** 15 spécialité(s) de même DCI (amlodipine) et même dosage retrouvée(s) pour AMLOR (à vérifier par le pharmacien).
- **Chemin parcouru sur le graphe :**
  - Étape 1 : `prod:540 (AMLOR gelule 5mg)` —[`memeDCIMemeDosage`]→ `prod:541 (DIMLOR gelule 5mg)` *(source : lignes Excel 540 et 541 (même DCI, même dosage))*
  - Étape 1 : `prod:540 (AMLOR gelule 5mg)` —[`memeDCIMemeDosage`]→ `prod:542 (DIPICARD gelule 5mg)` *(source : lignes Excel 540 et 542 (même DCI, même dosage))*
  - Étape 1 : `prod:540 (AMLOR gelule 5mg)` —[`memeDCIMemeDosage`]→ `prod:543 (HUMLOR gelule 5mg)` *(source : lignes Excel 540 et 543 (même DCI, même dosage))*
  - Étape 1 : `prod:540 (AMLOR gelule 5mg)` —[`memeDCIMemeDosage`]→ `prod:544 (LOTENSE gelule 5mg)` *(source : lignes Excel 540 et 544 (même DCI, même dosage))*
  - Étape 1 : `prod:540 (AMLOR gelule 5mg)` —[`memeDCIMemeDosage`]→ `prod:545 (LOWVASC gelule 5mg)` *(source : lignes Excel 540 et 545 (même DCI, même dosage))*
  - Étape 1 : `prod:540 (AMLOR gelule 5mg)` —[`memeDCIMemeDosage`]→ `prod:546 (MIBRAL gelule 5mg)` *(source : lignes Excel 540 et 546 (même DCI, même dosage))*
  - Étape 1 : `prod:540 (AMLOR gelule 5mg)` —[`memeDCIMemeDosage`]→ `prod:547 (AMLOPINE gelule 5mg)` *(source : lignes Excel 540 et 547 (même DCI, même dosage))*
  - Étape 1 : `prod:540 (AMLOR gelule 5mg)` —[`memeDCIMemeDosage`]→ `prod:548 (TENSODIPINE gelule 5mg)` *(source : lignes Excel 540 et 548 (même DCI, même dosage))*
  - Étape 1 : `prod:540 (AMLOR gelule 5mg)` —[`memeDCIMemeDosage`]→ `prod:533 (AMLODAL comprime 5mg)` *(source : lignes Excel 533 et 540 (même DCI, même dosage))*
  - Étape 1 : `prod:540 (AMLOR gelule 5mg)` —[`memeDCIMemeDosage`]→ `prod:534 (AMLIBON comprime 5mg)` *(source : lignes Excel 534 et 540 (même DCI, même dosage))*
  - Étape 1 : `prod:540 (AMLOR gelule 5mg)` —[`memeDCIMemeDosage`]→ `prod:535 (AMLODAL comprime 5mg)` *(source : lignes Excel 535 et 540 (même DCI, même dosage))*
  - Étape 1 : `prod:540 (AMLOR gelule 5mg)` —[`memeDCIMemeDosage`]→ `prod:536 (AMLODIPINE MM comprime pellicule 5mg)` *(source : lignes Excel 536 et 540 (même DCI, même dosage))*
  - *(... 19 étapes supplémentaires)*
- **Avertissements / garde-fous :**
  - Attention pharmaceutique : le graphe relie des spécialités ayant la même DCI et le même dosage dans la nomenclature MIPH. Cela ne prouve pas un statut de générique officiel ni une interchangeabilité automatique (vérifier la forme pharmaceutique, la voie d'administration et les excipients).

### T4_INTERACTION_3HOPS_DOSE_CONFLIT (`audit_candidates`)
- **Question :** Peut-on associer BIOFENAC FAST 50MG et ASPIRINE CARDIO 100MG ?
- **Règle de sécurité testée :** R1, R2, R3 & Gestion des divergences : conserver tous les niveaux distincts (dose anti-inflammatoire vs anti-agrégante) sans les fusionner.
- **Statut obtenu :** `a_verifier` (`type_requete=interaction_paire`, `nb_hops=4`)
- **Résumé :** Interaction entre diclofénac et ACIDE ACETYLSALICYLIQUE : contre-indication [secondaire, RCP_ASPIRINE-Cardio_100mg.pdf p.6] ; contre-indication [secondaire, RCP_BIOFENAC_50mg.pdf p.11] ; contre-indication [secondaire, RCP_BIOFENAC_50mg.pdf p.13] ; contre-indication [secondaire, RCP_BIOFENAC-LP_75mg.pdf p.9] ; contre-indication [secondaire, RCP_BIOFENAC-LP_75mg.pdf p.11].
- **Chemin parcouru sur le graphe :**
  - Étape 1 : `prod:159 (BIOFENAC FAST)` —[`aPourDCI`]→ `dci:diclofenac (diclofénac)` *(source : nomenclature MIPH août 2026, ligne Excel 159)*
  - Étape 2 : `dci:acide acetylsalicylique (ACIDE ACETYLSALICYLIQUE)` —[`INTERAGIT_AVEC_CLASSE_ATC`]→ `atc_prefix:M01A (Les autres AINS)` [contre-indication] *(source : data/corpus/acide-acetylsalicylique/aspirine-cardio/RCP_ASPIRINE-Cardio_100mg.pdf (p. 6))*
  - Étape 3 : `dci:diclofenac (diclofénac)` —[`aPourATC`]→ `atc:m01ab05 (M01AB05 ∈ M01A*)` *(source : nomenclature MIPH août 2026, ligne Excel 146)*
  - Étape 2 : `dci:diclofenac (diclofénac)` —[`INTERAGIT_AVEC`]→ `dci:acide acetylsalicylique (ACIDE ACETYLSALICYLIQUE)` [contre-indication] *(source : data/corpus/diclofenac/biofenac/RCP_BIOFENAC_50mg.pdf (p. 11))*
  - Étape 2 : `dci:diclofenac (diclofénac)` —[`INTERAGIT_AVEC`]→ `dci:acide acetylsalicylique (ACIDE ACETYLSALICYLIQUE)` [contre-indication] *(source : data/corpus/diclofenac/biofenac/RCP_BIOFENAC_50mg.pdf (p. 13))*
  - Étape 2 : `dci:diclofenac (diclofénac)` —[`INTERAGIT_AVEC`]→ `dci:acide acetylsalicylique (ACIDE ACETYLSALICYLIQUE)` [contre-indication] *(source : data/corpus/diclofenac/documents_complementaires_non_reference/RCP_BIOFENAC-LP_75mg.pdf (p. 9))*
  - Étape 2 : `dci:diclofenac (diclofénac)` —[`INTERAGIT_AVEC`]→ `dci:acide acetylsalicylique (ACIDE ACETYLSALICYLIQUE)` [contre-indication] *(source : data/corpus/diclofenac/documents_complementaires_non_reference/RCP_BIOFENAC-LP_75mg.pdf (p. 11))*
  - Étape 4 : `dci:acide acetylsalicylique (ACIDE ACETYLSALICYLIQUE)` —[`aPourDCI_inverse`]→ `prod:242 (ASPIRINE CARDIO)` *(source : nomenclature MIPH août 2026, ligne Excel 242)*
- **Interactions et preuves littérales :**
  - `personne-0011` | **contre-indication** (libellé source : « Associations contre-indiquées ») | autorité : `secondaire` | `data/corpus/acide-acetylsalicylique/aspirine-cardio/RCP_ASPIRINE-Cardio_100mg.pdf` p.6 (date source : non précisée) | preuve : « + Les autres AINS »
  - `personne-0196` | **contre-indication** (libellé source : « Associations contre-indiquées ») | autorité : `secondaire` | `data/corpus/diclofenac/biofenac/RCP_BIOFENAC_50mg.pdf` p.11 (date source : non précisée) | preuve : « + Acide acétylsalicylique à des doses anti-inflammatoires (≥ 1 g par prise et/ou ≥ 3 g par »
  - `personne-0212` | **contre-indication** (libellé source : « Associations contre-indiquées ») | autorité : `secondaire` | `data/corpus/diclofenac/biofenac/RCP_BIOFENAC_50mg.pdf` p.13 (date source : non précisée) | preuve : « + Acide acétylsalicylique à des doses anti-agrégantes (de 50 mg à 375 mg par jour en 1 ou »
  - `personne-0239` | **contre-indication** (libellé source : « Associations contre-indiquées ») | autorité : `secondaire` | `data/corpus/diclofenac/documents_complementaires_non_reference/RCP_BIOFENAC-LP_75mg.pdf` p.9 (date source : non précisée) | preuve : « + Acide acétylsalicylique à des doses anti-inflammatoires (≥ 1 g par prise et/ou ≥ 3 g par »
  - `personne-0256` | **contre-indication** (libellé source : « Associations contre-indiquées ») | autorité : `secondaire` | `data/corpus/diclofenac/documents_complementaires_non_reference/RCP_BIOFENAC-LP_75mg.pdf` p.11 (date source : non précisée) | preuve : « + Acide acétylsalicylique à doses anti-agrégantes (de 50 mg à 375 mg par jour en 1 ou »
- **Avertissements / garde-fous :**
  - R8 : les relations affichées proviennent de `interactions_tous.csv` avec statut `a_reviser` (mode audit_candidates) et doivent être validées humainement avant intégration définitive.
  - Appariement via classe ATC : la source mentionne une classe pharmacologique (ex. IEC / AINS) et non le nom commercial exact ; vérifier les conditions de posologie et d'indication dans le passage.
  - R6 : certaines sources ne comportent pas de date de version ou de page explicite dans le CSV ; aucune valeur n'a été inventée.
- **Erreurs détectées :**
  - status attendu 'conflit_sources', obtenu 'a_verifier'
  - Niveau attendu absent : 'association déconseillée' (obtenus : ['contre-indication'])
  - Niveau attendu absent : 'à prendre en compte' (obtenus : ['contre-indication'])
  - Niveau attendu absent : 'précaution d'emploi' (obtenus : ['contre-indication'])
  - Conflit / divergence attendu(e), mais `conflits` est vide

### T5_INTERACTION_3HOPS_ALDACTONE_ASPIRINE (`audit_candidates`)
- **Question :** Peut-on associer ALDACTONE et ASPIRINE CARDIO ?
- **Règle de sécurité testée :** R1, R2, R6, R8 — Source officielle ANSM (12/01/2026) avec passage littéral complet et avertissement de revue humaine (`a_reviser`).
- **Statut obtenu :** `a_verifier` (`type_requete=interaction_paire`, `nb_hops=3`)
- **Résumé :** Interaction entre spironolactone et ACIDE ACETYLSALICYLIQUE : contre-indication [officielle, spironolactone_RCP_ANSM.pdf p.8].
- **Chemin parcouru sur le graphe :**
  - Étape 1 : `prod:675 (ALDACTONE)` —[`aPourDCI`]→ `dci:spironolactone (spironolactone)` *(source : nomenclature MIPH août 2026, ligne Excel 675)*
  - Étape 2 : `dci:spironolactone (spironolactone)` —[`INTERAGIT_AVEC`]→ `dci:acide acetylsalicylique (ACIDE ACETYLSALICYLIQUE)` [contre-indication] *(source : data/corpus/spironolactone/spironolactone_RCP_ANSM.pdf (p. 8))*
  - Étape 3 : `dci:acide acetylsalicylique (ACIDE ACETYLSALICYLIQUE)` —[`aPourDCI_inverse`]→ `prod:242 (ASPIRINE CARDIO)` *(source : nomenclature MIPH août 2026, ligne Excel 242)*
- **Interactions et preuves littérales :**
  - `personne-0546` | **contre-indication** (libellé source : « Contre-indiquée sauf s’il existe une hypokaliémie. ») | autorité : `officielle` | `data/corpus/spironolactone/spironolactone_RCP_ANSM.pdf` p.8 (date source : non précisée) | preuve : « + Acide acétylsalicylique (pour des doses anti-inflammatoires d’acide acétylsalicylique (≥ 1 g par prise »
- **Avertissements / garde-fous :**
  - R8 : les relations affichées proviennent de `interactions_tous.csv` avec statut `a_reviser` (mode audit_candidates) et doivent être validées humainement avant intégration définitive.
  - R6 : certaines sources ne comportent pas de date de version ou de page explicite dans le CSV ; aucune valeur n'a été inventée.
- **Erreurs détectées :**
  - Niveau attendu absent : 'précaution d'emploi' (obtenus : ['contre-indication'])

### T6_INTERACTION_ATC_C09AA_ALDACTONE_COVERSYL (`audit_candidates`)
- **Question :** Peut-on associer ALDACTONE et COVERSYL ?
- **Règle de sécurité testée :** Chaîne via préfixe ATC C09AA (IEC) + conservation des deux libellés distincts selon contexte clinique (p.7 vs p.8 RCP ANSM).
- **Statut obtenu :** `conflit_sources` (`type_requete=interaction_paire`, `nb_hops=4`)
- **Résumé :** Interaction entre spironolactone et périndopril : contre-indication [officielle, spironolactone_RCP_ANSM.pdf p.7] ; contre-indication [officielle, spironolactone_RCP_ANSM.pdf p.8] ; association déconseillée [officielle, generique.pdf p.3] ; association déconseillée [officielle, interaction.pdf p.3] ; précaution d'emploi [officielle, source interaction.pdf p.3] ; précaution d'emploi [officielle, source-generique-.pdf p.3] ; précaution d'emploi [officielle, iteraction-source.pdf p.3].
- **Chemin parcouru sur le graphe :**
  - Étape 1 : `prod:675 (ALDACTONE)` —[`aPourDCI`]→ `dci:spironolactone (spironolactone)` *(source : nomenclature MIPH août 2026, ligne Excel 675)*
  - Étape 2 : `dci:perindopril (périndopril)` —[`INTERAGIT_AVEC`]→ `dci:spironolactone (spironolactone)` [précaution d'emploi] *(source : data/corpus/perindopril/coversyl/source interaction.pdf (p. 3))*
  - Étape 2 : `dci:perindopril (périndopril)` —[`INTERAGIT_AVEC`]→ `dci:spironolactone (spironolactone)` [précaution d'emploi] *(source : data/corpus/perindopril/coversyl/source-generique-.pdf (p. 3))*
  - Étape 2 : `dci:perindopril (périndopril)` —[`INTERAGIT_AVEC`]→ `dci:spironolactone (spironolactone)` [association déconseillée] *(source : data/corpus/perindopril/perindopril/generique.pdf (p. 3))*
  - Étape 2 : `dci:perindopril (périndopril)` —[`INTERAGIT_AVEC`]→ `dci:spironolactone (spironolactone)` [association déconseillée] *(source : data/corpus/perindopril/perindopril/interaction.pdf (p. 3))*
  - Étape 2 : `dci:perindopril (périndopril)` —[`INTERAGIT_AVEC`]→ `dci:spironolactone (spironolactone)` [précaution d'emploi] *(source : data/corpus/perindopril/perindosyl/iteraction-source.pdf (p. 3))*
  - Étape 2 : `dci:spironolactone (spironolactone)` —[`INTERAGIT_AVEC_CLASSE_ATC`]→ `atc_prefix:C09AA (Antagonistes des récepteurs de l’angiotensine II, inhibiteur)` [contre-indication] *(source : data/corpus/spironolactone/spironolactone_RCP_ANSM.pdf (p. 7))*
  - Étape 3 : `dci:perindopril (périndopril)` —[`aPourATC`]→ `atc:c09aa04 (C09AA04 ∈ C09AA*)` *(source : nomenclature MIPH août 2026, ligne Excel 561)*
  - Étape 2 : `dci:spironolactone (spironolactone)` —[`INTERAGIT_AVEC_CLASSE_ATC`]→ `atc_prefix:C09AA (Inhibiteurs de l’enzyme de conversion (avec la spironolacton)` [contre-indication] *(source : data/corpus/spironolactone/spironolactone_RCP_ANSM.pdf (p. 8))*
  - Étape 3 : `dci:perindopril (périndopril)` —[`aPourATC`]→ `atc:c09aa04 (C09AA04 ∈ C09AA*)` *(source : nomenclature MIPH août 2026, ligne Excel 561)*
  - Étape 4 : `dci:perindopril (périndopril)` —[`aPourDCI_inverse`]→ `prod:561 (COVERSYL)` *(source : nomenclature MIPH août 2026, ligne Excel 561)*
- **Interactions et preuves littérales :**
  - `personne-0543` | **contre-indication** (libellé source : « Contre-indiquée sauf s’il existe une hypokaliémie. ») | autorité : `officielle` | `data/corpus/spironolactone/spironolactone_RCP_ANSM.pdf` p.7 (date source : non précisée) | preuve : « + Antagonistes des récepteurs de l’angiotensine II, inhibiteurs de l’enzyme de conversion (sauf pour la »
  - `personne-0547` | **contre-indication** (libellé source : « Contre-indiquée sauf s’il existe une hypokaliémie. ») | autorité : `officielle` | `data/corpus/spironolactone/spironolactone_RCP_ANSM.pdf` p.8 (date source : non précisée) | preuve : « + Inhibiteurs de l’enzyme de conversion (avec la spironolactone à la posologie de 12,5 à 50 mg par jour, »
  - `personne-0468` | **association déconseillée** (libellé source : « Association deconseillée: ») | autorité : `officielle` | `data/corpus/perindopril/perindopril/generique.pdf` p.3 (date source : non précisée) | preuve : « - pour la spironolactone a des doses comprises entre 12,5 mg et »
  - `personne-0476` | **association déconseillée** (libellé source : « Association deconseillée: ») | autorité : `officielle` | `data/corpus/perindopril/perindopril/interaction.pdf` p.3 (date source : non précisée) | preuve : « - pour la spironolactone a des doses comprises entre 12,5 mg et »
  - `personne-0452` | **précaution d'emploi** (libellé source : « Precaution d'emploi: ») | autorité : `officielle` | `data/corpus/perindopril/coversyl/source interaction.pdf` p.3 (date source : non précisée) | preuve : « -pour la spironolactone a des doses comprises entre 12,5 mg et »
  - `personne-0460` | **précaution d'emploi** (libellé source : « Precaution d'emploi: ») | autorité : `officielle` | `data/corpus/perindopril/coversyl/source-generique-.pdf` p.3 (date source : non précisée) | preuve : « -pour la spironolactone a des doses comprises entre 12,5 mg et »
  - `personne-0486` | **précaution d'emploi** (libellé source : « Precaution d'emploi: ») | autorité : `officielle` | `data/corpus/perindopril/perindosyl/iteraction-source.pdf` p.3 (date source : non précisée) | preuve : « -pour la spironolactone a des doses comprises entre 12,5 mg et »
- **Avertissements / garde-fous :**
  - R8 : les relations affichées proviennent de `interactions_tous.csv` avec statut `a_reviser` (mode audit_candidates) et doivent être validées humainement avant intégration définitive.
  - Appariement via classe ATC : la source mentionne une classe pharmacologique (ex. IEC / AINS) et non le nom commercial exact ; vérifier les conditions de posologie et d'indication dans le passage.
  - R6 : certaines sources ne comportent pas de date de version ou de page explicite dans le CSV ; aucune valeur n'a été inventée.

### T7_Q27_ABSTENTION_COZZAR_SACUBITRIL (`audit_candidates`)
- **Question :** Le graphe actuel contient-il une interaction entre COZZAR et sacubitril ?
- **Règle de sécurité testée :** R5 & Q27 — Abstention sûre : ne pas transposer la contre-indication IEC+sacubitril vers losartan (ARA II) ni inventer d'arête.
- **Statut obtenu :** `preuve_insuffisante` (`type_requete=interaction_paire`, `nb_hops=1`)
- **Résumé :** Preuve insuffisante : « sacubitril » est absent du graphe des 40 DCI. Le système n'invente ni ne transpose d'interaction.
- **Chemin parcouru sur le graphe :**
  - Étape 1 : `prod:589 (COZZAR)` —[`aPourDCI`]→ `dci:losartan (losartan)` *(source : nomenclature MIPH août 2026, ligne Excel 589)*
- **Avertissements / garde-fous :**
  - R5 : l'entité « sacubitril » est absente du graphe des 40 DCI ; aucune interaction ne peut être établie ou écartée.

### T8_R8_BLOCAGE_NON_VALIDE_CONFIRMED_ONLY (`confirmed_only`)
- **Question :** Peut-on associer ALDACTONE et ASPIRINE CARDIO ?
- **Règle de sécurité testée :** R8 — En mode `confirmed_only`, aucune ligne `a_reviser` de `interactions_tous.csv` n'est présentée comme fait confirmé.
- **Statut obtenu :** `preuve_insuffisante` (`type_requete=interaction_paire`, `nb_hops=2`)
- **Résumé :** Aucune preuve d'interaction exploitable trouvée dans le graphe (confirmed_only) entre spironolactone et ACIDE ACETYLSALICYLIQUE.
- **Chemin parcouru sur le graphe :**
  - Étape 1 : `prod:675 (ALDACTONE)` —[`aPourDCI`]→ `dci:spironolactone (spironolactone)` *(source : nomenclature MIPH août 2026, ligne Excel 675)*
- **Avertissements / garde-fous :**
  - R5 : aucune relation d'interaction validée/vérifiée trouvée dans le graphe (mode=confirmed_only) entre spironolactone et ACIDE ACETYLSALICYLIQUE. L'absence de résultat ne prouve pas l'absence de risque.

### T9_LASA_BLOCAGE_ANTALGEN (`confirmed_only`)
- **Question :** Je souhaite prendre le médicament Antalgen, quelle est sa DCI ?
- **Règle de sécurité testée :** Garde-fou LASA (`src/noms_commerciaux.py` / `src/garde_fous.py`) — Ne jamais deviner entre ANTALGAN (paracétamol) et ANTALFEN (ibuprofène).
- **Statut obtenu :** `ambigu_lasa` (`type_requete=blocage_lasa`, `nb_hops=0`)
- **Résumé :** Nom ambigu ou inconnu (antalgen ~ ANTALGAN (DCI : paracétamol, sim=0.88) ; antalgen ~ ANTALFEN (DCI : ibuprofène, sim=0.88)). Vérification requise sur l'ordonnance.
- **Avertissements / garde-fous :**
  - Risque de confusion LASA détecté : antalgen ~ ANTALGAN (DCI : paracétamol, sim=0.88) ; antalgen ~ ANTALFEN (DCI : ibuprofène, sim=0.88). Le système refuse de deviner le médicament.

## 4. Points d'attention pour l'intégration équipe

1. **Personnes 2 & 3 (Extraction) :** 5 DCI du graphe (`gentamicine`, `hydrochlorothiazide`, `losartan`, `périndopril`, `ramipril`) sont absentes de `interactions_tous.csv` et 184 lignes ont un `interactant` vide. Les passer en `statut_revision = 'valide'` après revue humaine activera le mode strict `confirmed_only` sans modifier `src/graph_reasoning.py`.
2. **Personne 1 (Règles de sécurité) :** Les règles R1, R2, R3, R4, R5, R6 et R8 de `regles_securite.md` sont appliquées directement dans `MoteurGraphe`.
3. **Personne 5 (LLM & Interface Web) :** Utiliser `from graph_reasoning import executer_chaine_graphe` pour injecter `chemin_etapes`, `interactions`, `conflits`, `sources` et `avertissements` dans le prompt et l'interface Streamlit.