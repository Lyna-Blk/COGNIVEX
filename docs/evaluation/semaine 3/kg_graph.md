# Graphe de connaissances — semaine 3

Construit par `src/kg_graph.py` à partir de la nomenclature (Excel, août 2026), au niveau de la **présentation** (une ligne = un nœud Produit avec forme et dosage).

**759 nœuds** : 676 Produit, 40 DCI, 40 CodeATC, 3 ClasseTherapeutique. **3258 relations**, dont 0 sans source.

## 1. Relations par type (chacune a sa source)

| Relation | Nombre | Source de chaque relation |
|---|---|---|
| aPourDCI | 676 | ligne de la nomenclature du produit |
| aPourATC | 40 | 1re ligne de la DCI dans la nomenclature |
| appartientAClasse | 40 | 1re ligne de la DCI |
| memeDCIMemeDosage (équivalences) | 2502 | les deux lignes qui s'équivalent |
| **Total** | **3258** | |

Les équivalences sont stockées une seule fois par paire (relation symétrique). Les chiffres de l'enseignant (757 nœuds, 4 210 relations) viennent d'une autre définition de l'équivalence et d'une autre version du fichier : ils ne sont pas reproductibles avec les fichiers fournis.

## 2. Trois requêtes d'exemple

**R1 — 1 saut.** Produits de la DCI bisoprolol : `(Produit)-[aPourDCI]->(dci:bisoprolol)`

26 présentations : BIPROTENS, BISOPROLOL BEKER, BISOPROLOL HUP, BISOPROLOL MM, BISOSEL, BISOTAB, BONACOR, BYZOLEX, BYZOLEX 5, CARDENSIEL, CIRBESA, DETENPRESS, DETENSIEL, DIPROLOL, PRODOL

**R2 — 2 sauts (équivalences).** Équivalents d'AMLOR 5 mg : `(AMLOR)-[memeDCIMemeDosage]-(Produit)`

15 équivalents : AMLIBON comprime 5mg, AMLODAL comprime 5mg, AMLODIPAL gelule 5mg, AMLODIPINE BEKER gelule 5mg, AMLODIPINE MM comprime pellicule 5mg, AMLOMED comprime pellicule 5mg, AMLOPINE gelule 5mg, DIMLOR gelule 5mg, DIPICARD gelule 5mg, HUMLOR gelule 5mg, LOTENSE gelule 5mg, LOWVASC gelule 5mg

À vérifier par le pharmacien : même DCI et même dosage ne prouve pas un générique officiel.

**R3 — 2 sauts (classification).** Code ATC et classe de CARDENSIEL : `(CARDENSIEL)-[aPourDCI]->(DCI)-[aPourATC | appartientAClasse]->(…)`

DCI : bisoprolol ; C07AB07 (aPourATC), Antihypertenseurs (appartientAClasse)
