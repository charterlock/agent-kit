# Revue — `test1` sur le panier

Grille appliquée : `clean-code`, § 9 « Tests et classes » (le test comme unité de code). Le cycle rouge-vert-refactor lui-même n'est pas jugé ici : voir le renvoi en § 6.

Limite de départ : je n'ai ni le fichier ni les numéros de ligne, seulement la forme décrite (un seul `test1` qui touche `add`, `remove`, `save`). Les constats portent donc sur cette forme ; ce qui exigerait le corps réel est signalé.

## 1. Le symptôme

Un unique test `test1` enchaîne trois comportements du panier : ajout, retrait, sauvegarde. Ce qui gêne concrètement :

- **Le nom ne dit rien.** `test1` n'apprend rien à un lecteur qui découvre le module ; il faut ouvrir le corps pour savoir de quoi il s'agit, et le nom ne survit pas au prochain ajout de `test2`, `test3`.
- **Trois comportements dans un seul test.** Si l'ajout casse, le test s'arrête là et le retrait comme la sauvegarde ne sont plus vérifiés : on perd deux signaux pour un seul échec.
- **Le diagnostic est impossible.** Le rapport d'échec dit `test1` a échoué, pas « le retrait ne retire pas l'article ». Il faut relire et instrumenter.
- **Le test est séquentiel par construction.** `remove` et `save` dépendent de l'état laissé par `add` : un test qui échoue en tête laisse les suivants non exécutés, et un test qui passe ne prouve pas que le retrait fonctionne sur un panier constitué autrement. L'ordre interne devient une dépendance cachée.
- **Le périmètre de l'échec est flou.** Un défaut de persistance (`save`) et un défaut de calcul (`remove`) se ressemblent dans le même rapport.

## 2. Le nom du smell et la règle

| Constat | Règle / entrée | Référence |
|---|---|---|
| `test1` | Un nom révèle l'intention, sans commentaire | p. 18-27 (§ 4) |
| add + remove + save dans un test | **Un concept par test** — et non « une assertion par test », qui est une heuristique | p. 131-132 (heuristique p. 130-131) |
| les trois actes s'enchaînent | **I** de F.I.R.S.T. : *Independent* ; un test ne prépare pas l'état du suivant | p. 132-133 |
| le test ne sert pas de documentation | Les tests sont du code de première classe ; sales, ils pourrissent et sont abandonnés | p. 123-124 |
| vocabulaire mécanique (`add`, `remove`, `save` alignés bout à bout) | Construire un DSL de test au vocabulaire du métier | p. 127 |

Deux précisions, pour ne pas surcharger le diagnostic :

- **« Un concept », pas « une assertion ».** Un test de retrait peut affirmer deux choses du même comportement (l'article a disparu *et* le total a baissé). Ce qui est fautif ici, c'est de vérifier trois comportements indépendants dans le même test, pas d'avoir plusieurs `assert`.
- Le nom `test1` relève aussi des heuristiques de nommage (nom obscur, sans intention). Je cite la règle du livre plutôt qu'un code du catalogue, faute du fichier pour vérifier s'il s'agit d'un cas `N*` précis.

## 3. Le changement minimal

Découper en trois tests nommés par comportement, chacun avec sa propre mise en place, et extraire la mise en place commune dans un helper de test (DSL), pas dans un état partagé entre tests. Exemple JUnit, à transposer au langage du dépôt :

```java
class ShoppingCartTest {

    @Test
    void adding_an_item_makes_it_appear_in_the_cart() {
        ShoppingCart cart = new ShoppingCart();

        cart.add(aBook());

        assertThat(cart.items()).containsExactly(aBook());
    }

    @Test
    void removing_an_item_takes_it_out_of_the_cart() {
        ShoppingCart cart = cartContaining(aBook());

        cart.remove(aBook());

        assertThat(cart.items()).isEmpty();
    }

    @Test
    void saving_a_cart_persists_its_items() {
        ShoppingCart cart = cartContaining(aBook());
        CartRepository repository = new InMemoryCartRepository();

        cart.save(repository);

        assertThat(repository.savedItems()).containsExactly(aBook());
    }
}
```

Pourquoi ce découpage plutôt qu'un autre :

- **Par comportement, pas par méthode.** Trois tests, un concept chacun ; le nom du test est la phrase de spécification.
- **Une mise en place par test.** `cartContaining(aBook())` remplace la dépendance à l'état laissé par `add`. Si le test de retrait échoue, on sait que c'est le retrait.
- **Le helper porte le vocabulaire métier** (`cartContaining`), pas la mécanique (`new ShoppingCart(); cart.add(...)` répété).
- **Pas de fixture mutable partagée** (`@BeforeEach` qui garde le même panier entre tests) : ce serait réintroduire la dépendance d'ordre sous une autre forme. Un `@BeforeEach` qui crée un panier neuf est acceptable.
- **`save` reçoit son collaborateur explicitement** pour rester rapide et répétable (pas de base réelle) ; l'interface choisie ici est une décision de conception, pas de mise en forme du test — voir § 5.

Si le corps réel contient des assertions faibles (`assertNotNull` sur le panier), le découpage seul ne suffit pas : c'est un autre défaut, traité en § 6.

## 4. La preuve

Ce que le découpage doit produire, et qui se vérifie :

- les trois tests passent sur le code de production **inchangé** — aucun comportement modifié, donc ce n'est pas un refactoring de production ;
- chaque test échoue **seul** quand on casse son comportement : casser `remove` ne doit faire rougir que `removing_an_item_takes_it_out_of_the_cart`. C'est le contrôle qui distingue un vrai découpage d'un simple copier-coller ;
- le rapport d'échec nomme le comportement fautif ;
- temps d'exécution inchangé, pas de base, pas de réseau, pas d'ordre imposé (F.I.R.S.T.).

Tant que ces quatre points ne sont pas constatés, le découpage n'est pas prouvé — seulement écrit.

## 5. Ce qui n'a pas été touché

- **L'API de production** (`add`, `remove`, `save`) : aucun renommage, aucune signature changée. Un `add` ambigu (ajouter une ligne ou additionner un total ?) serait un smell de nommage (p. 26), hors du périmètre demandé.
- **`save` comme commande** : si `save` retourne un booléen ou le panier lui-même, c'est une violation de CQS (p. 45) — noté, non corrigé ici.
- **La qualité des assertions** : je ne peux pas juger si elles sont assez sensibles sans le corps. C'est l'objet de `mutation-testing`, pas de ce skill.
- **Le choix du collaborateur de persistance** (repository, double, base en mémoire) : c'est une décision de conception, pas de forme de test ; je l'ai laissée explicite plutôt que devinée.
- **Le reste du fichier de test** : aucun reformatage, aucun test voisin renommé (règle de l'agent, § 7 et p. 90).
- **La duplication entre les trois tests** : la mise en place est factorisée dans un helper, mais toute autre duplication (jeux de données, assertions récurrentes) reste à traiter si elle apparaît à la lecture réelle.

## 6. Passage de relais

- **`tdd-by-example`** : le découpage ci-dessus décrit *à quoi* doit ressembler le test. *Quand* l'écrire, dans quel ordre, et avec quel pas rouge-vert appartient à ce skill — en particulier si l'on repart d'un test qui n'a jamais été vu rouge.
- **`refactoring`** : la mécanique de découpage d'un test existant en préservant la couverture (extraction de la mise en place, renommage) relève de ses *mechanics*, pas d'ici.
- **`mutation-testing`** : si les trois tests passent mais ne détectent aucun défaut injecté, le problème n'est plus le découpage mais la sensibilité des assertions.
- **`outside-in-tdd`** : si `save` n'a pas encore de frontière définie (quel dépôt ? quel contrat ?), c'est l'entrée de fonctionnalité qui manque, pas la forme du test.
