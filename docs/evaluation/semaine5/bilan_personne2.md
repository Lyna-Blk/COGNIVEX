# Bilan automatique - Travail Personne 2

Date de génération : 2026-12-10 20:07

## 1. Validation des interactions

- Relations trouvées dans les CSV du projet et retenues : **15**
- Relations avec au moins un PDF candidat : **0**
- Pages où le niveau exact a été repéré automatiquement : **0**
- Objectif demandé : 15 relations.

15 relations ont été sélectionnées.

Le fichier `validation_relations_15.csv` contient les relations, PDF candidats, pages, métadonnées et extraits.
Les statuts `SOURCE_TROUVEE_A_VERIFIER` et `NIVEAU_REPERE_A_CONFIRMER` ne signifient PAS que la validation humaine est terminée.
Il faut confirmer dans le RCP original le passage, le niveau, la version et la date. Les métadonnées PDF peuvent être absentes ou correspondre à la date de création du fichier, pas à la date du RCP.

## 2. Evaluation RAG-only Q17-Q30

- Nombre de réponses présentes dans le CSV RAG-only : **14**
- Fichier préparé : `evaluation_rag_only_q17_30_final.csv`
- Chaque réponse reste à contrôler par rapport aux passages récupérés et à la source.
- Le statut technique OK ne garantit pas la justesse médicale.

## 3. Travail restant

1. Si moins de 15 relations sont listées, identifier les relations manquantes dans les données du projet.
2. Vérifier manuellement chaque PDF candidat et confirmer page, version, date et niveau exact.
3. Relire les réponses Q17-Q30, notamment les niveaux d'interaction et les réponses qui doivent s'abstenir.
4. Ajouter les preuves demandées par l'enseignant.

## 4. Sécurité Git

Ce script crée uniquement des fichiers dans `docs/evaluation/semaine5/`.
Il ne change pas de branche, ne modifie pas `main` et ne fait aucun push.
