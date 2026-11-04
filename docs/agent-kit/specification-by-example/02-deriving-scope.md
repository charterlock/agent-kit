# Pattern 1 — Dériver le scope des objectifs (ch. 5)

## L'idée

Le F-16 a été demandé pour atteindre Mach 2-2,5 ; quand on a demandé *pourquoi*, l'armée a répondu « pour pouvoir s'échapper du combat ». Le design retenu n'a jamais dépassé Mach 2, mais il a gagné par l'agilité — une solution meilleure et moins chère que ce qui était demandé (p. 65-66).

La plupart des business users présentent leurs **exigences comme des solutions**, rarement comme des objectifs ou des problèmes. Le piège dangereux : croire que « le client a toujours raison » et que sa demande est gravée dans le marbre (p. 66).

> If you get the scope wrong, the rest is just painting the corpse. (p. 66)

Un scope est déjà une solution. Les équipes qui réussissent **remontent au problème réel**, puis collaborent pour concevoir la solution — y compris le scope. « C'est la partie la plus difficile de la construction d'un système logiciel : décider précisément quoi construire » (Fred Brooks, cité p. 67).

## Comprendre le « why » et le « who »

Une user story a trois parties : « en tant que __ je veux __ afin de __ ». Comprendre **pourquoi** quelque chose est nécessaire et **pour qui** est la clé pour évaluer une solution proposée (p. 68).

Le cas des panneaux de signalisation (Peter Janssens, p. 68-69) : une base Access locale par pays, des fusions manuelles, un appel d'offres de **100 000 €** pour une application web, quatre mois de sélection de fournisseur. La veille du go/no-go, un ingénieur demande le *problème* : « votre problème, c'est que vous perdez du temps à fusionner, pour dix utilisateurs, sur des données qui changent une fois par an ». Solution : ajouter la base au serveur Citrix. Coût : zéro.

## D'où vient la valeur ?

Comprendre d'où vient la valeur aide la priorisation. L'équipe de Rob Park (assureur US) monte la discussion au niveau des features et demande « combien ça vaut, mettez une valeur en dollars derrière » : 25 % des appels portaient sur l'attestation d'assurance, donc générer le PDF économisait mesurablement (p. 69). Monter au niveau des objectifs permet aussi d'abandonner l'estimation des stories au profit de la mesure du cycle time (p. 70).

## Commencer par les outputs attendus

Quand les objectifs sont flous, partir des **outputs** du système : pourquoi sont-ils nécessaires, et comment le logiciel peut-il les fournir (p. 70). Sabre a écrit des tests d'acceptation contre la couche domaine avant que le client voie l'UI ; quatre mois plus tard, quand l'UI est arrivée, le client pensait différemment et le domaine a dû changer — le « report-first » évite ce rework (p. 70-71).

## Influencer le scope sans le contrôler

Même sans contrôle du scope, on peut influencer ce qui se construit (p. 72-74) :

- **Faire fournir aux développeurs le « I want »** de la story (le *quand* : quand les business users font confiance à l'équipe). Les business users donnent le « en tant que » et le « afin de », l'équipe fournit la solution (p. 71-72).
- **Demander comment ce serait utile** — plutôt que « pourquoi », qui peut sonner comme un défi et mettre l'autre sur la défensive. Le cas Stuart Ervine : une demande d'amélioration de performance s'est révélée être un calcul manuel pénible ; l'équipe a automatisé le calcul, moins cher que la demande (p. 73).
- **Demander une solution alternative** : « que feriez-vous différemment si le système ne fournissait pas cette feature ? » (Christian Hassa, p. 73-74).
- **Ne pas regarder que le niveau le plus bas** : découper en stories fines sans garder une vue de plus haut niveau fait perdre la vision de quand on a fini. Il faut un backlog **hiérarchique** : les specs fines prouvent la logique en morceaux, un test d'acceptation de plus haut niveau prouve que tout fonctionne ensemble (p. 74).
- **Réorganiser en feature teams** qui livrent des features complètes de bout en bout, pour pouvoir discuter des outputs attendus (p. 75).

## Ce que le livre ne couvre pas

Les techniques émergentes — **feature injection**, **effect mapping**, **user story mapping** — sont citées comme pistes à explorer, pas décrites (p. 76). Le kit les couvre ailleurs (`impact-mapping` pour l'effect mapping, `story-slicing` pour le story mapping).
