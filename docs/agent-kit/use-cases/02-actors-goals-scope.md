# Acteurs, buts et portée

## Acteur

> An actor is anything having behavior. (p. 28)

Un acteur peut être une personne, un groupe, une organisation, un logiciel, un matériel. Le mot exact serait **rôle** : « le rôle qu'une personne joue au moment où elle utilise le système » (p. 28). Le livre garde « acteur » parce que l'industrie l'a adopté.

### Quatre sortes d'acteurs

| Sorte | Rôle |
|---|---|
| le système étudié (SuD) | acteur spécial, jamais primaire ni secondaire |
| ses sous-systèmes | acteurs internes, uniquement en boîte blanche |
| l'acteur primaire | celui dont le but définit le cas d'usage |
| l'acteur secondaire | celui qui rend un service au SuD |

**Acteur primaire.** « The one and only primary actor of a use case is the external actor whose goal the use case is trying to satisfy » (p. 28). Quand celui qui déclenche n'est pas celui qui gagne, le livre préfère **celui à qui le cas d'usage apporte de la valeur**. Exemple : le service marketing exige un cas d'usage déclenché par un employé ; l'acteur primaire est le marketing, pas l'employé (p. 29).

Un déclencheur peut être **le temps** : minuit, fin de mois. Il n'y a alors pas d'opérateur ; l'acteur primaire est celui qui se soucie que le cas d'usage s'exécute (p. 29).

**Acteur secondaire.** Il fournit un service au SuD : imprimante, service web, bureau du coroner. « Secondary » ne veut pas dire « secondaire en importance » (p. 29).

### Les acteurs sont importants, puis ne le sont plus, puis le redeviennent

| Moment | Utilité des acteurs |
|---|---|
| début du recueil | brainstormer les acteurs pour trouver les buts ; caractériser les compétences des utilisateurs ; produire la liste acteur-but (p. 29-30) |
| pendant l'écriture | presque nulle : un cas d'usage sert plusieurs rôles, le nom de l'acteur primaire se dégrade en « order taker » (p. 30) |
| avant la livraison | décisive : découpage en lots, niveaux de sécurité, plan de formation (p. 30) |

Conséquence pratique : **ne pas se battre sur le nom exact de l'acteur primaire**. Se tromper coûte peu ; oublier un acteur au début coûte une partie des exigences (p. 30).

### Liste des acteurs

Deux colonnes : nom du rôle, caractérisation des compétences (p. 32). Exemple du livre : « Customer — personne entrant de la rue, capable d'utiliser un écran tactile, mais pas un GUI subtil ; peut avoir des difficultés de lecture, être myope ou daltonienne ». Le livre le classe « relativement utile, mais pas crucial » (p. 32).

## Partie prenante

> A stakeholder is someone with a vested interest in the behavior of the use case, even if they never interact directly with the system. (p. 31)

Le conseil d'administration d'une banque, le fisc, un organisme de régulation : ils ne tapent rien dans le système mais ont des intérêts à protéger. Ils **n'apparaissent pas** dans le texte du cas d'usage ; leurs intérêts se traduisent en validations, journaux et actions (p. 31).

Deux confusions à éviter :

- une partie prenante n'est pas un acteur primaire, sauf si elle interagit réellement ;
- une partie prenante n'est pas un acteur secondaire parce qu'elle « est importante » (p. 31).

## Portée fonctionnelle et portée de conception

| Portée | Question | Outil |
|---|---|---|
| fonctionnelle | quelles fonctions livre-t-on ? | liste de buts marqués *in* / *out* (p. 33) |
| de conception | quelle est l'étendue du système à concevoir ? | étiquette de portée sur chaque cas d'usage (p. 33-34) |

La liste *in/out* est une technique de discussion : on liste les sujets, chacun coche *in* ou *out*, et l'on découvre que le désaccord est souvent total sur un point précis (p. 33).

### Trois portées nommées

| Portée | Signification |
|---|---|
| *Corporate* / organisation | l'entreprise entière, boîte noire, face à un acteur externe (p. 35) |
| *System* | le matériel/logiciel à concevoir ; tout le reste est dehors (p. 35) |
| *Subsystem* | l'intérieur du système, ouvert volontairement (p. 35) |

Le livre raconte l'erreur classique : une soumission chiffrée où l'imprimante avait été supposée dans le périmètre. Elle était hors portée, et l'interface réelle — bandes magnétiques, deux jours de traitement par lots — changeait l'estimation d'un facteur 2 (p. 34).

**Règle** : étiqueter chaque cas d'usage avec sa portée. Sans étiquette, un auteur pense à l'entreprise, l'autre au client, un troisième au serveur (p. 34).

Le livre recommande d'écrire **au moins un cas d'usage de portée entreprise** : il montre la valeur pour un acteur externe et relie les cas d'usage système (p. 35).

## Niveaux de but

Les buts s'emboîtent : obtenir un contrat → déjeuner → retirer de l'argent → faire lire sa carte → trouver la fente (p. 46). Il faut choisir un niveau, et le dire.

### Trois niveaux suffisent

| Niveau | Couleur | Définition | Test |
|---|---|---|---|
| **but utilisateur** | bleu, *sea level* | le but du travail de l'acteur primaire | une personne, un lieu, un moment (2 à 20 min) ; « puis-je aller déjeuner ? » ; « puis-je demander une augmentation si j'en fais beaucoup ? » (p. 47) |
| **stratégique** | blanc | plusieurs buts utilisateur | heures, jours, mois, années ; contexte, séquence de vie, table des matières (p. 48) |
| **sous-fonction** | indigo | nécessaire pour accomplir un but utilisateur | inclus seulement au besoin (p. 49) |

« Noir » désigne ce qui est si bas niveau qu'il ne faut pas l'écrire comme cas d'usage (p. 49).

### Le niveau bleu est le niveau décisif

« Log on » n'est pas un but utilisateur : le faire 43 fois de suite ne satisfait pas la responsabilité du poste. « Register a new customer » en est un (p. 47).

La liste des buts bleus est **la** description courte du système : elle sert à prioriser, livrer, répartir les équipes, estimer (p. 47). Le livre cite Jacobson : « un très grand système peut avoir sept cas d'usage » — il parle des cas stratégiques (p. 49).

### Le dégradé

| Cas d'usage | Ses étapes |
|---|---|
| blanc | blanc ou bleu |
| bleu | indigo |
| indigo | indigo ou noir |

La frontière est *sea level* (p. 50). Exception : un cas bleu peut en appeler un autre — « Rent a Video » contient « Set up a Membership » quand l'adhésion se fait en passant (p. 50).

### Formuler un but

Forme active : **verbe + objet direct**. « Get a quote », « Buy a policy ». Le gérondif (« Getting a quote ») est équivalent ; choisir une forme pour le projet et ne plus y revenir (p. 51).

## Liste acteur-but

Deux colonnes, parfois trois : acteur, but de niveau bleu, priorité. Parfois : déclencheur, complexité (p. 53).

> I cannot overstate the importance of producing this list. (p. 54)

C'est le point de négociation entre le représentant des utilisateurs, le sponsor financier et l'équipe de développement : court, lisible, porteur des arbitrages. Les buts doivent être **de niveau bleu** (p. 54).
