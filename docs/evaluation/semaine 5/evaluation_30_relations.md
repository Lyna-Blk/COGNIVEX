# Evaluation of the 30 Relations (lot 2 + relations 15)

## 2. Accuracy of the 30 Relations

| Outcome | Count | Share |
|---|---|---|
| Validated | 14 | 46.7% |
| Rejected, invalid interactant (false positive / fragment) | 4 | 13.3% |
| Rejected, not confirmed in the original RCP | 12 | 40% |
| **Total** | **30** | 100% |

**Accuracy depends on how it is computed:**

- **Strict (14/30): 46.7%.** Every rejection counts as an error.
- **On verifiable relations (14/18): 77.8%.** The 12 relations with no original RCP are excluded: they could not be checked, which does not prove they are wrong.
- **Confirmed error rate (4/30): 13.3%.**

### Breakdown by lot

| Lot | Validated | False positive | Not confirmed |
|---|---|---|---|
| lot 2 | 11 | 4 | 0 |
| relations 15 | 3 | 0 | 12 |

### Breakdown by level

| Level | Validated | Rejected |
|---|---|---|
| À prendre en compte | 3 | 0 |
| Association déconseillée | 4 | 2 |
| Précaution d'emploi | 6 | 9 |
| Contre-indication | 0 | 1 |
| Mentionnée | 1 | 4 |

### Observations

- **Mentionnée** is the weakest level: 4 of 5 relations were false positives, all in lot 2 (e.g. `naproxene / bottleof60tablets`, `losartan / losartan`). Most came from patient leaflets (notices), not RCPs.
- **Perindopril** alone accounts for 10 of the 30 relations, all "not confirmed" because no original RCP was found for it.

## 5. Full Setup Evaluation Table

| Indicator | Result | Rate |
|---|---|---|
| Relations examined | 30 (2 lots x 15) | |
| `source_texte` found | 30/30 | 100% |
| `sujet_dans_source` | 30/30 | 100% |
| `niveau_dans_source` | 30/30 | 100% |
| `objet_dans_source` | 26/30 | 86.7% |
| Original PDF found | 18/30 (lot 2: 15/15, relations 15: 3/15) | 60% |
| Validated relations | 14/30 | 46.7% |
| Confirmed false positives | 4/30 | 13.3% |
| Not confirmed (no original RCP) | 12/30 | 40% |
| Accuracy on verifiable relations | 14/18 | 77.8% |

### Caveats

- `niveau_dans_source` = 100% comes from the automatic checker. A note in lot 2 says the auto-checker was wrong in one case, so treat this figure with caution.
- "Validated" means "level and interactant still to be checked", so the 46.7% and 77.8% figures still require a manual review of the level.