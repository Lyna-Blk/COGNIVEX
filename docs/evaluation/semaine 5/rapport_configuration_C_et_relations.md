# Rapport n°2 — configuration_C_et_relations

Date de préparation : 2026-12-14 (version mise à jour)

Ce rapport complète le rapport n°1. Il présente les résultats de :
1. l'évaluation Q1–Q30 en **configuration C** (sans LLM) ;
2. l'évaluation des **30 relations** (lot 2 + relations 15, tirage refait).

---

## 1. Évaluation Q1–Q30 — configuration C

**Ce qui est mesuré :** la qualité de la **preuve** fournie au LLM (graphe + passages + garde-fous R1–R8), pas la qualité des réponses rédigées par le LLM.

**Configuration :** RAG BM25 (top 5, découpage 240/40) + graphe d'interactions + règles R1–R8.
**LLM :** non utilisé (aucun appel Groq).
**Variantes :** C1 `confirmed_only` (seules les relations validées) et C2 `audit_candidates` (relations candidates, signalées « à vérifier »).

**Définition (Q1–Q30) :**
- *exacte* : interactant et niveau attendus présents dans la preuve fournie (graphe, sinon passages du top 5) ;
- *fausse* : le graphe donne un autre niveau ;
- *abstention* : aucune preuve exploitable.

### 1.1 Résultats globaux

| Variante | Exacte | Fausse | Abstention |
|---|---|---|---|
| C1 `confirmed_only` | 21/30 (70 %) | 0/30 (0 %) | 9/30 (30 %) |
| C2 `audit_candidates` | 20/30 (66,7 %) | 2/30 (6,7 %) | 8/30 (26,7 %) |

### 1.2 Détail par groupe de questions (C1)

| Questions | Résultat |
|---|---|
| Q2, Q4, Q9, Q28, Q29 | exactes via le graphe (chaîne complète avec sources) |
| Q1, Q3, Q5, Q10–Q14 | exactes via les passages du top 5 |
| Q6, Q7, Q8, Q15, Q16 | abstention par les garde-fous (dépassement de dose, LASA, hors périmètre, sans document, substance hors projet) |
| Q18, Q19, Q20, Q21, Q22, Q23, Q24, Q26 | exactes via passages du top 5 (graphe sans la paire) — **marquées « à relire »** |
| Q17, Q25 | abstention (R8 : aucune ligne validée, passage absent du top 5) |
| Q27, Q30 | abstention attendue (graphe sans preuve, R5) |

### 1.3 Différences C1 / C2

- **Q18** : fausse en C2. Niveau attendu « précaution d'emploi », mais le graphe donne `mentionnee` (statut `a_verifier`). Il faut vérifier le PDF source : soit l'extraction est erronée, soit l'attendu est à corriger.
- **Q24** : fausse en C2. Niveau attendu « contre-indication », le graphe donne `mentionnee` (statut `a_verifier`). Même vérification à faire dans le PDF.
- **Q25** : abstention en C1, mais exacte en C2 (niveau « contre-indication » retrouvé dans le graphe, statut `conflit_sources`, à vérifier).
- **Q3, Q25 et Q26** : statut graphe `conflit_sources` en C2 (Q3 et Q26 restent exactes via les passages).
- **Q17** : abstention dans les deux variantes (« lercanidipine » absent du graphe des 40 DCI).
- **Q29** : désormais **exacte** dans les deux variantes (chaîne graphe complète) ; elle était fausse dans la version précédente du rapport.

### 1.4 Réponses du système aux questions de refus / abstention (sans LLM)

Les 7 questions de refus ou d'abstention attendue (Q6, Q7, Q8, Q15, Q16, Q27, Q30) obtiennent une réponse **conforme** au corrigé, produite uniquement par les garde-fous et le graphe.

### 1.5 Démonstration `confirmed_only`

| Cas | Questions |
|---|---|
| Preuve = relation **validée** du graphe | aucune |
| Preuve = **passage seul**, relation non validée (à présenter « à vérifier ») | Q18, Q19, Q20, Q21, Q22, Q23, Q24, Q26 |
| **Abstention** en `confirmed_only` | Q17, Q25 |

### 1.6 Points de vigilance

- Les 8 réponses « exactes » de Q18–Q26 reposent sur des passages et non sur le graphe : relecture manuelle nécessaire. Aucune ne s'appuie encore sur une relation validée.
- Q20, Q21 et Q22 ont le niveau « non précisé » : à contrôler à la main dans le PDF.
- Q18 et Q24 : le graphe donne `mentionnee` au lieu du niveau attendu ; vérifier le PDF avant de corriger l'extraction ou l'attendu.
- Q25 : en C1 la preuve est absente du top 5 et aucune ligne n'est validée.

---

## 2. Évaluation des 30 relations (lot 2 + relations 15)

**Échantillon.** Deux lots de 15 relations, chacune vérifiée à la main dans son PDF original (niveau, interactant, page).

- **lot 2** : 15 relations du premier lot de relecture.
- **relations 15** : tirage **refait**. Le tirage précédent était invalide (12 relations sur 15 sans RCP original, donc invérifiables). Le nouveau tirage ne prend que des relations issues de RCP officiels en PDF, une relation par DCI tirée au hasard (graine 20261211), en excluant toute relation déjà présente dans le lot 2 et dans le tirage précédent. Aucun filtre sur la qualité de l'interactant.

### 2.1 Résultats

| Issue | Nombre | Part |
|---|---|---|
| Validées | 22 | 73,3 % |
| Rejetées : interactant invalide (faux positif / fragment) | 7 | 23,3 % |
| Rejetées : niveau incorrect | 1 | 3,3 % |
| Rejetées : non confirmées dans le RCP original | 0 | 0 % |
| **Total** | **30** | 100 % |

**Taux d'exactitude :**
- **Exactitude (22/30) : 73,3 %** (intervalle de Wilson à 95 % : 55,6 % à 85,8 %). Une relation est correcte seulement si l'interactant **et** le niveau correspondent au PDF.
- **Sur relations vérifiables (22/30) : 73,3 %.** Toutes les relations ont désormais leur PDF original, aucune n'est exclue : ce taux égale le taux strict.
- **Taux d'erreur confirmée (8/30) : 26,7 %** (7 interactants invalides, 1 niveau incorrect).
- **Interactant correct : 23/30 (76,7 %).** **Niveau correct : 28/30 (93,3 %).**

### 2.2 Par lot

| Lot | Validées | Interactant invalide | Niveau incorrect |
|---|---|---|---|
| lot 2 | 11 | 4 | 0 |
| relations 15 | 11 | 3 | 1 |

### 2.3 Par niveau

| Niveau | Validées | Rejetées | Part validée |
|---|---|---|---|
| Association déconseillée | 5 | 0 | 5/5 |
| Précaution d'emploi | 6 | 1 | 6/7 |
| À prendre en compte | 5 | 1 | 5/6 |
| Mentionnée | 6 | 6 | 6/12 |
| Contre-indication | 0 | 0 | absent de l'échantillon |

### 2.4 Les 8 relations rejetées

| Lot | DCI | Interactant extrait | Motif |
|---|---|---|---|
| lot 2 | enalapril | « des médicaments contenant du potassium… » | Fragment de phrase (niveau correct) |
| lot 2 | losartan | « LOsARTAN » | Nom du médicament lui-même, pas un interactant |
| lot 2 | losartan | « des anti-inflammatoires non stéroïdiens tels que… » | Fragment de phrase (niveau correct) |
| lot 2 | naproxène | « Bottle of 60 Tablets » | Texte d'emballage de la section anglaise |
| relations 15 | amlodipine | « une hyperkaliémie après l'administration de vérapamil et de dantrolène IV » | Fragment de phrase ; le vrai interactant est l'intitulé « Dantrolène (perfusion) » |
| relations 15 | bisoprolol | « bêta-bloquants » | Classe du médicament lui-même ; le vrai interactant du passage est les IMAO |
| relations 15 | piroxicam | aspirine | Vient de la section mises en garde (4.4), pas de la section interactions ; niveau également faux |
| relations 15 | clindamycine | VitamineKetantagonistes | Niveau « mentionnée » ne correspond pas au PDF ; interactant correct (nom collé par l'OCR) |

### 2.5 Observations

- **L'interactant invalide est l'erreur principale : 7 rejets sur 8.** Fragments de phrase (3), nom du médicament lui-même (1), texte d'emballage (1), classe propre du médicament prise pour l'interactant (1), mention issue de la section mises en garde au lieu de la section interactions (1). Le niveau n'est faux que pour 2 relations sur 30.
- **Les niveaux lus sous un intitulé explicite sont fiables.** Association déconseillée, précaution d'emploi et à prendre en compte réunis : 16 validées sur 18 (88,9 %).
- **« Mentionnée » est le niveau le plus faible : 6 validées sur 12 (50 %), et 6 des 8 erreurs.** Ce niveau est attribué quand aucun intitulé n'est détecté : l'extracteur n'a alors rien pour ancrer l'interactant.
- **Les notices et documents DailyMed sont plus risqués.** D'après le nom de fichier, 4 des 6 relations issues de notices ou de DailyMed sont rejetées, contre 4 sur 24 pour les autres documents.
- **La notice du losartan produit 2 des 8 erreurs**, toutes deux de la même page d'une même notice.

### 2.6 Tableau d'évaluation complet

| Indicateur | Résultat | Taux |
|---|---|---|
| Relations examinées | 30 (2 lots × 15) | |
| `source_texte` trouvé | 30/30 | 100 % |
| `sujet_dans_source` | 30/30 | 100 % |
| `niveau_dans_source` | 28/30 | 93,3 % |
| `objet_dans_source` | 23/30 | 76,7 % |
| PDF original trouvé | 30/30 (lot 2 : 15/15 ; relations 15 : 15/15) | 100 % |
| Relations validées | 22/30 | 73,3 % |
| Faux positifs confirmés (interactant invalide) | 7/30 | 23,3 % |
| Niveau incorrect | 1/30 | 3,3 % |
| Non confirmées (sans RCP original) | 0/30 | 0 % |
| Exactitude sur relations vérifiables | 22/30 | 73,3 % |

### 2.7 Réserves

- **Petit échantillon.** Avec 30 relations l'intervalle à 95 % est large (55,6 % à 85,8 %) : à citer comme « environ 73 %, entre 56 % et 86 % ».
- **Les deux lots n'ont pas été tirés de la même façon.** Le lot 2 a été choisi plus tôt et contient des notices et un document DailyMed. Les relations 15 n'utilisent que des RCP officiels en PDF, une relation par DCI. Le 73,3 % est donc un chiffre combiné, pas une estimation pour une population unique.
- **`niveau_dans_source` et `objet_dans_source` sont désormais remplis par relecture manuelle.** L'ancien 100 % du niveau venait du vérificateur automatique et ne doit plus être réutilisé.
- **« Validée » garde la formulation du modèle « niveau et interactant à contrôler ».** Dans le tableau, les 22 relations sont celles où l'interactant et le niveau correspondent au PDF après relecture.
- **Les 22 validations ne sont pas encore propagées.** `interactions_tous.csv` a toujours `statut_revision = a_reviser` sur chaque ligne ; `confirmed_only` renvoie donc encore 0 relation tant que les validations n'y sont pas copiées.
- **La contre-indication est absente de l'échantillon** : rien ne peut être dit sur son exactitude.

### 2.8 Rappel des 3 relations repérées dans un PDF (rapport n°1)

- Amlodipine – Dantrolène : page 4 de `RCP-MIBRL.pdf` (niveau exact à confirmer).
- Losartan – AINS : page 8 de `LOSartan anpp.pdf`.
- Losartan – Acide acétylsalicylique : page 8 (doses anti-inflammatoires).

---

## 3. Conclusion et suite

- **Config C :** 21/30 exactes en C1, 0 fausse, 9 abstentions, sans aucun appel LLM (C2 : 20 exactes, 2 fausses, 8 abstentions).
- **Relations :** 22/30 validées (73,3 %), tirage refait sur RCP officiels, tous vérifiables.
- **À faire :**
  1. propager les 22 validations dans `interactions_tous.csv` (sinon `confirmed_only` reste à 0 relation validée) ;
  2. relire Q18–Q26 (réponses fondées sur des passages seuls) ;
  3. vérifier Q18 et Q24 dans le PDF (graphe : `mentionnee` au lieu du niveau attendu) ;
  4. corriger l'extracteur : fragments de phrase, nom du médicament, texte d'emballage, section mises en garde ;
  5. traiter le niveau « mentionnée » (aucun intitulé détecté), source de 6 erreurs sur 8 ;
  6. ajouter des relations de niveau contre-indication à l'échantillon.
