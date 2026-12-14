# Rapport — RAG only et verification relations 15

Date de préparation : 2026-12-11

## 1. Évaluation RAG-only Q1–Q30

- Questions évaluées : **30/30 (Q1 à Q30)**.
- Réponses présentes : **30/30**.
- Statut technique : **30/30 OK**.
- Relecture humaine des réponses Q1 à Q30 : **terminée**.
- Résultats : `rag_only_q1_30_hybrid.csv`.
- Évaluation complète : `evaluation_rag_only_q1_30.csv`.

La colonne `controle_humain` indique que la relecture humaine des 30 réponses a été effectuée. La colonne `attention_niveau` conserve les points de vigilance relevés pour les questions concernées.

Le statut technique OK confirme la génération et l'enregistrement des réponses, mais ne garantit pas à lui seul leur exactitude médicale.

## 2. Vérification documentaire des 15 relations

L'examen documentaire des **15 relations** est terminé.

Résultats :
- **3 relations** avec un passage repéré dans un PDF.
- **12 relations** non confirmées dans un RCP original exploitable.

Passages repérés :
- Amlodipine – Dantrolène : passage repéré page 4 de `RCP-MIBRL.pdf`. Le niveau exact reste à confirmer.
- Losartan – AINS : passage repéré page 8 de `LOSartan anpp.pdf`, notamment sur la diminution possible de l'effet antihypertenseur et les risques rénaux.
- Losartan – Acide acétylsalicylique : passage repéré page 8 ; la mention concerne les doses anti-inflammatoires.

Les 3 passages repérés ne constituent pas une confirmation automatique de tous les niveaux d'interaction. Les 12 autres relations restent non confirmées faute de RCP original exploitable.

Fichier de validation : `validation_relations_15.csv`.

## 3. Contenu de la livraison

- `evaluation_rag_only_q1_30.csv` : évaluation et relecture humaine Q1 à Q30.
- `rag_only_q1_30_hybrid.csv` : résultats RAG-only Q1 à Q30.
- `validation_relations_15.csv` : examen documentaire des 15 relations.
- `RAPPORT_FINAL_PERSONNE2.md` : synthèse finale.

Les fichiers séparés Q17–Q30 ne sont pas inclus : leurs 14 lignes sont déjà présentes dans les fichiers complets Q1–Q30.

## 4. État d'avancement

- Génération des réponses Q1–Q30 : terminée.
- Relecture humaine Q1–Q30 : terminée.
- Examen documentaire des 15 relations : terminé.
- Préparation de la livraison Git : présente dans cette branche.

La branche `main` n'a pas été modifiée.
