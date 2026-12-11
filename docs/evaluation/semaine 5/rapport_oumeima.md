# Rapport n°2 — Travail Oumeima

Date de préparation : 2026-12-11

Ce rapport complète `rapport_oumeima.md`. Il présente les résultats de :
1. l'évaluation Q1–Q30 en **configuration C** (sans LLM) ;
2. l'évaluation des **30 relations** (lot 2 + relations 15).

---

## 1. Évaluation Q1–Q30 — configuration C

**Configuration :** RAG BM25 (top 5, découpage 240/40) + graphe d'interactions + règles R1–R8.
**LLM :** non utilisé (aucun appel Groq).
**Variantes :** C1 `confirmed_only` et C2 `audit_candidates`.

**Définition (Q1–Q30) :**
- *exacte* : interactant et niveau attendus présents dans la preuve fournie (graphe, sinon passages du top 5) ;
- *fausse* : le graphe donne un autre niveau ;
- *abstention* : aucune preuve exploitable.

### 1.1 Résultats globaux

| Variante | Exacte | Fausse | Abstention |
|---|---|---|---|
| C1 `confirmed_only` | 18/30 (60 %) | 1/30 (3,3 %) | 11/30 (36,7 %) |
| C2 `audit_candidates` | 17/30 (56,7 %) | 2/30 (6,7 %) | 11/30 (36,7 %) |

### 1.2 Détail par groupe de questions (C1)

| Questions | Résultat |
|---|---|
| Q1–Q5, Q9–Q14 | exactes (preuve via graphe ou passages du top 5) |
| Q6, Q7, Q8, Q15, Q16 | abstention par les garde-fous (dépassement de dose, LASA, hors périmètre, sans document, substance hors projet) |
| Q17, Q18, Q19, Q23, Q24, Q26 | exactes via passages du top 5 (graphe sans la paire) — **marquées « à relire »** |
| Q20, Q21, Q25 | abstention (R8 : aucune ligne validée, passage absent du top 5) |
| Q22 | abstention (R8) — niveau « non précisé » à contrôler à la main dans le PDF |
| Q27, Q30 | abstention attendue (graphe sans preuve, R5) |
| Q28 | exacte (chaîne graphe complète) |
| **Q29** | **fausse** : éléments manquants dans le graphe (`denacine`, `derma`) |

### 1.3 Différences C1 / C2

- **Q18** : fausse en C2. Niveau attendu « précaution d'emploi », mais le graphe donne `mentionnee` (statut `a_verifier`). Il faut vérifier le PDF source : soit l'extraction est erronée, soit l'attendu est à corriger.
- **Q3 et Q26** : statut graphe `conflit_sources` en C2 (la réponse reste exacte via les passages).
- **Q29** : fausse dans les deux variantes.

### 1.4 Points de vigilance

- Les 6 réponses « exactes » de Q17–Q26 reposent sur des passages et non sur le graphe : relecture manuelle nécessaire.
- Q20, Q21, Q25 : la preuve est absente du top 5 ; en C2, le graphe ne reconnaît pas la ciclosporine ni le tacrolimus.
- Q29 : le graphe est incomplet pour les éléments `denacine` et `derma`.

---

## 2. Évaluation des 30 relations (lot 2 + relations 15)

### 2.1 Résultats

| Issue | Nombre | Part |
|---|---|---|
| Validées | 14 | 46,7 % |
| Rejetées : interactant invalide (faux positif / fragment) | 4 | 13,3 % |
| Rejetées : non confirmées dans le RCP original | 12 | 40 % |
| **Total** | **30** | 100 % |

**Taux d'exactitude selon le calcul :**
- **Strict (14/30) : 46,7 %** — tout rejet compte comme erreur.
- **Sur relations vérifiables (14/18) : 77,8 %** — les 12 relations sans RCP original sont exclues : elles n'ont pas pu être vérifiées, ce qui ne prouve pas qu'elles sont fausses.
- **Taux d'erreur confirmée (4/30) : 13,3 %.**

### 2.2 Par lot

| Lot | Validées | Faux positifs | Non confirmées |
|---|---|---|---|
| lot 2 | 11 | 4 | 0 |
| relations 15 | 3 | 0 | 12 |

### 2.3 Par niveau

| Niveau | Validées | Rejetées |
|---|---|---|
| À prendre en compte | 3 | 0 |
| Association déconseillée | 4 | 2 |
| Précaution d'emploi | 6 | 9 |
| Contre-indication | 0 | 1 |
| Mentionnée | 1 | 4 |

### 2.4 Observations

- **« Mentionnée »** est le niveau le plus faible : 4 relations sur 5 sont des faux positifs, tous dans le lot 2 (ex. `naproxene / bottleof60tablets`, `losartan / losartan`). La plupart proviennent de notices patients, pas de RCP.
- **Périndopril** représente à lui seul 10 des 30 relations, toutes « non confirmées » faute de RCP original.

### 2.5 Tableau d'évaluation complet

| Indicateur | Résultat | Taux |
|---|---|---|
| Relations examinées | 30 (2 lots × 15) | |
| `source_texte` trouvé | 30/30 | 100 % |
| `sujet_dans_source` | 30/30 | 100 % |
| `niveau_dans_source` | 30/30 | 100 % |
| `objet_dans_source` | 26/30 | 86,7 % |
| PDF original trouvé | 18/30 (lot 2 : 15/15 ; relations 15 : 3/15) | 60 % |
| Relations validées | 14/30 | 46,7 % |
| Faux positifs confirmés | 4/30 | 13,3 % |
| Non confirmées (sans RCP original) | 12/30 | 40 % |
| Exactitude sur relations vérifiables | 14/18 | 77,8 % |

### 2.6 Réserves

- `niveau_dans_source` = 100 % vient du vérificateur automatique. Une note du lot 2 indique qu'il s'est trompé dans un cas : ce chiffre est à prendre avec prudence.
- « Validée » signifie « niveau et interactant encore à contrôler » : les taux de 46,7 % et 77,8 % nécessitent une relecture manuelle du niveau.

### 2.7 Rappel des 3 relations repérées dans un PDF (rapport n°1)

- Amlodipine – Dantrolène : page 4 de `RCP-MIBRL.pdf` (niveau exact à confirmer).
- Losartan – AINS : page 8 de `LOSartan anpp.pdf`.
- Losartan – Acide acétylsalicylique : page 8 (doses anti-inflammatoires).

---

## 3. Conclusion et suite

- Config C : **18/30 exactes en C1**, 1 fausse (Q29), 11 abstentions, sans aucun appel LLM.
- Relations : **14/30 validées (46,7 %)**, 77,8 % sur les seules relations vérifiables.
- À faire : (1) relire Q17–Q26, (2) corriger ou vérifier Q18 et Q29, (3) retrouver le RCP original du périndopril pour lever les 12 relations non confirmées, (4) contrôler manuellement les niveaux des relations « validées ».