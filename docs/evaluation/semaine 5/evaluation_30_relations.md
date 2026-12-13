# Evaluation of the 30 Relations (lot 2 + relations 15)

**Sample.** Two lots of 15 relations, each checked by hand against its original PDF (level, interactant, page).

- **lot 2** (`validation_lot2.csv`): 15 relations from the first review batch.
- **relations 15** (`validation_relations_15.csv`): redrawn. The previous draw was invalid (12 of 15 relations had no original RCP, so they could not be checked). The new draw takes only relations from official RCP PDFs, one relation per DCI chosen at random (seed 20261211), excluding every relation already in lot 2 and in the previous draw. No filtering was applied on interactant quality.

## 2. Accuracy of the 30 Relations

| Outcome | Count | Share |
|---|---|---|
| Validated | 22 | 73.3% |
| Rejected, invalid interactant (false positive / fragment) | 7 | 23.3% |
| Rejected, incorrect level | 1 | 3.3% |
| Rejected, not confirmed in the original RCP | 0 | 0% |
| **Total** | **30** | 100% |

**Accuracy:**

- **Accuracy (22/30): 73.3%** (95% Wilson interval: 55.6% to 85.8%). A relation counts as correct only if both the interactant and the level match the PDF.
- **On verifiable relations (22/30): 73.3%.** Every relation now has its original PDF, so nothing is excluded and this equals the strict figure.
- **Confirmed error rate (8/30): 26.7%.** 7 invalid interactants and 1 incorrect level.
- **Interactant correct: 23/30 (76.7%).** **Level correct: 28/30 (93.3%).**

### Breakdown by lot

| Lot | Validated | Invalid interactant | Incorrect level |
|---|---|---|---|
| lot 2 | 11 | 4 | 0 |
| relations 15 | 11 | 3 | 1 |

### Breakdown by level

| Level | Validated | Rejected | Validated share |
|---|---|---|---|
| Association déconseillée | 5 | 0 | 5/5 |
| Précaution d'emploi | 6 | 1 | 6/7 |
| À prendre en compte | 5 | 1 | 5/6 |
| Mentionnée | 6 | 6 | 6/12 |
| Contre-indication | 0 | 0 | not in the sample |

### The 8 rejected relations

| Lot | DCI | Extracted interactant | Reason |
|---|---|---|---|
| lot 2 | enalapril | « des médicaments contenant du potassium… » | Sentence fragment (level correct) |
| lot 2 | losartan | « LOsARTAN » | Name of the medicine itself, not an interactant |
| lot 2 | losartan | « des anti-inflammatoires non stéroïdiens tels que… » | Sentence fragment (level correct) |
| lot 2 | naproxène | « Bottle of 60 Tablets » | Packaging text from the English section |
| relations 15 | amlodipine | « une hyperkaliémie après l'administration de vérapamil et de dantrolène IV » | Sentence fragment; the real interactant is the heading « Dantrolène (perfusion) » |
| relations 15 | bisoprolol | « bêta-bloquants » | The drug's own class; the real interactant in the passage is the MAO inhibitors |
| relations 15 | piroxicam | aspirine | Comes from the warnings section (4.4), not from the interactions section; level also wrong |
| relations 15 | clindamycine | VitamineKetantagonistes | Level « mentionnée » does not match the PDF; the interactant is correct (name fused by the OCR) |

### Observations

- **Invalid interactants are the main error: 7 of the 8 rejections.** They are sentence fragments (3), the medicine's own name (1), packaging text (1), the drug's own class mistaken for the interactant (1) and a mention taken from the warnings section instead of the interactions section (1). The level was wrong in only 2 relations out of 30.
- **Levels read from an explicit heading are reliable.** Association déconseillée, précaution d'emploi and à prendre en compte together: 16 of 18 validated (88.9%).
- **Mentionnée is the weakest level: 6 of 12 validated (50%), and 6 of the 8 errors.** This level is given when no heading was detected, so the extractor has nothing to anchor the interactant on.
- **Notices and DailyMed documents are riskier.** Judging by file name, 4 of the 6 relations from notices or DailyMed were rejected, against 4 of 24 for the other documents.
- **The losartan notice produced 2 of the 8 errors.** Both come from the same page of one notice.

## 5. Full Setup Evaluation Table

| Indicator | Result | Rate |
|---|---|---|
| Relations examined | 30 (2 lots x 15) | |
| `source_texte` found | 30/30 | 100% |
| `sujet_dans_source` | 30/30 | 100% |
| `niveau_dans_source` | 28/30 | 93.3% |
| `objet_dans_source` | 23/30 | 76.7% |
| Original PDF found | 30/30 (lot 2: 15/15, relations 15: 15/15) | 100% |
| Validated relations | 22/30 | 73.3% |
| Confirmed false positives (invalid interactant) | 7/30 | 23.3% |
| Incorrect level | 1/30 | 3.3% |
| Not confirmed (no original RCP) | 0/30 | 0% |
| Accuracy on verifiable relations | 22/30 | 73.3% |

### Caveats

- **Small sample.** With 30 relations the 95% interval is wide (55.6% to 85.8%), so the accuracy should be quoted as "about 73%, between 56% and 86%".
- **The two lots were not drawn the same way.** Lot 2 was selected earlier and includes notices and a DailyMed document. Relations 15 uses only official RCP PDFs, one relation per DCI. The 73.3% is therefore a combined figure, not an estimate for one single population.
- **`niveau_dans_source` and `objet_dans_source` are now filled by manual review.** The earlier 100% for the level came from the automatic checker and should not be reused.
- **"Validated" keeps the template wording « niveau et interactant à contrôler ».** In the table, the 22 relations are the ones where both the interactant and the level matched the PDF on review.
- **The 22 validated relations are not yet propagated.** `interactions_tous.csv` still has `statut_revision = a_reviser` on every line, so `confirmed_only` still returns 0 relations until the validations are copied there.
- **Contre-indication is absent from the sample**, so nothing can be said about its accuracy.