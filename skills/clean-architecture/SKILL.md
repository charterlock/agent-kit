---
name: clean-architecture
description: Dependency Rule et frontières de composants — sens des dépendances, vocabulaire hexagonal, preuves de frontière dans un diff. Quand on trace une frontière ou qu'un module dépend d'un détail.
---

# Clean Architecture — décider des dépendances

Référence complète : `docs/agent-kit/clean-architecture/` (ch. 1-34 + annexe A). **Détail à la demande** : `docs/agent-kit/clean-architecture/09-quick-reference.md` (§ 3 coût des frontières, § 4 composants, § 5 SOLID, § 6-9 Screaming, Humble Object, détails, signaux, § 11 checklist, § 13 refus complets). La numérotation des sections est conservée.

**Périmètre** : les **frontières entre composants** et le **sens des dépendances**. Le SRP de classe est dans `clean-code` ; les contextes métier dans `ddd-strategic` ; les couches d'un modèle DDD dans `ddd-tactical` ; la persistance dans `enterprise-persistence`. Ne pas confondre une classe trop grosse (`clean-code`) avec une frontière manquante (ici). Ce skill donne un **critère unique** — le sens des dépendances — et l'**économie** de chaque frontière : une architecture proposée sans son coût est incomplète.

## 1. Les quatre invariants

1. **Design et architecture sont la même chose** (p. 27-28).
2. **La Dependency Rule** : « Source code dependencies must point only inward, toward higher-level policies » (p. 197). Rien dans un cercle interne ne connaît un cercle externe.
3. **L'architecture est passive** : elle rend possibles développement, déploiement, fonctionnement, maintenance ; elle laisse des options ouvertes aussi longtemps que possible (p. 142).
4. **Tout le reste est un détail** : la base (p. 255), le web (p. 261), les frameworks (p. 265), et `Main` (p. 219).

**Interdit immédiat** : un `import` de framework dans une entité, une annotation ORM sur une règle métier, un `HttpRequest` dans un cas d'usage, un type de base traversant une frontière. Un modèle DDD qui importe l'infrastructure est mal implémenté. `outside-in-tdd` obtient les « ports and adapters » (GOOS, p. 48) ; ce skill juge s'ils sont au bon endroit et ce qu'ils coûtent.

## 2. Arbre de décision — faut-il tracer une frontière ?

```
1. Quel changement doit rester possible ? Nommer le changement, pas la technologie.
2. Est-il probable ET coûteux ? (p. 161-164)
   ├─ non → ne pas tracer : la frontière coûte plus qu'elle ne protège.
   └─ oui → continuer.
3. La dépendance pointe VERS le côté qui garde l'option (p. 180-184).
4. Quelle anatomie suffit ? Commencer par la moins chère : source < composant <
   thread < processus < service (p. 174-179, ref. § 3). Jamais une frontière plus
   chère que l'option qu'elle protège.
5. Qui possède l'interface ? Le côté stable, jamais l'implémentation (p. 99-104).
6. Le code compile-t-il si l'on supprime l'implémentation externe ? Sinon, la
   frontière est traversée à l'envers.
```

Une frontière sans axe de changement nommé est de la complexité accidentelle. Une frontière partielle (interface sans implémentation séparée, façade) est un **pari explicite** (p. 206-209).

## 10. Vocabulaire hexagonal et preuves de frontière

**Trois couches, un seul sens.** Le **domaine** (entités, VALUE OBJECTS, invariants, ports du domaine) et l'**application** (cas d'usage, ports de sortie) forment l'**inside** ; les **adaptateurs** (HTTP, CLI, UI, base, messaging, API tierce) forment l'**outside**. Un **port** est possédé par l'intérieur ; un **adaptateur** l'implémente. Un adaptateur **primaire** (*driving*) appelle l'application ; un **secondaire** (*driven*) est appelé par elle. La **composition root** (`main`, `bootstrap`) est le seul endroit qui connaît les deux côtés.

**Dans une revue** : un `import` d'adaptateur dans le domaine est une Dependency Rule inversée, même si le test passe. Un port déclaré dans l'adaptateur a le mauvais propriétaire (p. 99-104). Un domaine qui ne compile pas sans l'infrastructure n'a pas de frontière : il a un dossier.

**Quatre preuves observables dans un diff** — contrat complet : `docs/agent-kit/boundaries.md` :

| Preuve | Commande | Échec observable |
|---|---|---|
| Sens des imports | `<boundary-command>` du projet (`lint-imports`, `depcruise`, ArchUnit, `deptrac`, `go-arch-lint`…) | arête intérieur → extérieur, `fichier:ligne` |
| Provenance du port | règle « port owner » du même outil, ou chemin + import | port dans l'adaptateur, ou adaptateur importé par le domaine |
| Cœur sans infrastructure | `<core-test-command>` avec adaptateurs absents ou non démarrés | import error, ou test rouge sur un domaine qui atteint l'infra |
| Périmètre du diff | `git diff --name-only --diff-filter=ACM` + denylist déclarée | un fichier interne modifié contient un symbole d'infra |

**Une porte, pas un avis.** Le nœud `design-gate` s'exécute entre `tdd-pair` et `code-reviewer` ; il compare le diff à la **baseline** capturée avant le premier rouge. Une violation nouvelle renvoie au cycle, pas à la revue. La porte ne prouve pas que la frontière est bien choisie : c'est la décision de ce skill (axe de changement et coût).

## 12. Format de réponse attendu

1. **Dépendance en cause** — la ligne ou la flèche de composant, avec le fichier.
2. **Axe de changement** — ce qu'on veut pouvoir changer, et sa probabilité.
3. **Frontière proposée** — sa forme et qui possède l'interface.
4. **Coût** — indirections, câblage, tests, build ou déploiement.
5. **Ce qui reste un détail** — ce qu'on refuse de laisser entrer.
6. **La preuve** — la `<boundary-command>` qui échoue sur une arête inversée, le test qui s'exécute sans l'infrastructure, le delta par rapport à la baseline.

## Refus

- « Le test passe, donc la frontière est respectée » : un test vert ne prouve pas le sens d'un import ; exécuter `design-gate` sur le diff.
- « Mets les annotations ORM sur les entités » : un détail dans la politique (p. 255-260).
- « Commence par des microservices » : un service n'est pas une architecture ; la frontière la moins chère d'abord (p. 174-179, 224-232).

Liste complète : `09-quick-reference.md` § 13.
