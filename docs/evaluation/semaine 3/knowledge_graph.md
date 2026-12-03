# Graphe de connaissances — semaine 3

Construit par `src/build_kg.py` à partir de la nomenclature (Excel, août 2026), au niveau de la **présentation** (une ligne = un nœud Produit avec forme et dosage).

**759 nœuds** : 676 Produit, 40 DCI, 40 CodeATC, 3 ClasseTherapeutique. **3258 relations**, dont 0 sans source.

## 0. Ontologie minimale

**Entités (4 classes)**

| Classe | Rôle | Identifiant | Source |
|---|---|---|---|
| Produit | une présentation commerciale (nom, forme, dosage) | `prod:<ligne Excel>` | une ligne de la nomenclature |
| DCI | substance active | `dci:<nom normalisé>` | colonne DCI |
| CodeATC | code ATC de la substance | `atc:<code>` | colonne Code ATC |
| ClasseTherapeutique | classe de la liste des 40 médicaments | `classe:<nom normalisé>` | colonne Classe |

**Relations (4 prédicats)**

| Relation | Domaine → Portée | Sens | Sens métier |
|---|---|---|---|
| aPourDCI | Produit → DCI | orientée | le produit contient cette substance |
| aPourATC | DCI → CodeATC | orientée | classification ATC de la substance |
| appartientAClasse | DCI → ClasseTherapeutique | orientée | classe thérapeutique de la substance |
| memeDCIMemeDosage | Produit ↔ Produit | symétrique | même DCI et même dosage (équivalence à vérifier par un pharmacien) |

## 1. Relations par type (chacune a sa source)

| Relation | Nombre | Source de chaque relation |
|---|---|---|
| aPourDCI | 676 | ligne de la nomenclature du produit |
| aPourATC | 40 | 1re ligne de la DCI dans la nomenclature |
| appartientAClasse | 40 | 1re ligne de la DCI |
| memeDCIMemeDosage (équivalences) | 2502 | les deux lignes qui s'équivalent |
| **Total** | **3258** | |

Les équivalences sont stockées une seule fois par paire (relation symétrique). Les chiffres de référence de l'enseignant (757 nœuds, 4 210 relations) viennent d'une autre définition de l'équivalence et/ou d'une autre version du fichier : avec le fichier Excel fourni et la définition « même DCI + même dosage », on obtient 759 nœuds et 3 258 relations ; l'écart n'est pas reproductible.

## 2. Trois requêtes d'exemple

**R1 — 1 saut.** Produits de la DCI bisoprolol : `(Produit)-[aPourDCI]->(dci:bisoprolol)`

26 présentations (17 noms distincts ; un même nom peut avoir plusieurs formes) : BIPROTENS, BISOPROLOL BEKER, BISOPROLOL HUP, BISOPROLOL MM, BISOSEL, BISOTAB, BONACOR, BYZOLEX, BYZOLEX 5, CARDENSIEL, CIRBESA, DETENPRESS, DETENSIEL, DIPROLOL, PRODOL, PROMIVOL, RIZOPROL

**R2 — 2 sauts (équivalences).** Équivalents d'AMLOR 5 mg : `(AMLOR)-[memeDCIMemeDosage]-(Produit)`

15 équivalents (un même nom peut apparaître deux fois : lignes Excel différentes) : AMLIBON comprime 5mg [ligne 534], AMLODAL comprime 5mg [ligne 533], AMLODAL comprime 5mg [ligne 535], AMLODIPAL gelule 5mg [ligne 538], AMLODIPINE BEKER gelule 5mg [ligne 539], AMLODIPINE MM comprime pellicule 5mg [ligne 536], AMLOMED comprime pellicule 5mg [ligne 537], AMLOPINE gelule 5mg [ligne 547], DIMLOR gelule 5mg [ligne 541], DIPICARD gelule 5mg [ligne 542], HUMLOR gelule 5mg [ligne 543], LOTENSE gelule 5mg [ligne 544], LOWVASC gelule 5mg [ligne 545], MIBRAL gelule 5mg [ligne 546], TENSODIPINE gelule 5mg [ligne 548]

À vérifier par le pharmacien : même DCI et même dosage ne prouve pas un générique officiel.

**R3 — 2 sauts (classification).** Code ATC et classe de CARDENSIEL : `(CARDENSIEL)-[aPourDCI]->(DCI)-[aPourATC | appartientAClasse]->(…)`

DCI : bisoprolol ; C07AB07 (aPourATC), Antihypertenseurs (appartientAClasse)
