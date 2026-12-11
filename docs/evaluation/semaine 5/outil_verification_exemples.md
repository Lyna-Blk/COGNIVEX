# Outil de vérification autonome sur relations confirmées — Exemples d'exécution (Personne 5, Semaine 5)

Outil : [`src/verifier_interactions.py`](../../../src/verifier_interactions.py)  
Jeu de démonstration confirmé (5 lignes issues de `interactions_tous.csv` et contrôlées dans `validation_lot2.csv`, sans modifier `interactions_tous.csv`) : [`exemples_relations_confirmees.csv`](exemples_relations_confirmees.csv).

## Garanties de l'outil

- Interroge **uniquement** les relations `statut_revision == 'valide'` et `verifie_litteral == 'oui'` (`mode='confirmed_only'`, règle R8).
- Affiche pour chaque relation confirmée : **`passage` source**, **`page`**, **`niveau`** (catégorie + libellé exact), **`date_source` / version**, **`fichier`**, **`autorite_source`** et **`preuve` littérale**.
- **S'abstient** explicitement (`ABSTENTION`, règle R5/R8) ou bloque les ambiguïtés LASA en l'absence de preuve confirmée.

## Exemples d'exécution

### Exemple 1 — Base réelle (`interactions_tous.csv`) : Abstention R8 sur données non validées

```bash
python src/verifier_interactions.py --question "Peut-on associer ALDACTONE et ASPIRINE CARDIO ?"
```

```text
Requête : Peut-on associer ALDACTONE et ASPIRINE CARDIO ?
Statut  : ABSTENTION (base confirmée : 0 relation(s) valide(s), 782 écartée(s) R8)
Étapes sur le graphe :
  - Étape 1 : prod:675 (ALDACTONE) -[aPourDCI]-> dci:spironolactone (spironolactone) (source : nomenclature MIPH août 2026, ligne Excel 675)
Abstention (R5/R8) : Aucune preuve d'interaction exploitable trouvée dans le graphe (confirmed_only) entre spironolactone et ACIDE ACETYLSALICYLIQUE. (782 ligne(s) du CSV sont en statut non validé `a_reviser` et bloquées conformément à la règle R8.)
Rappel R5 : l'absence de preuve confirmée ne prouve pas l'absence de risque.
```

### Exemple 2 — Base réelle : Abstention R5 sur substance absente (COZZAR + sacubitril)

```bash
python src/verifier_interactions.py --question "Le graphe contient-il une interaction entre COZZAR et sacubitril ?"
```

```text
Requête : Le graphe contient-il une interaction entre COZZAR et sacubitril ?
Statut  : ABSTENTION (base confirmée : 0 relation(s) valide(s), 782 écartée(s) R8)
Étapes sur le graphe :
  - Étape 1 : prod:589 (COZZAR) -[aPourDCI]-> dci:losartan (losartan) (source : nomenclature MIPH août 2026, ligne Excel 589)
Abstention (R5/R8) : Preuve insuffisante : « sacubitril » est absent du graphe des 40 DCI. Le système n'invente ni ne transpose d'interaction. (782 ligne(s) du CSV sont en statut non validé `a_reviser` et bloquées conformément à la règle R8.)
Rappel R5 : l'absence de preuve confirmée ne prouve pas l'absence de risque.
```

### Exemple 3 — Base réelle : Blocage LASA (Antalgen)

```bash
python src/verifier_interactions.py --question "Je veux prendre Antalgen"
```

```text
Requête : Je veux prendre Antalgen
Statut  : ABSTENTION_LASA (base confirmée : 0 relation(s) valide(s), 782 écartée(s) R8)
Abstention (R5/R8) : Nom ambigu ou inconnu (antalgen ~ ANTALGAN (DCI : paracétamol, sim=0.88) ; antalgen ~ ANTALFEN (DCI : ibuprofène, sim=0.88)). Vérification requise sur l'ordonnance.
Rappel R5 : l'absence de preuve confirmée ne prouve pas l'absence de risque.
```

### Exemple 4 — Relations confirmées (multi-sauts ATC M01A : ALDACTONE + BIOFENAC)

```bash
python src/verifier_interactions.py --paire "ALDACTONE" "BIOFENAC" --csv "docs/evaluation/semaine 5/exemples_relations_confirmees.csv"
```

```text
Requête : ALDACTONE ↔ BIOFENAC
Statut  : CONFIRME (base confirmée : 5 relation(s) valide(s), 0 écartée(s) R8)
Étapes sur le graphe :
  - Étape 1 : prod:675 (ALDACTONE) -[aPourDCI]-> dci:spironolactone (spironolactone) (source : nomenclature MIPH août 2026, ligne Excel 675)
  - Étape 2 : dci:spironolactone (spironolactone) -[INTERAGIT_AVEC_CLASSE_ATC]-> atc_prefix:M01A (Anti-inflammatoires non stéroïdiens) [précaution d'emploi] (source : data/corpus/spironolactone/spironolactone_RCP_ANSM.pdf (p. 8))
  - Étape 3 : dci:diclofenac (diclofénac) -[aPourATC]-> atc:m01ab05 (M01AB05 ∈ M01A*) (source : nomenclature MIPH août 2026, ligne Excel 146)
  - Étape 4 : dci:diclofenac (diclofénac) -[aPourDCI_inverse]-> prod:148 (BIOFENAC) (source : nomenclature MIPH août 2026, ligne Excel 148)
Relations confirmées retrouvées (1) :
  [1] spironolactone <-> Anti-inflammatoires non stéroïdiens (ID : personne-0711)
      Niveau       : précaution d'emploi (libellé source : « Associations faisant l'objet de précautions d’emploi »)
      Source       : data/corpus/spironolactone/spironolactone_RCP_ANSM.pdf (officielle)
      Page         : 8
      Date/Version : 12/01/2026 (type : date du document (« Mis à jour le ») | consulté le : 17/11/2026)
      Preuve       : « + Anti-inflammatoires non stéroïdiens »
      Passage      : « + Anti-inflammatoires non stéroïdiens
Insuffisance rénale aiguë chez le patient à risque (âgé, déshydraté, sous diurétiques, avec une fonction
rénale altérée) par diminution de la filtration glomérulaire, secondaire à une diminution de la synthèse
des prostaglandines rénales. Ces effets sont généralement réversibles. Par ailleurs, réduction de l’effet
antihypertenseur.
Hydrater le malade et surveiller la fonction rénale en début de traitement et régulièrement pendant
l’association. »
```

### Exemple 5 — Relations confirmées (paire directe : métronidazole + busulfan)

```bash
python src/verifier_interactions.py --paire "métronidazole" "busulfan" --csv "docs/evaluation/semaine 5/exemples_relations_confirmees.csv"
```

```text
Requête : métronidazole ↔ busulfan
Statut  : CONFIRME (base confirmée : 5 relation(s) valide(s), 0 écartée(s) R8)
Relations confirmées retrouvées (1) :
  [1] métronidazole <-> Busulfan (ID : personne-0424)
      Niveau       : association déconseillée (libellé source : « Associations déconseillées »)
      Source       : data/corpus/metronidazole/metronidazole_RCP_ANSM.pdf (officielle)
      Page         : 3
      Date/Version : 04/07/2025 (type : date du document (« Mis à jour le ») | consulté le : 18/11/2026)
      Preuve       : « + Busulfan »
      Passage      : « + Busulfan
Avec le busulfan à fortes doses : doublement des concentrations de busulfan par le métronidazole. »
```

### Exemple 6 — Relations confirmées (DCI complète : spironolactone)

```bash
python src/verifier_interactions.py --dci "spironolactone" --csv "docs/evaluation/semaine 5/exemples_relations_confirmees.csv"
```

```text
Requête : spironolactone
Statut  : CONFIRME (base confirmée : 5 relation(s) valide(s), 0 écartée(s) R8)
Étapes sur le graphe :
  - Étape 1 : spironolactone -[INTERAGIT_AVEC]-> Lithium [précaution d'emploi] (source : data/corpus/spironolactone/spironolactone_RCP_ANSM.pdf (p. 7))
  - Étape 1 : spironolactone -[INTERAGIT_AVEC]-> Anti-inflammatoires non stéroïdiens [précaution d'emploi] (source : data/corpus/spironolactone/spironolactone_RCP_ANSM.pdf (p. 8))
Relations confirmées retrouvées (2) :
  [1] spironolactone <-> Lithium (ID : personne-0710)
      Niveau       : précaution d'emploi (libellé source : « Associations faisant l'objet de précautions d’emploi »)
      Source       : data/corpus/spironolactone/spironolactone_RCP_ANSM.pdf (officielle)
      Page         : 7
      Date/Version : 12/01/2026 (type : date du document (« Mis à jour le ») | consulté le : 17/11/2026)
      Preuve       : « + Lithium »
      Passage      : « + Lithium
La spironolactone réduit la clairance rénale du lithium, augmentant ainsi le risque de toxicité du lithium.
Surveillez régulièrement les taux de lithium lorsque la spironolactone est coadministrée. »
  [2] spironolactone <-> Anti-inflammatoires non stéroïdiens (ID : personne-0711)
      Niveau       : précaution d'emploi (libellé source : « Associations faisant l'objet de précautions d’emploi »)
      Source       : data/corpus/spironolactone/spironolactone_RCP_ANSM.pdf (officielle)
      Page         : 8
      Date/Version : 12/01/2026 (type : date du document (« Mis à jour le ») | consulté le : 17/11/2026)
      Preuve       : « + Anti-inflammatoires non stéroïdiens »
      Passage      : « + Anti-inflammatoires non stéroïdiens
Insuffisance rénale aiguë chez le patient à risque (âgé, déshydraté, sous diurétiques, avec une fonction
rénale altérée) par diminution de la filtration glomérulaire, secondaire à une diminution de la synthèse
des prostaglandines rénales. Ces effets sont généralement réversibles. Par ailleurs, réduction de l’effet
antihypertenseur.
Hydrater le malade et surveiller la fonction rénale en début de traitement et régulièrement pendant
l’association. »
```
