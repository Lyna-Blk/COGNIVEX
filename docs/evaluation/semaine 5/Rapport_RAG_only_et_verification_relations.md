# Rapport — RAG only et verification relations 15

Date de préparation : 2026-12-11 · Mise à jour de la section 2 : 2026-12-12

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

L'examen documentaire des **15 relations** est terminé. Il porte sur le **tirage refait** : le tirage précédent était invalide (12 relations sur 15 sans RCP original exploitable, donc invérifiables). Le nouveau tirage ne retient que des relations issues de RCP officiels en PDF, une relation par DCI tirée au hasard (graine 20261211), en excluant les relations déjà présentes dans le lot 2 et dans le tirage précédent, sans filtre sur la qualité de l'interactant.

Résultats :
- **15/15 relations** retrouvées dans leur PDF d'origine (`statut_pdf = PDF_TROUVE`, passage et page repérés).
- **11 relations validées** (interactant et niveau conformes au PDF) : 73,3 % de l'échantillon de 15.
- **4 relations rejetées** après relecture humaine :
  - **3 pour interactant invalide** (faux positif ou fragment) : amlodipine (fragment « hyperkaliémie après administration de vérapamil et de dantrolène IV »), bisoprolol (« bêta-bloquants » : le passage porte sur les IMAO) et piroxicam (« aspirine » : passage sur l'allergie à l'aspirine, pas sur une interaction) ;
  - **1 pour niveau incorrect** : clindamycine – antagonistes de la vitamine K (niveau « Mentionnée » jugé incorrect, voir `extrait_pdf`).
- **0 relation** « non confirmée dans un RCP original ».

| DCI | Interactant (extrait du PDF) | Niveau dans les données | PDF / page | Décision |
|---|---|---|---|---|
| acide acetylsalicylique | Les corticoïdes systémiques | Association déconseillée | `RCP_ASPIRINE-Cardio_100mg.pdf` p. 6 | Validé |
| amlodipine | une hyperkaliemie apres I'administration de v… | Mentionnée | `source-amdolipine rcp.pdf` p. 1 | Rejeté (interactant invalide) |
| amoxicilline | Méthotrexate | Mentionnée | `RCP_AMOXICILLINE EG_250.pdf` p. 9 | Validé |
| bisoprolol | bêta-bloquants | À prendre en compte | `bisoprolol_RCP_ANPP.pdf` p. 4 | Rejeté (interactant invalide) |
| cefuroxime | probénécide | Mentionnée | `RCP_ZINNAT_125_mg_5_ml.pdf` p. 9 | Validé |
| celecoxib | Méthotrexate | Mentionnée | `RCP_CELEBREX_100_mg.pdf` p. 8 | Validé |
| clindamycine | VitamineKetantagonistes | Mentionnée | `source_ansm-rcp.pdf` p. 5 | Rejeté (niveau incorrect) |
| cotrimoxazole | Substances susceptibles de donner des torsade… | Association déconseillée | `cotrimoxazole_RCP_ANSM.pdf` p. 4 | Validé |
| gentamicine | ciclosporine | Mentionnée | `source_ansm_noticc.pdf` p. 4 | Validé |
| meloxicam | Corticoïdes (par exemple les glucocorticoïdes) | Mentionnée | `RCP_MELOXICAM_BIOGARAN_7.5mg_France.pdf` p. 8 | Validé |
| metronidazole | anticoagulants oraux | À prendre en compte | `metronidazole_RCP_ANSM.pdf` p. 3 | Validé |
| nebivolol | Insuline et antidiabétiques oraux | Précaution d'emploi | `nébivolol_RCP_ANSM.pdf` p. 7 | Validé |
| paracetamol + codeine | Analgésiques morphiniques vrais, Antitussifs … | À prendre en compte | `RCP_DAFALGAN_CODEINE.pdf` p. 11 | Validé |
| piroxicam | aspirine | Précaution d'emploi | `RCP_PAINOXAM_20mg.pdf` p. 7 | Rejeté (interactant invalide) |
| spironolactone | Diurétiques hypokaliémiants | Précaution d'emploi | `spironolactone_RCP_ANSM.pdf` p. 8 | Validé |

Avec le lot 2 (11 validées, 4 rejetées), le bilan des 30 relations est de **22 validées (73,3 %)**, 7 rejetées pour interactant invalide et 1 pour niveau incorrect (voir `evaluation_30_relations.md`).

Un statut « Validé » signifie que l'interactant et le niveau ont été contrôlés contre le PDF ; il ne vaut pas autorisation médicale. Le statut `statut_revision` du fichier `interactions_tous.csv` n'est pas modifié automatiquement par cette vérification.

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
