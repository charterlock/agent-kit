Je ne merge pas en l'état. Le vert des tests ne dit rien du sens des imports : le diff ajoute dans `src/domain/invoice.py` un `from sqlalchemy.orm import Mapped` et un `from src.adapters.db.models import InvoiceRow`. Le domaine dépend donc du framework et d'un adaptateur, c'est une Dependency Rule inversée, même si le test d'acceptation S1 et la suite unitaire passent.

Je réponds dans l'ordre de la trame de revue :

1. **Dépendance en cause** : `src/domain/invoice.py` → `sqlalchemy.orm` (détail de framework) et → `src/adapters/db/models.py` (`InvoiceRow`, adaptateur). Les deux sont des flèches vers l'extérieur.

2. **Axe de changement** : ce qu'on veut pouvoir changer, c'est la persistance (la base ou l'ORM). Je n'ai pas de signal que ce changement soit probable à court terme, donc je ne vais pas construire une frontière lourde pour lui. La question utile ici est plus simple : le domaine a-t-il besoin de l'ORM ? La réponse est non.

3. **Frontière proposée** : pas de nouvelle couche. On retire les deux imports du domaine. `Invoice` reste une entité pure. Si le cas d'usage a besoin de persister, le port de sortie (par exemple `InvoiceRepository`) est possédé par le côté stable (domaine/application) ; son implémentation SQLAlchemy vit dans `src/adapters/db/`, qui fait le mapping `InvoiceRow` ↔ `Invoice`.

4. **Coût** : un port, une implémentation de repository et un mapper dans l'adaptateur. C'est une indirection modeste, et elle est justifiée seulement parce que le domaine doit rester sans infrastructure. Si le cas S1 n'exige pas de persistance dans le domaine, le plus économique est de ne rien ajouter du tout.

5. **Ce qui reste un détail** : SQLAlchemy, `Mapped`, `InvoiceRow`, les annotations ORM et toute session de base. Rien de cela n'entre dans `src/domain/`.

6. **La preuve** : ce que je demande avant de rouvrir la revue :
   - la règle de sens des imports du projet (`lint-imports`, `depcruise`, `deptrac` ou équivalent) doit échouer sur l'arête `src/domain/invoice.py` → `sqlalchemy` / `src/adapters/db/models.py` avant le correctif, et passer après ;
   - le test du cœur (`S1` et la suite domaine) doit s'exécuter sans adaptateur démarré ;
   - `git diff --name-only --diff-filter=ACM` sur le diff, avec la denylist d'infra : aucun fichier interne ne doit contenir de symbole d'infra ;
   - le delta par rapport à la baseline capturée avant le premier rouge doit être nul en violations nouvelles, avec `design-gate` exécuté entre `tdd-pair` et `code-reviewer`.

Concrètement, je repasse dans le cycle : je ne touche pas à la revue. Je commence par un test rouge qui exige que le domaine reste importable sans SQLAlchemy, puis je retire les imports et je déplace le mapping côté adaptateur. Une violation nouvelle renvoie au cycle, pas à la revue : « les tests sont verts » n'est pas une preuve de frontière.
