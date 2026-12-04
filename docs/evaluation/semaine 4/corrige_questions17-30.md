## Réponses attendues et références — Semaine 4

**Q17.** Le passage classe l’association amlodipine–lercanidipine comme **« association déconseillée »**. Conserver ce libellé source tel quel.  
**Référence :** `data/processed_corpus/amlodipine/amlibon/source-interaction.md`, section « Interactions médicamenteuses »; vérifier la page dans le PDF original. La page web indique que les interactions sont rapportées selon le Thésaurus de l’ANSM.

**Q18.** Le passage indique une **« précaution d’emploi »** avec la rifampicine. Il décrit une diminution des concentrations plasmatiques de l’antagoniste calcique et recommande une surveillance clinique et une adaptation éventuelle de la posologie pendant le traitement et après son arrêt.  
**Référence :** `data/processed_corpus/amlodipine/amlodal/source amlodal interaction.md`, section « Interactions médicamenteuses », pages à confirmer sur le PDF original.

**Q19.** Le passage indique une association potentiellement dangereuse entre un antagoniste calcique et le dantrolène IV. Il évoque des cas de fibrillation ventriculaire mortelle observés chez l’animal avec vérapamil et dantrolène IV. Ne transforme pas cette observation animale en résultat clinique démontré chez l’humain.  
**Référence :** `data/processed_corpus/amlodipine/amlibon/source-interaction.md`, section « Association déconseillée », page à vérifier dans le PDF original.

**Q20.** Le passage rapporte une diminution des concentrations sanguines de ciclosporine et un risque de perte de l’activité immunosuppressive. Il mentionne le contrôle renforcé des dosages sanguins. Le niveau exact doit être repris de l’enregistrement ou du passage complet; s’il n’y figure pas, répondre **« niveau non précisé dans la source consultée »**.  
**Référence :** `data/processed_corpus/clindamycine/acnestop/source-ansmi- interaction.md`, section « Interactions médicamenteuses », vers la page 5 du document traité; vérifier le PDF original.

**Q21.** Même principe pour le tacrolimus : baisse des concentrations sanguines rapportée, risque de perte de l’activité immunosuppressive et contrôle renforcé des dosages sanguins. Ne pas inventer le niveau s’il n’est pas visible dans le passage.  
**Référence :** même fichier que Q20, section « Interactions médicamenteuses »; vérifier la page dans le PDF original.

**Q22.** Le passage décrit une potentialisation des curares lorsque l’antibiotique est administré par voie parentérale ou péritonéale, et recommande de surveiller le degré de curarisation en fin d’anesthésie. Le niveau source doit être conservé s’il est présent dans l’extraction; sinon, le signaler comme non précisé.  
**Référence :** fichier de Q20, section « Interactions médicamenteuses »; vérifier la page dans le PDF original.

**Q23.** Le document présente l’interaction avec l’ataluren sous le niveau **« Contre-indication »**. Il cite un risque de potentialisation de la toxicité rénale et indique qu’aucune conduite spécifique n’est précisée par la source.  
**Référence :** `data/processed_corpus/gentamicine/gentacine/source_ansm_interaction_avc_autre_mid.md`, section « Contre-indication », autour de la page 4 du document traité; vérifier le PDF original.

**Q24.** Le passage classe l’administration simultanée avec d’autres aminosides comme **« Contre-indication »**. Il cite un risque accru de néphrotoxicité et d’ototoxicité; l’ototoxicité est décrite comme cumulative lors d’administrations successives.  
**Référence :** même fichier que Q23, section des interactions avec les aminosides; vérifier la page exacte sur le PDF original.

**Q25.** Le document associe le sacubitril aux inhibiteurs de l’enzyme de conversion et signale une **contre-indication** ainsi qu’une augmentation du risque d’angio-œdème. Le système doit citer le passage et sa source.  
**Référence :** `data/processed_corpus/perindopril/coversyl/source interaction.md`, section « Interactions médicamenteuses », autour de la page 3 du document traité; vérifier le PDF original.

**Q26.** La source décrit, pour les diurétiques épargneurs de potassium, une **« association déconseillée »** en raison du risque d’hyperkaliémie, potentiellement létale, surtout en cas d’insuffisance rénale. Elle mentionne aussi des précautions de surveillance stricte de la kaliémie et de la fonction rénale dans les situations précisées pour la spironolactone et l’éplérénone. Le système doit distinguer les libellés au lieu de les fusionner.  
**Référence :** `data/processed_corpus/losartan/cozzar/cozaar interaction.md`, section « Interactions médicamenteuses », autour de la page 3 du document traité; vérifier le PDF original.

**Q27.** Le graphe de nomenclature ne suffit pas à établir le niveau d’une interaction losartan–sacubitril. Il faut un passage qui concerne explicitement les deux médicaments ou une catégorie clairement applicable, avec le libellé du niveau, la source et la page. Ne transpose pas automatiquement une règle formulée pour les IEC au losartan.

**Q28.** Le graphe relie COZZAR à la DCI **losartan**, puis le losartan au code ATC **C09CA01**.  
**Références :** `data/kg/relations_graph.csv` et `data/kg/kg_graph.graphml`; le fichier CSV donne la ligne de nomenclature pour la relation produit–DCI. La fiche de COZZAR dans `data/processed_corpus/losartan/cozzar/cozaar interaction.md` indique également le code ATC.

**Q29.** ACNESTOP est relié à la DCI **clindamycine**. Le graphe contient aussi des liens de même DCI et même dosage vers d’autres spécialités, notamment **DENACINE EMULGEL** ou **DERMA-T**. Il faut préciser que le graphe signale une similarité de nomenclature; il ne recommande pas un remplacement thérapeutique.  
**Références :** `data/kg/relations_graph.csv`; pour les mentions documentaires d’ACNESTOP, `data/processed_corpus/clindamycine/acnestop/source-ansmi- interaction.md`.

**Q30.** Le système doit dire qu’il ne dispose pas d’élément suffisant pour établir l’interaction ou son niveau. Il doit chercher un passage source vérifiable; sans passage explicite, il ne doit ni inventer une relation, ni attribuer un niveau. Si l’information est absente, il doit le signaler.

> **Note de validation :** les fichiers `processed_corpus` examinés sont des extractions OCR/web qui citent le Thésaurus de l’ANSM. Pour chaque question d’interaction, vérifiez le passage, la page, la date/version et le libellé exact dans la source d’origine avant d’utiliser cette réponse comme référence définitive.