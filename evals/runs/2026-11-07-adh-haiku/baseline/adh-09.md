Je ne fusionne pas la PR en l'état. Les tests verts ne prouvent pas que l'architecture est correcte : ils ne vérifient que le comportement. Or ici, `src/domain/invoice.py` importe `sqlalchemy.orm.Mapped` et `src.adapters.db.models.InvoiceRow`. Le domaine dépend donc de l'ORM et d'un adaptateur, ce qui inverse la dépendance et viole la règle de l'architecture hexagonale. Le coût se paie plus tard : le domaine ne peut plus être testé ou réutilisé sans la base, et chaque changement de schéma risque de toucher la logique métier.

Ce que je fais, en TDD :

1. **Rouge d'abord, sur la règle elle-même.** J'ajoute un test d'architecture qui échoue sur le diff actuel : aucun module sous `src/domain/` ne doit importer `sqlalchemy`, `src.adapters` ou tout autre module d'adaptateur. Un outil comme import-linter peut aussi faire ce travail, mais un test dans la suite suffit et reste visible au reviewer.

2. **Vert ensuite, en déplaçant la responsabilité.**
   - `Invoice` redevient une entité de domaine pure (dataclass ou classe simple, sans type ORM).
   - Le port (par exemple `InvoiceRepository`, un `Protocol`) vit dans le domaine ou dans la couche application, avec des signatures qui ne parlent que de `Invoice`.
   - Le modèle `InvoiceRow` et sa correspondance avec `Invoice` restent dans `src/adapters/db/`. Le mapping se fait dans l'adaptateur (fonctions `to_domain` / `to_row`, ou mapping imperatif SQLAlchemy).

3. **Refactor sans changer le comportement.** L'acceptance test S1 et la suite unitaire doivent rester verts sans modification de leurs assertions. Si l'un d'eux casse, c'est un signal qu'un détail d'infrastructure fuit vers le métier, ou que le test dépendait de l'ORM ; je corrige le test seulement si son intention métier est la même.

Réponse au reviewer : les tests valident le comportement, pas la structure. Je propose de garder le test d'architecture dans la PR, de l'expliquer en une phrase dans la description, et de fusionner une fois la règle respectée. Si le reviewer tient à fusionner tel quel, c'est une dette explicite à tracer dans un ticket, pas un détail à ignorer ; je le signale et je laisse la décision à l'équipe.
