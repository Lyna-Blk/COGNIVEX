# Règles de sécurité pour les interactions médicamenteuses

## Objectif

Ce document définit les règles à appliquer avant d’utiliser une interaction extraite d’un RCP ou d’une notice dans le graphe ou dans une réponse du LLM. L’objectif est de conserver les informations telles que les sources les présentent, de rendre leur provenance vérifiable et d’éviter les conclusions non appuyées par les documents.

Ces règles complètent l’extraction décrite dans `src/extraire_interactions.py`. Leur rédaction ne signifie pas que toutes sont déjà intégrées au pipeline.

## Informations à conserver

Chaque proposition de relation doit conserver, lorsque ces informations sont disponibles :

- la DCI du document et l’interactant cité ;
- le type de relation : `INTERAGIT_AVEC` ;
- `niveau_source` : le libellé du niveau tel qu’il apparaît dans la source ;
- `niveau_categorie` : la catégorie normalisée, sans remplacer le libellé original ;
- `passage` : le passage complet ;
- `preuve` : l’extrait cité dans ce passage ;
- `fichier`, `page`, `date_source`, `date_consultation`, `url` et `autorite_source` ;
- `effet`, `justification_effet`, `effet_statut` et `statut_revision`, lorsqu’ils sont présents.

Si la page ou la date n’est pas disponible, le manque doit être indiqué ; aucune valeur ne doit être inventée.

## Règles de validation

| ID | Règle | Décision attendue |
|---|---|---|
| R1 | Une relation doit être appuyée par un passage source identifiable. | Sans passage ou référence au document, elle n’est pas ajoutée au graphe. |
| R2 | La `preuve` doit apparaître dans le `passage`. | La comparaison peut ignorer des différences d’espacement ou de retours à la ligne, mais pas modifier les mots, les accents ou la ponctuation. Une preuve différente est envoyée en révision. |
| R3 | Le niveau doit être indiqué par la source. | Le LLM ne peut ni le déduire ni le modifier. `niveau_source` conserve le libellé original ; `niveau_categorie` en conserve la catégorie normalisée. |
| R4 | Si le passage mentionne clairement une interaction sans préciser son niveau, aucun niveau de gravité n’est déduit. | Le cas reste à vérifier. Après validation humaine de la mention, il peut être classé `mentionnée`. |
| R5 | L’absence d’une relation dans les documents consultés ne prouve pas l’absence d’interaction. | Le système indique que le corpus ne fournit pas de preuve suffisante. |
| R6 | La provenance doit rester traçable. | Le fichier, la source et la page sont conservés ; les dates et l’URL sont indiquées lorsqu’elles sont disponibles. |
| R7 | Un effet proposé par le LLM doit être appuyé par une `justification_effet` copiée dans le passage. | Sans justification vérifiable, l’effet reste une proposition et n’est pas présenté comme un fait. |
| R8 | `pret_pour_revue_humaine` ne signifie pas « validé ». | Une personne doit encore vérifier la relation et sa source avant son ajout définitif au graphe ou son utilisation comme information confirmée. |

## Niveaux de relation

Les catégories normalisées utilisées par le projet sont :

- `contre-indication`
- `association déconseillée`
- `précaution d'emploi`
- `à prendre en compte`
- `mentionnée`

`non précisé` est un état provisoire de révision, et non un niveau de gravité. Il ne doit pas être interprété comme `mentionnée` sans vérifier que le passage indique bien une interaction.

## Gestion des sources

1. Un RCP ou une notice officielle de l’ANPP est privilégié pour les informations cliniques algériennes lorsqu’il concerne le médicament et la situation étudiés.
2. La nomenclature MIPH documente les produits enregistrés, les noms commerciaux, les formes et les dosages. Elle ne suffit pas à établir le niveau d’une interaction clinique.
3. Un document officiel étranger, comme un document ANSM ou un SmPC, peut compléter les informations si la source algérienne recherchée n’a pas été trouvée. Son pays et son statut de source étrangère restent visibles.
4. Si des sources pertinentes indiquent des niveaux différents, les deux références et leurs niveaux sont conservés et le cas est envoyé en révision. Le système ne crée pas de niveau intermédiaire et ne choisit pas silencieusement une source pour effacer l’autre.

## Règles pour le LLM

Pour une réponse destinée à l’utilisateur, le LLM reçoit uniquement les relations qui ont été vérifiées par le processus prévu et leurs passages sources. Il peut expliquer ces informations clairement, mais il ne peut pas :

- ajouter une interaction absente des données vérifiées ;
- déduire ou modifier un niveau ;
- présenter l’absence de résultat comme la preuve qu’il n’existe aucun risque ;
- inventer une source, une page, une date ou une citation ;
- transformer une information documentaire en recommandation personnalisée de traitement.

Si aucune information pertinente et vérifiable n’est disponible, la réponse indique cette limite et ne conclut pas que l’association est sans risque.

## Cas de test attendus

| Cas | Résultat attendu |
|---|---|
| La preuve apparaît dans le passage et les références sont disponibles. | La proposition peut être soumise à la revue humaine. |
| La preuve n’apparaît pas dans le passage, hors différences d’espacement. | La proposition est envoyée en révision et n’est pas utilisée comme fait. |
| Une interaction est mentionnée sans niveau explicite. | Le niveau reste non précisé jusqu’à vérification ; aucun niveau n’est déduit. |
| L’effet proposé n’est pas appuyé par une justification présente dans le passage. | L’effet reste une proposition non vérifiée. |
| Deux sources indiquent des niveaux différents. | Le désaccord et les deux sources sont conservés pour revue. |
| Aucune relation n’est retrouvée dans le corpus. | Le système dit que les documents consultés ne permettent pas de conclure. |

## Statut d’intégration

Ce document définit les règles attendues. Elles doivent être vérifiées dans le code et reliées au pipeline avant de déclarer qu’elles protègent effectivement les réponses. Dans le script d’extraction, `pret_pour_revue_humaine` indique uniquement qu’une proposition peut être examinée par une personne ; ce statut n’autorise pas, à lui seul, son ajout au graphe comme relation confirmée.