# Bilan automatique - Travail Personne 2

Date de mise ? jour : 2026-12-10

## 1. Validation des interactions

- Relations trouv?es dans les CSV du projet et retenues : **15**
- Relations avec au moins un PDF candidat : **0**
- Pages o? le niveau exact a ?t? rep?r? automatiquement : **0**
- Objectif demand? : 15 relations.

15 relations ont ?t? s?lectionn?es.

Le fichier `livraison_personne2/validation_relations_15.csv` contient les relations, PDF candidats, pages, m?tadonn?es et extraits.

Les statuts `SOURCE_TROUVEE_A_VERIFIER` et `NIVEAU_REPERE_A_CONFIRMER` ne signifient PAS que la validation humaine est termin?e.
Il faut confirmer dans le RCP original le passage, le niveau, la version et la date. Les m?tadonn?es PDF peuvent ?tre absentes ou correspondre ? la date de cr?ation du fichier, pas ? la date du RCP.

## 2. ?valuation RAG-only Q1?Q30

- Nombre de r?ponses pr?sentes : **30**
- Premier identifiant : **Q1**
- Dernier identifiant : **Q30**
- Fichier des r?sultats : `livraison_personne2/rag_only_q1_30_hybrid.csv`
- Fichier d'?valuation complet : `livraison_personne2/evaluation_rag_only_q1_30.csv`

Le fichier d'?valuation couvre les 30 questions. Les champs de contr?le humain Q17?Q30 ont ?t? conserv?s lorsqu'ils ?taient disponibles. Les champs Q1?Q16 restent ? compl?ter.

Le fichier `livraison_personne2/rag_only_q17_30_hybrid.csv` contient les r?sultats d?taill?s du sous-ensemble Q17?Q30 ; il ne remplace pas l'?valuation compl?te.

Chaque r?ponse reste ? contr?ler par rapport aux passages r?cup?r?s et ? la source.
Le statut technique OK ne garantit pas la justesse m?dicale.

## 3. Travail restant

1. Relire les 30 r?ponses et v?rifier leur conformit? aux passages r?cup?r?s.
2. V?rifier manuellement chaque PDF candidat et confirmer page, version, date et niveau exact.
3. Ajouter les preuves demand?es par l'enseignant.

## 4. S?curit? Git

Le travail est effectu? sur la branche `aya`.
La branche `main` n'a pas ?t? modifi?e.
