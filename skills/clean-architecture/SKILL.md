---
name: clean-architecture
description: Dependency Rule et frontières de composants selon Robert C. Martin — dans quel sens vont les dépendances, vocabulaire hexagonal (domaine, application, adaptateurs, ports), preuves de frontière observables dans un diff, REP, CCP, CRP, ADP, SDP, SAP, SOLID au niveau architecture, Screaming Architecture, Humble Object, base et frameworks comme détails. Use when judging a dependency direction, deciding where to draw a component boundary in code, naming domain/application/adapter layers, proving a boundary in a diff, reviewing a project structure, or when a change is blocked because a module depends on a detail. Pour le code au niveau classe et fonction, clean-code ; pour le HLD et sa documentation, architecture-practice ; pour les contextes métier, ddd-strategic.
---

# Clean Architecture — décider des dépendances

Référence complète : `docs/agent-kit/clean-architecture/` (8 fichiers, ch. 1-34 + annexe A).

**Périmètre** : ce skill possède les **frontières entre composants** et le **sens des dépendances**. Le SRP y est traité au niveau composant/architecture ; la version classe/fonction est dans `clean-code`. Les contextes métier et leur carte sont dans `ddd-strategic`. Les couches d'un modèle DDD sont dans `ddd-tactical` ; les mécanismes de persistance (mapping, unité de travail, verrous) sont dans `enterprise-persistence`. Ne pas confondre une classe trop grosse (`clean-code`) avec une frontière architecturale manquante (ici).

**Règle de lecture** : ce skill ne vend pas des couches. Il donne un **critère unique** — le sens des dépendances — et l'**économie** de chaque frontière. Une réponse qui propose une architecture sans nommer ce qu'elle coûte est incomplète.

## 1. Les quatre invariants

1. **Design et architecture sont la même chose.** Il n'y a pas d'un côté les décisions nobles et de l'autre le code (p. 27-28).
2. **La Dependency Rule** : « Source code dependencies must point only inward, toward higher-level policies » (p. 197). Rien dans un cercle interne ne connaît un cercle externe.
3. **L'architecture est passive.** Elle ne fait pas fonctionner le système : elle rend possibles le développement, le déploiement, le fonctionnement et la maintenance (p. 142). Son but : « leave as many options open as possible, for as long as possible » (p. 142).
4. **Tout le reste est un détail** : la base (p. 255), le web (p. 261), les frameworks (p. 265), et le `Main` lui-même — « the ultimate detail » (p. 219).

**Ce que cela interdit immédiatement** : un `import` de framework dans une entité, une annotation ORM sur une règle métier, un `HttpRequest` dans un cas d'usage, un type de base de données traversant une frontière.

**Articulation avec DDD** : `ddd-strategic` décide quels contextes existent ; `ddd-tactical` décrit les couches du modèle ; ce skill décide dans quel sens les dépendances traversent ces couches. Un modèle DDD qui importe l'infrastructure est un modèle mal implémenté, pas une variante acceptable.

**Articulation avec GOOS** : `outside-in-tdd` nomme cette forme « ports and adapters » (GOOS, p. 48) et l'obtient en écrivant le test d'acceptation avant la structure. La décision de frontière reste ici : GOOS décrit comment la frontière émerge, ce skill juge si elle est au bon endroit et ce qu'elle coûte.

## 2. Arbre de décision — faut-il tracer une frontière ?

```
1. Quel changement doit rester possible ? Nommer le changement, pas la technologie.
   (« changer d'UI », « remplacer la base », « tester sans réseau »)
2. Ce changement est-il probable ET coûteux ? (p. 161-164)
   ├─ non  → ne pas tracer. La frontière coûte plus qu'elle ne protège.
   └─ oui  → continuer.
3. De quel côté a-t-on besoin de l'option ?
   → la dépendance pointe VERS le côté qui garde l'option (p. 180-184)
4. Quelle anatomie suffit ? (voir § 3) — commencer par la moins chère.
5. Qui possède l'interface ? Le côté stable, jamais l'implémentation (p. 99-104).
6. Vérifier : le code compile-t-il si l'on supprime l'implémentation externe ?
   Si non, la frontière est traversée à l'envers.
```

**Test de Martin** : la frontière se justifie par l'axe de changement qu'elle protège. Une frontière sans axe de changement nommé est de la complexité accidentelle (p. 161-164).

**Frontières partielles assumées** (p. 206-209) : on peut sauter la dernière étape (interface sans implémentation séparée), utiliser une frontière unidimensionnelle, ou une façade. C'est un **pari explicite**, pas un oubli.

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

**Niveau de lecture** : ici, SOLID sert à juger des **composants et des directions de dépendance**. Le SRP de classe — une classe, un acteur, une raison de changer — est dans `clean-code` § 9. Les deux versions ne se contredisent pas : la classe peut être petite et le composant mal découpé, ou l'inverse.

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

## 10. Vocabulaire hexagonal et preuves de frontière

**Trois couches, un seul sens.** Le **domaine** (entités, VALUE OBJECTS, invariants, ports
du domaine) et l'**application** (cas d'usage, orchestration, ports de sortie) forment
l'**inside** ; les **adaptateurs** (HTTP, CLI, UI, base, messaging, API tierce) forment
l'**outside**. Un **port** est possédé par l'intérieur ; un **adaptateur** l'implémente et
traduit entre le modèle et la technologie. Un adaptateur **primaire** (*driving*) appelle
l'application ; un adaptateur **secondaire** (*driven*) est appelé par elle. La
**composition root** (`main`, `bootstrap`, `container`) est le seul endroit qui connaît les
deux côtés et câble les adaptateurs aux ports.

**Ce que cela change dans une revue** : un `import` d'adaptateur dans le domaine est une
Dependency Rule inversée, même si le test passe. Un port déclaré dans l'adaptateur est une
interface au mauvais propriétaire (p. 99-104). Un domaine qui ne compile pas sans
l'infrastructure n'a pas de frontière : il a un dossier.

**Quatre preuves observables dans un diff** — contrat complet dans
`docs/agent-kit/boundaries.md` :

| Preuve | Commande | Échec observable |
|---|---|---|
| Sens des imports | `<boundary-command>` du projet (`lint-imports`, `depcruise`, ArchUnit, `deptrac`, `go-arch-lint`…) | arête intérieur → extérieur, `fichier:ligne` |
| Provenance du port | règle « port owner » du même outil, ou chemin + import | port dans l'adaptateur, ou adaptateur importé par le domaine |
| Cœur sans infrastructure | `<core-test-command>` avec adaptateurs absents ou non démarrés | import error, ou test rouge sur un domaine qui atteint l'infra |
| Périmètre du diff | `git diff --name-only --diff-filter=ACM` + denylist déclarée | un fichier interne modifié contient un symbole d'infra |

**Une porte, pas un avis.** Le nœud `design-gate` s'exécute entre `tdd-pair` et
`code-reviewer` ; il compare le diff à la **baseline** capturée avant le premier rouge. Une
violation nouvelle renvoie au cycle, pas à la revue. La porte ne prouve pas que la frontière
est bien choisie — c'est la décision de ce skill : nommer l'axe de changement et son coût.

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

## 12. Format de réponse attendu

1. **Dépendance en cause** — la ligne de code ou la flèche de composant qui pose problème, avec le fichier.
2. **Axe de changement** — ce qu'on veut pouvoir changer, et sa probabilité.
3. **Frontière proposée** — sa forme (code source, composant, processus, service) et qui possède l'interface.
4. **Coût** — indirections, câblage, tests à écrire, temps de build ou de déploiement.
5. **Ce qui reste un détail** — ce qu'on refuse explicitement de laisser entrer.
6. **La preuve de frontière** — la commande qui échoue sur une arête inversée (`<boundary-command>`), le test qui compile ou s'exécute sans l'infrastructure, et le delta par rapport à la baseline.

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
