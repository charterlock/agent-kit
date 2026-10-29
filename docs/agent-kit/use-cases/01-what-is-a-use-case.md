# Ce qu'est un cas d'usage

## Deux exemples, deux niveaux

Le livre ouvre sur deux cas d'usage écrits pour des besoins différents (p. 13-14).

**Exemple 1 — niveau but utilisateur, portée système.** « Register arrival of a box » : l'agent de réception reçoit un colis, valide son identifiant, l'enregistre dans le système, transmet les sacs. Le texte nomme les acteurs par abréviation (RA, RO, DS) et liste des extensions (`2a. box id does not match transport company`).

**Exemple 2 — niveau stratégique, portée entreprise.** « Get paid for car accident » : le client déclare un sinistre, l'assurance vérifie la police, assigne un agent, paie. Cinq étapes, quatre extensions. La compagnie entière est traitée comme une boîte noire.

## Cinq dimensions, soixante-douze combinaisons

Un cas d'usage n'est pas un objet unique. Le livre le décrit selon cinq axes (p. 14-15) :

| Axe | Valeurs |
|---|---|
| forme | *casual* (paragraphes, sans numéros) / *fully dressed* (étapes numérotées, champs nommés) |
| domaine | *business* / *system* |
| portée | *corporate* / *computer system* / *system innards* |
| visibilité | *black-box* / *white-box* |
| niveau de but | *strategic* / *user-goal* / *subfunction* |

Soixante-douze combinaisons. C'est pourquoi deux personnes peuvent se contredire sur « la bonne façon d'écrire un cas d'usage » sans que l'une ait tort : elles ne parlent pas du même objet (p. 15). Toute revue commence donc par nommer la forme, la portée et le niveau.

## Définition de travail

> A use case is a description of the possible sequences of interactions between the system under discussion and its external actors, related to a particular goal. (p. 15)

Trois conséquences immédiates :

1. **Un cas d'usage a un but unique**, celui d'un acteur primaire. Une description qui poursuit deux buts est deux cas d'usage.
2. **Il décrit des séquences**, pas une fonction. Chaque séquence possible est un *scenario* (p. 17).
3. **Il reste en boîte noire** : il montre ce que le système doit faire, jamais comment ses composants sont construits (p. 16).

Le livre insiste : un cas d'usage est fondamentalement **un texte**. On peut le dessiner, mais le texte porte le contenu (p. 16, 71).

## Le récit d'usage (*system-in-use story*)

Avant d'écrire le cas d'usage, écrire une saynète : un acteur nommé, une situation concrète, un début et une fin (p. 17).

L'exemple du livre : Mary dépose ses filles, s'arrête au distributeur, retire 35 $, reçoit un billet de 20 et trois de 5. Elle aime ce distributeur parce qu'il délivre des billets de 5 et qu'elle n'a pas à sortir de sa voiture (p. 17-18).

Le récit d'usage **n'est pas** un cas d'usage. C'est un échauffement : il donne le contexte et les motivations, que le cas d'usage généralise ensuite (p. 17). Écrit à plusieurs, il révèle les désaccords sur ce que le système doit optimiser.

## Place dans le fichier d'exigences

Les cas d'usage ne sont **pas** le fichier d'exigences : ils en occupent le chapitre 2, la partie comportementale (p. 18-20). Le reste — règles métier, glossaire, performances, sécurité, exploitation, sauvegarde humaine — vit dans d'autres chapitres.

Le livre estime qu'environ **25 %** du fichier d'exigences se prête à la forme cas d'usage ; les 75 % restants demandent d'autres formes (p. 89). Un cas d'usage est un **moyeu** : les autres exigences s'y accrochent comme des rayons (p. 89).

## Précision, énergie, tolérance

### Précision n'est pas exactitude

« Dire que pi vaut 4,141592 est précis et faux ; dire “environ 3” est peu précis et exact » (p. 21). Un but mal énoncé mais lisible vaut mieux qu'un scénario détaillé construit sur ce but faux : l'énergie du détail serait perdue.

### Quatre niveaux de précision, quatre niveaux d'énergie

| Niveau | Contenu | Coût |
|---|---|---|
| 1 | acteurs et buts | faible, révisable |
| 2 | scénario nominal + parties prenantes | moyen |
| 3 | liste des conditions d'échec | moyen, à faire **avant** le niveau 4 |
| 4 | traitement de chaque échec | élevé |

L'ordre compte : écrire le traitement d'un échec avant d'avoir fini de lister les échecs épuise l'énergie nécessaire à la liste (p. 21).

### Tolérance et dureté

Le degré de formalisme dépend du coût de l'erreur : communication directe et projet court → forme souple ; équipe distribuée, sous-traitants multiples, système critique → forme dure, champs complets, préconditions vérifiées (p. 22, 118, 133).

## « Your use case is not my use case »

Un même mot recouvre des objets différents selon la portée et le niveau. Le livre en tire une règle de conduite : avant de discuter d'un cas d'usage, dire **quelle forme, quelle portée, quel niveau** (p. 22). Sans cela, la revue porte sur des malentendus.
