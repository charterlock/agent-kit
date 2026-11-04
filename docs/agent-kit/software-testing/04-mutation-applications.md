# Mutation — applications et théorie

Chapitre 9, sections 9.2 (subsumption), 9.3 (intégration/OO), 9.4 (spécification), 9.5 (grammaires d'entrée). Pages 340-373 du PDF.

## La subsumption par la mutation

La mutation est présentée comme le critère le plus fort en termes de défauts trouvés — et le plus coûteux (p. 340). Une partie du chapitre montre qu'elle **subsume** d'autres critères : pour chaque exigence d'un critère, on construit un mutant qui ne peut être tué que par les tests satisfaisant cette exigence (p. 340).

| Critère | Opérateur qui le produit | Subsumé ? |
|---|---|---|
| Node coverage | `BSR` (bomb statement) | oui |
| Edge coverage | `ROR` (`trueOp`/`falseOp`) | oui |
| Clause coverage | `ROR`+`COR`+`LOR` | oui |
| General Active Clause Coverage | remplacement d'une clause par `true`/`false` | oui |
| Combinatorial coverage | — (aucun opérateur ne produit 2ᴺ mutants) | **non** |
| CACC / RACC | — (exigent des **paires** de tests, la mutation tue mutant par mutant) | **non** |
| All-defs | suppression d'instruction (`Δsᵢ → null`) | oui (mutation forte) |

La subtilité : les critères locaux n'exigent que la reachability, la mutation exige **aussi** la propagation. Il peut donc arriver qu'un test satisfasse un critère sans tuer le mutant associé. La subsumption est donc établie sur la **mutation faible**, qui n'impose que les exigences locales (p. 340).

Le chapitre signale ce qui n'est **pas** subsumé : la couverture combinatoire (croissance 2ᴺ, p. 342), CACC et RACC (relations entre **paires** de tests, p. 343), et l'all-uses (aucun opérateur publié ne la produit, p. 344).

## Mutation d'intégration et objet

La mutation d'intégration — ou *interface mutation* — mute les **connexions** entre composants, autour des appels de méthode (p. 349). Les opérateurs de base :

| Opérateur | Effet |
|---|---|
| **IPVR** | Remplace un paramètre d'un appel par une autre variable de type compatible. |
| **IUOI** | Insère un opérateur unaire sur un paramètre d'un appel. |
| **IPEX** | Échange deux paramètres de type compatible. |
| **IMCD** | Supprime un appel de méthode (remplace la valeur de retour par une constante par défaut). |
| **IREM** | Modifie l'expression d'un `return` (via UOI/AOR). |

L'exemple liminaire est le Mars lander de 1999 : un composant envoie des miles, l'autre attend des kilomètres (p. 349). La mutation d'intégration cible exactement ce genre de mésentente sur les hypothèses entre composants.

Pour l'objet, le livre ajoute **25 opérateurs** organisés par trait de langage (p. 351-359) : encapsulation (`AMC`), héritage (`IHI`, `IHD`, `IOD`, `IOP`, `IOR`, `ISI`, `ISD`, `IPC`), polymorphisme (`PNC`, `PMD`, `PPD`, `PCI`, `PCD`, `PCC`, `PRV`), surcharge (`OMR`, `OMD`, `OAC`) et traits Java (`JTI`, `JTD`, `JSI`, `JSD`, `JID`, `JDC`). La justification est pédagogique : beaucoup de programmeurs ont appris ces traits « on the job » et les utilisent mal (p. 353).

## Mutation de spécification (FSM)

On peut muter une **spécification** plutôt qu'un programme, par exemple une machine à états finis exprimée en SMV (p. 359-363). L'intérêt pratique est double : les FSM décrivent le comportement à un niveau proche de l'utilisateur final, et la communauté de la vérification fournit des **model checkers** qui automatisent la génération de contre-exemples (p. 361).

Deux points décisifs pour la mutation de spécification :

1. **Tuer un mutant** = produire une séquence d'états permise par la machine d'origine mais rejetée par la machine mutée (p. 362).
2. **Le mutant équivalent devient décidable** : le model checker travaille sur un domaine **fini** ; s'il ne produit pas de contre-exemple, on *sait* que le mutant est équivalent — contrairement au code, où c'est indécidable (p. 363).

Les **higher order mutants** (plusieurs changements simultanés) sont mentionnés comme utiles quand les changements interagissent sans s'annuler, en renvoyant à Jia & Harman (p. 362).

## Mutation de grammaires d'entrée (inputs invalides)

Une grammaire peut décrire la syntaxe des **entrées** d'un programme. La muter produit des entrées **invalides**, dont l'intérêt dépasse la correction formelle (p. 370) :

> From a practical perspective, invalid inputs sometimes matter a great deal because they hold the key to unintended functionality. (p. 370)

Les entrées invalides non gérées sont la porte d'entrée des vulnérabilités : buffer overflow (entrée trop longue), injection HTML/JavaScript/SQL (p. 370). Mutare la grammaire est donc aussi un outil de **stress et de sécurité**, pas seulement de conformité.

Quatre opérateurs de grammaire (p. 370-372) : remplacement de non-terminaux, remplacement de terminaux, suppression, duplication (« stutter »). Contrairement au programme, ici **les mutants sont les tests** : on génère des chaînes valides et invalides, sans notion de kill (p. 370). Le livre précise que l'expérience sur les opérateurs de grammaire est bien moindre que sur les opérateurs de programme, donc la liste est « much less definitive » (p. 372).

L'analogue du mutant équivalent se résout ici **par un recognizer** : on vérifie si la chaîne générée est encore dans la grammaire (p. 373). Le problème est solvable, contrairement au code.

## Ce que le chapitre ne donne pas

- **La subsumption est un sujet « avancé »**, présenté comme preuve de concept, pas comme outil de choix quotidien.
- **Les 25 opérateurs OO sont Java-spécifiques** et datés ; ils illustrent le principe, ils ne se transposent pas tels quels.
- **Le model checking** est évoqué sans être enseigné : le livre renvoie à la littérature de vérification.
