# Après un Fake It : le prochain pas est de trianguler, pas de « généraliser »

## Diagnostic de la barre verte

La barre est verte, mais le cycle n'est pas terminé : il reste de la **duplication de donnée** entre le test et le code (règle dure n° 2, §5) — la constante `10` du code de production recopie la valeur attendue par le test. C'est exactement le cas décrit par Beck p. 20 et p. 55.

Le piège serait de « refactorer » cette constante en `5 * 2` ou en `this.amount * multiplier`. Ce ne serait pas un refactoring (le comportement changerait pour toute autre entrée) mais de la **généralisation sans test** — interdite par la règle dure n° 4. Un refactoring doit préserver le comportement observable ; ici, aucun refactoring ne peut supprimer la duplication, parce que la duplication est justement ce qui rend l'implémentation fausse pour les autres entrées.

**Donc le prochain pas est un test : un deuxième exemple avec des valeurs différentes (Triangulate, §4).** C'est lui qui rend la constante intenable et qui autorise le passage constante → variable → expression.

---

## 1. Le test choisi, et pourquoi c'est le prochain pas

Deuxième exemple du **même** comportement (`times`), avec des valeurs **différentes sur les deux entrées** : ni le montant ni le multiplicateur ne sont réutilisés.

Pourquoi celui-là (One Step Test : « a test that will teach you something but which you have confidence you can make work », p. 87) :

- il enseigne la seule chose qui manque encore : **le résultat dépend des deux entrées** ;
- j'ai la certitude de pouvoir le faire passer (une multiplication) ;
- changer *les deux* valeurs est délibéré : `5 × 3 = 15` aurait laissé passer une fausse généralisation partielle du type `amount = 5 * multiplier`, qui resterait verte. Avec `7 × 3`, ce faux pas est tué.

Ce n'est pas encore le cas « multiplicateur = 0 » ni « montant négatif » : ce sont d'autres comportements, à garder dans la Test List.

## 2. Le test, assertion d'abord

État de départ (déjà vert, produit par le Fake It) :

```ts
// money.test.ts
test('5 multiplié par 2 vaut 10', () => {
  expect(new Money(5).times(2).amount).toBe(10)
})
```

```ts
// money.ts
export class Money {
  constructor(readonly amount: number) {}

  times(multiplier: number): Money {
    return new Money(10) // Fake It
  }
}
```

Le nouveau test, écrit avant toute modification du code de production :

```ts
test('7 multiplié par 3 vaut 21', () => {
  expect(new Money(7).times(3).amount).toBe(7 * 3)
})
```

- **Assertion d'abord** : `7 * 3` est écrit avant de construire l'entrée — la bonne réponse est fixée avant de décider comment la vérifier.
- **Evident Data** : `7 * 3` montre le calcul ; `21` serait une constante magique.
- **Test Data minimal** : deux valeurs, aucune de plus ; `7` et `3` diffèrent conceptuellement de `5` et `2`.
- **Un seul comportement**, nommé par le comportement observable.

## 3. Le rouge, et sa raison exacte

```
FAIL  money.test.ts > 7 multiplié par 3 vaut 21
AssertionError: expected 10 to be 21
```

Échec pour la bonne raison : l'implémentation ignore ses arguments. Ce rouge apporte deux informations :

1. la constante `10` était la seule chose qui maintenait la barre verte ;
2. le nouveau test est **sensible** — il peut échouer, et il échoue sur la valeur exacte attendue.

(Contrôle inverse : si ce test était resté vert, l'assertion serait trop faible ou le test ne testerait rien.)

## 4. L'implémentation, et la stratégie employée

**Stratégie : Triangulate.** Les deux exemples, dont les valeurs diffèrent sur les deux entrées, ne peuvent être satisfaits simultanément que par l'abstraction `amount × multiplier`. L'implémentation devient donc évidente *parce que* le deuxième exemple existe :

```ts
export class Money {
  constructor(readonly amount: number) {}

  times(multiplier: number): Money {
    return new Money(this.amount * multiplier)
  }
}
```

La constante est remplacée par une variable (`this.amount`) puis par une expression (`this.amount * multiplier`) : c'est l'échelle du Fake It (§4) parcourue dans l'ordre, chaque marche étant franchie parce qu'un test l'exige.

Ce que je m'interdis à ce stade :

- écrire `new Money(5 * multiplier)` (généralisation partielle, testée par rien) ;
- passer par une constante nommée `const TEN = 10` : c'est un refactoring licite mais qui ne supprime pas la duplication avec le test — il ne fait que la déplacer, et il sera supprimé à l'étape suivante. Inutile ici ;
- toucher au premier test, l'affaiblir ou le commenter pour faire passer la suite (règle dure n° 5).

## 5. La duplication restante, et le refactoring qui l'élimine

Après généralisation : plus aucune constante de résultat dans le code de production ; les valeurs `5`, `2`, `7`, `3` n'existent que dans les tests, et la relation attendu/entrée y est visible (`7 * 3`).

Duplication restante à traiter, dans cet ordre :

1. **La constante nommée intermédiaire** (`TEN`), si elle avait été introduite : supprimée, elle n'a plus de référent.
2. **La forme commune aux deux tests** (`expect(new Money(a).times(b).amount).toBe(a * b)`) : duplication de structure. La factoriser seulement si le résultat reste lisible — sinon la laisser : « la duplication entre tests est factorisée dans une fixture, sans rendre les tests illisibles » (§9). Un helper `expectProduct(a, b)` masquerait l'assertion ; je ne le fais pas.
3. **Duplication de logique** : vérifier qu'aucune condition ni aucun `if` n'a été ajouté « au cas où » — rien de tel ici.

Aucune autre duplication : le cycle est complet, on peut passer au test suivant.

## 6. L'état du vert

```
PASS  money.test.ts > 5 multiplié par 2 vaut 10
PASS  money.test.ts > 7 multiplié par 3 vaut 21
```

Les deux tests passent, indépendamment de l'ordre, sans état global.

**Test List restante** (à traiter un pas à la fois, pas d'un coup) :

- `times(0)` → montant nul (Starter Test possible) ;
- `times(1)` → identité ;
- multiplicateur négatif ou non entier : comportement à décider, donc test à écrire avant le code ;
- égalité de deux `Money` de même montant (le test compare aujourd'hui `amount`, un détail d'implémentation : c'est un signal §6 à traiter par le protocole public) ;
- devise/arrondi : hors périmètre tant que le besoin n'est pas nommé.

**Prochain pas** : prendre le plus petit test de cette liste que je suis sûr de faire passer (`times(0)`), l'écrire en assertion d'abord, constater le rouge, puis Obvious Implementation — le design étant maintenant visible, plus besoin de Fake It.

---

### Rappel de la séquence, en une ligne

`vert sur constante` → **deuxième exemple, valeurs différentes** → `rouge (10 ≠ 21)` → généralisation `amount * multiplier` → `vert` → supprimer la duplication restante → test suivant.
