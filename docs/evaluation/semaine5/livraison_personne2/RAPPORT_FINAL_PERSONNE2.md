# Rapport final — Travail Personne 2 (COGNIVEX)

Date de préparation : 2026-12-11

## 1. Évaluation RAG-only Q1–Q30

- Nombre de questions évaluées : 30
- Réponses présentes : 30/30
- Statut technique OK : 30/30
- Fichier des résultats : `rag_only_q1_30_hybrid.csv`
- Fichier principal d'évaluation : `evaluation_rag_only_q1_30.csv`

Le fichier d'évaluation couvre les questions Q1 à Q30. Les champs de contrôle humain des questions Q17 à Q30 ont été conservés lorsqu'ils étaient disponibles. Les champs Q1 à Q16 restent à compléter lors de la relecture humaine.

Le statut technique OK confirme la génération et l'enregistrement des réponses. Il ne garantit pas leur exactitude médicale. Une relecture humaine des réponses, des passages récupérés et des sources reste nécessaire.

## 2. Résultats détaillés Q17–Q30

- Questions couvertes : Q17 à Q30
- Nombre de réponses : 14
- Fichier des résultats détaillés : `rag_only_q17_30_hybrid.csv`

Ce fichier constitue un sous-ensemble détaillé des résultats Q1 à Q30. Il ne remplace pas l'évaluation complète Q1 à Q30.

## 3. Validation documentaire des relations

- Relations examinées : 15
- Sources textuelles retrouvées : 15
- Relations avec un passage repéré dans un PDF : 3
- Relations restant non confirmées dans un RCP original exploitable : 12
- Fichier : `validation_relations_15.csv`

### Passages repérés dans les PDF

- Amlodipine – Dantrolene : passage repéré page 4 du fichier `RCP-MIBRL.pdf`. Le texte recommande d'éviter l'administration concomitante dans le contexte du risque d'hyperthermie maligne. Le niveau exact « Association déconseillée » reste à confirmer.
- Losartan – AINS : passage repéré page 8 du fichier `LOSartan anpp.pdf`. Le texte mentionne notamment une diminution possible de l'effet antihypertenseur et des risques rénaux et d'hyperkaliémie.
- Losartan – Acide acétylsalicylique : passage repéré page 8. La mention concerne l'aspirine à doses anti-inflammatoires ; elle ne doit pas être généralisée à toutes les doses.

### Relations non confirmées

- Les 10 relations concernant le perindopril restent non confirmées faute de RCP original exploitable.
- Losartan – Eplerenone reste non confirmé explicitement.
- Losartan – Diurétiques hypokaliémiants reste non confirmé ; le passage retrouvé concerne les diurétiques épargneurs de potassium, qui constituent une catégorie différente.

Les sources DwaDZ et le document DailyMed américain n'ont pas été utilisés comme preuves de RCP local. Les niveaux existants dans les données n'ont pas été considérés comme validés uniquement parce qu'une source textuelle mentionne les substances.

Aucune date ni version de RCP n'a été inventée. Les résultats sont consignés dans le CSV avec leur statut documentaire et les réserves nécessaires.

## 4. État du travail

### Réalisé

- Génération et enregistrement de 30 réponses RAG-only, Q1 à Q30.
- Préparation du fichier d'évaluation complet Q1 à Q30.
- Conservation des informations de contrôle humain disponibles pour Q17 à Q30.
- Préparation des résultats détaillés Q17 à Q30.
- Préparation du tableau de validation des 15 relations.
- Identification de 15 sources textuelles associées.
- Vérification ciblée des PDF disponibles pour l'amlodipine, le perindopril et le losartan.
- Repérage de trois passages dans les PDF et classement des douze autres relations comme non confirmées dans un RCP original exploitable.
- Mise à jour du tableau `validation_relations_15.csv` et création d'une copie de sauvegarde.

### À finaliser

- Compléter le contrôle humain des 30 réponses et vérifier leur conformité aux passages récupérés.
- Retrouver ou obtenir des RCP originaux exploitables pour les relations non confirmées.
- Confirmer les niveaux, versions et dates des RCP lorsque les documents seront disponibles.
- Ajouter les preuves demandées par l'enseignant.
- Effectuer la vérification finale des fichiers de livraison.

## 5. Limites et sécurité

Les résultats automatiques et les passages repérés constituent des éléments documentaires à vérifier. Ils ne représentent pas une validation médicale humaine complète.

La présence d'un passage dans un PDF ne suffit pas toujours à confirmer le niveau exact de l'interaction. Les restrictions de dose et le contexte clinique doivent être respectés.

Le travail est effectué sur la branche `aya`. La branche `main` n'a pas été modifiée.

## 6. Contenu de la livraison

- `RAPPORT_FINAL_PERSONNE2.md`
- `rag_only_q1_30_hybrid.csv`
- `evaluation_rag_only_q1_30.csv`
- `rag_only_q17_30_hybrid.csv`
- `validation_relations_15.csv`

