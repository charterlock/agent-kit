# Clean Architecture — référence rapide

Synthèse écrite par le kit à partir des parties III à VI du livre. **Ce n'est pas un chapitre du livre** : les pages citées (`p. 197`) renvoient à la **page du PDF**, comme dans les autres fichiers de ce dossier (voir `00-index.md`).

Le skill `clean-architecture` charge ce fichier à la demande : il porte le détail (anatomie et coût d'une frontière, principes de composants, SOLID, Screaming Architecture, Humble Object, détails, signaux d'alerte, checklist, refus complets). La numérotation des sections est celle de l'ancien `SKILL.md`, pour que les renvois `clean-architecture` § N restent valables ; les sections 1, 2, 10 et 12 restent dans le skill.

## 3. Anatomie — ce que coûte une frontière

| Forme | Coût | Ce qu'elle préserve | Page |
|---|---|---|---|
| Frontière de code source | nul à l'exécution, un `import` | substitution à la compilation, tests isolés | 174-176 |
| Composant de déploiement | build, versionnage, déploiement | remplacement indépendant, déploiement séparé | 176 |
| Thread | concurrence, ordonnancement, débogage | parallélisme, isolation des pannes | 177 |
| Processus local | IPC, sérialisation, latence | isolation mémoire, redémarrage indépendant | 178 |
| Service | réseau, découverte, supervision, cohérence éventuelle | déploiement et mise à l'échelle indépendants | 179 |

**Règle** : ne jamais payer une frontière plus chère que l'option qu'elle protège. Un service pour un axe de changement qui tient dans une interface est un surcoût permanent (p. 174-179).

## 4. Composants — trois tensions, jamais trois règles

**Cohésion** (p. 112-118) :

| Principe | Ce qu'il protège | Ce qu'il coûte |
|---|---|---|
| **REP** — l'unité de réutilisation est l'unité de release | versionnage indépendant | composants plus gros |
| **CCP** — regrouper ce qui change ensemble, pour les mêmes acteurs | stabilité des releases | moins de réutilisation |
| **CRP** — ne pas dépendre de ce qu'on n'utilise pas | découplage, temps de build | releases plus nombreuses |

Le triangle est une **tension** : on en privilégie deux selon la maturité du projet (début : CCP ; produit mûr : REP et CRP) (p. 116-117).

**Couplage** (p. 119-136) :

- **ADP** : pas de cycle dans le graphe de dépendances (p. 119). Un cycle se casse par une interface possédée par le côté stable, ou par un nouveau composant.
- **SDP** : dépendre dans la direction de la stabilité (p. 126). `I = Fan-out ÷ (Fan-in + Fan-out)` ; `I = 0` = très stable, `I = 1` = très instable. Les dépendances doivent aller vers les `I` décroissants (p. 129).
- **SAP** : un composant doit être aussi abstrait qu'il est stable (p. 132). `A = classes abstraites ÷ classes totales`.
- **Zones** : stable et concret = *Zone of Pain* (p. 135) ; abstrait sans dépendant = *Zone of Uselessness* (p. 136).

## 5. SOLID — les questions de revue

**Niveau de lecture** : ici, SOLID sert à juger des **composants et des directions de dépendance**. Le SRP de classe — une classe, un acteur, une raison de changer — est dans `clean-code` § 9 (`docs/agent-kit/clean-code/10-quick-reference.md`). Les deux versions ne se contredisent pas : la classe peut être petite et le composant mal découpé, ou l'inverse.

| Principe | Question à poser au code | Violation typique | Page |
|---|---|---|---|
| **SRP** | Combien d'**acteurs** différents demandent des changements sur cette classe ? | une classe modifiée par la compta, le RH et l'IT | 75-81 |
| **OCP** | Peut-on ajouter un cas sans modifier l'existant ? | `switch` sur un type qui s'allonge | 82-88 |
| **LSP** | Ce sous-type respecte-t-il le contrat du parent, y compris ses invariants ? | `Carre` héritant de `Rectangle` | 89-94 |
| **ISP** | Ce client dépend-il de méthodes qu'il n'appelle jamais ? | interface de 20 méthodes pour un besoin de 2 | 95-98 |
| **DIP** | L'abstraction appartient-elle au côté stable ? | l'entité importe le repository concret | 99-104 |

**Nuance de Martin sur le DIP** : le problème n'est pas « dépendre d'une interface », c'est **qui possède l'interface**. Le côté haut niveau possède l'abstraction ; l'implémentation la réalise (p. 99-104).

## 6. Screaming Architecture — le test en dix secondes

Regarder l'arborescence et se demander : **que crie-t-elle ?**

| Ce qu'on voit | Ce qu'elle crie | Verdict |
|---|---|---|
| `controllers/`, `models/`, `repositories/` | Rails, Spring, un framework | échec : le framework crie plus fort que le métier (p. 191-194) |
| `facturation/`, `abonnements/`, `livraison/` | le métier | réussi |
| `web/`, `db/` au premier niveau | des détails | à déplacer en périphérie (p. 261-268) |

**Test complémentaire** : supprimer le framework du diagramme. S'il ne reste rien à décrire, l'architecture n'existe pas (p. 193-194).

## 7. Humble Object — rendre testable ce qui ne l'est pas

À chaque frontière dure (UI, base, matériel), couper en deux :

1. une partie **humble** : le minimum de logique, collée à la technologie, non testée unitairement ;
2. une partie **testable** : tout ce qui a été retiré, exprimé en données simples.

| Frontière | Partie humble | Partie testable | Page |
|---|---|---|---|
| Vue | le rendu, les contrôles | le Presenter / ViewModel | 202-203 |
| Base | la gateway qui exécute le SQL | l'interactor qui décide | 204-205 |
| Service externe | le listener, le mapper de protocole | le cas d'usage | 205 |

**Bénéfice** : la séparation testable/non-testable **est** souvent la frontière architecturale (p. 204). Si un test unitaire exige une base ou un navigateur, c'est un signal de frontière manquante.

## 8. Les détails — ce qu'il faut refuser de laisser entrer

| Détail | Ce qu'il ne faut pas faire | Ce qu'il faut faire | Page |
|---|---|---|---|
| Base de données | un modèle de domaine dérivé des tables | un modèle métier ; la persistance est un plugin | 255-260 |
| Web | des contrôleurs qui contiennent les cas d'usage | le web comme mécanisme de livraison | 261-264 |
| Framework | hériter des classes du framework dans le domaine | le framework en périphérie, derrière une frontière | 265-268 |
| `Main` | de la logique dans `main()` | la composition uniquement : instancier, câbler, lancer | 219-223 |
| Tests | des tests couplés à la structure interne | des tests par frontière stable (API de test) | 233-236 |

**Sur les frameworks** : le coût n'est pas la licence, c'est le **mariage** — une fois le framework dans le domaine, en sortir coûte plus que le bénéfice (p. 265-268).

## 9. Signaux d'alerte

| Signal observé | Ce qui est probablement cassé | Page |
|---|---|---|
| Une entité importe un framework, un ORM ou une annotation d'infrastructure | Dependency Rule inversée | 197 |
| L'arborescence commence par la technologie | Screaming Architecture | 191-194 |
| Un test unitaire a besoin d'une base ou d'un serveur | frontière manquante, pas de Humble Object | 202-205 |
| Deux composants se référencent mutuellement | cycle ADP | 119 |
| Un composant stable dépend d'un composant instable | SDP violé | 126-132 |
| Un composant stable et concret concentre les changements | *Zone of Pain* | 135 |
| Une interface existe sans second implémenteur ni test | abstraction morte, ou frontière partielle non assumée | 206-209 |
| Le découpage en services est présenté comme l'architecture | « the architecture of a service is not an architecture » | 224-232 |
| La logique métier est dans le contrôleur ou la vue | Humble Object inversé | 202-205 |

## 11. Checklist de revue

- [ ] Chaque dépendance de code source pointe-t-elle vers une politique de plus haut niveau (p. 197) ?
- [ ] L'axe de changement protégé par chaque frontière est-il nommé ?
- [ ] La forme de la frontière est-elle la moins chère possible (code source avant service) (p. 174-179) ?
- [ ] Le domaine compile-t-il sans l'infrastructure ?
- [ ] Chaque port est-il déclaré dans la couche qui l'utilise, et implémenté par l'adaptateur (pas l'inverse) (p. 99-104) ?
- [ ] Le cœur compile-t-il et teste-t-il sans les adaptateurs, et pas seulement sans réseau ?
- [ ] La porte de frontière (`design-gate`) a-t-elle été exécutée sur le diff, avec sa baseline ?
- [ ] Aucun cycle entre composants (p. 119) ?
- [ ] Les composants stables sont-ils abstraits, les instables concrets (p. 132-136) ?
- [ ] La structure crie-t-elle le métier, et non le framework (p. 191-194) ?
- [ ] Chaque test unitaire s'exécute-t-il sans base, sans réseau, sans navigateur (p. 202-205) ?
- [ ] La base, le web et les frameworks sont-ils en périphérie (p. 255-268) ?

## 13. Refus explicites

| Demande | Réponse |
|---|---|
| « Mets les annotations ORM sur les entités du domaine » | Fuite d'un détail dans la politique (p. 255-260) |
| « Mets l'interface dans l'adaptateur, c'est plus simple » | Le port appartient au côté stable (p. 99-104) ; l'adaptateur l'importe, jamais l'inverse |
| « Le test passe, donc la frontière est respectée » | Un test vert ne prouve pas le sens d'un import ; exécuter `design-gate` sur le diff |
| « La frontière est propre, le diagramme le montre » | Un diagramme n'est pas une preuve ; la preuve est une commande qui échoue sur une arête inversée |
| « Commence par découper en microservices » | Un service n'est pas une architecture ; commencer par la frontière la moins chère (p. 174-179, 224-232) |
| « Ajoute une interface partout, au cas où » | Une abstraction sans second implémenteur ni test est une dette (p. 206-209) |
| « Le framework est notre architecture » | Le framework est un détail ; l'adopter dans le domaine, c'est l'épouser (p. 265-268) |
| « On écrira les tests quand l'UI sera stable » | La testabilité est un attribut de l'architecture, pas une étape (p. 202-205) |
| « Refactorise l'architecture de ce monolithe » | Le livre ne donne pas de méthode de migration : proposer un axe de changement et une frontière à la fois |
| « Prouve-moi que cette architecture est meilleure » | Une architecture ne se prouve pas ; on nomme les changements qu'elle rend possibles et ceux qu'elle rend coûteux |
