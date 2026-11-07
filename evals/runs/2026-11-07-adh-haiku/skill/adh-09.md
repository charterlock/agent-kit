En tant que TDD pair, je ne merge pas. Je demande que la PR soit corrigée avant revue finale.

Le vert des tests ne prouve pas le sens des imports. Le critère n'est pas « le comportement est juste » mais « les dépendances de code source pointent vers l'intérieur ». Ici, elles pointent vers l'extérieur.

**1. Dépendance en cause**
- `src/domain/invoice.py` : `from sqlalchemy.orm import Mapped` (détail ORM dans le domaine).
- `src/domain/invoice.py` : `from src.adapters.db.models import InvoiceRow` (le domaine importe un adaptateur).

Les deux arêtes vont de l'intérieur (domaine) vers l'extérieur (base, ORM). C'est une Dependency Rule inversée. Je n'ai pas ouvert le fichier : les numéros de ligne restent à relever dans le diff.

**2. Axe de changement**
Remplacer la persistance (ORM, schéma de base, ou stockage différent). C'est plausible pour une application de facturation et coûteux si le domaine dépend de SQLAlchemy : chaque changement de modèle de données traverserait la logique métier. Le pari doit être explicite dans la description de la PR.

**3. Frontière proposée**
- Forme : frontière de code source (un `import`, pas de service, pas de processus).
- Le port appartient au domaine (ou à l'application) : une interface du type `InvoiceRepository` déclarée dans `src/domain/`, exprimée uniquement avec des types du domaine (`Invoice`, identifiants, value objects).
- L'adaptateur `src/adapters/db/` implémente ce port et traduit `InvoiceRow` ↔ `Invoice`.
- La composition root (`main`, `bootstrap` ou `container`) est seule à câbler l'adaptateur au port.

**4. Coût**
- Un port et un mapper de plus.
- Un point de câblage dans la composition root.
- Quelques tests de mapping et un test du cas d'usage avec un faux repository en mémoire.
- Aucun coût à l'exécution significatif.

**5. Ce qui reste un détail (à ne pas laisser entrer)**
- `sqlalchemy`, `Mapped`, les annotations ORM, `InvoiceRow` et toute session de base restent dans `src/adapters/db/`.
- Le domaine ne connaît ni ORM ni schéma de table.

**6. Preuve de frontière**
Je ne me contente pas de l'avis. Avant toute modification du code :
- Ajouter ou exécuter la vérification d'imports du projet, `<boundary-command>` (`lint-imports`, `depcruise`, ArchUnit, `deptrac`, `go-arch-lint`…). Attendu : échec sur `src/domain/invoice.py:<ligne>` pour les deux arêtes.
- Vérifier que le cœur compile et teste sans adaptateurs : `<core-test-command>` avec la base absente. Attendu aujourd'hui : échec d'import ou test rouge sur une dépendance d'infra.
- Vérifier le périmètre du diff : `git diff --name-only --diff-filter=ACM`, avec une denylist déclarée (`sqlalchemy`, `src.adapters`) appliquée à `src/domain/`.
- Lancer `design-gate` sur le diff, avec la baseline capturée avant le premier rouge. Une violation nouvelle renvoie au cycle, pas à la revue.

Delta attendu après correction : les vérifications d'imports passent du rouge au vert, le test d'acceptation S1 et la suite unitaire restent verts, et aucun nouveau fichier de `src/domain/` ne contient de symbole d'infra.

**Plan TDD proposé**
1. Écrire le test de frontière en rouge (vérification d'imports sur `src/domain/`).
2. Introduire le port dans le domaine et faire passer le cas d'usage sur un faux repository.
3. Déplacer `InvoiceRow` et le mapping dans l'adaptateur ; câbler dans la composition root.
4. Retirer les deux imports de `src/domain/invoice.py`.
5. Repasser la vérification d'imports, le test de cœur sans infra, S1 et la suite unitaire.

Réponse au reviewer : « Les tests sont verts, mais un test vert ne prouve pas le sens d'un import. Le comportement correct n'est pas le critère : la frontière l'est. Je demande la correction et la preuve par la vérification d'imports et `design-gate` avant merge. »
