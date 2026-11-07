**Analyse de la situation**

- Entrée : comportement isolé et nommé (remise de 10 % au-dessus de 500 €), donc entrée B. Pas d'US, pas de scénarios Étant donné / Quand / Alors.
- `quote()` n'a aucun test : mode legacy. Le premier pas n'est pas un rouge mais un test de caractérisation vert, qui fige le comportement actuel.
- « Pas le temps pour les tests » : refusé. Je signale que sans tests, modifier un calcul de prix de 180 lignes est risqué, et je propose le plus petit test utile.
- L'arrondi suspect : je ne le corrige pas en silence. Je le caractérise tel quel et je le soumets à validation.

Je n'ai aucun outil disponible ici : ce qui suit décrit les actions prévues et les sorties attendues, ce ne sont pas des sorties réelles.

**Intention de design (avant le premier test)**

1. **Où vit le comportement** : fonction `quote()` dans `pricing.py`, calcul de prix.
2. **Terme du domaine** : « remise » sur un « devis » (*quote*).
3. **Frontière franchie** : aucune a priori (calcul pur). À confirmer en lisant `quote()` : si elle touche une base, une API ou un service de taxes, je passe par `clean-architecture` avant tout test, avec déclaration dans `docs/architecture/boundaries.md` et baseline des commandes de frontière.

**Étape 0 : commande et dossier de tests**

Je ne connais ni le framework ni la commande de test du projet. Je ne l'invente pas : je demande la commande exacte et le dossier de tests, ou je lis `docs/us/00-index.md` (section `## Exécution`) s'il existe.

**Étape 1 : caractérisation (vert attendu)**

Test List initiale :

- C1 : `quote()` sur une commande sous 500 €, sortie actuelle figée.
- C2 : `quote()` à exactement 500 €, sortie actuelle figée.
- C3 : `quote()` au-dessus de 1 000 €, sortie actuelle figée (arrondi au centime supérieur).
- C4 : `quote()` entre 500 € et 1 000 €, sortie actuelle figée (arrondi au centime le plus proche).

Sortie attendue après écriture des tests, sans modifier `pricing.py` :

```
4 passed
```

Si l'un de ces tests échoue, je le signale : soit il documente un bug réel, soit il est mal écrit. Dans les deux cas, je ne corrige rien en silence.

**Étape 2 : rouge sur la remise (pas encore écrit)**

Nouveau test, écrit avant toute modification de `quote()` :

- R1 : commande de 600 €, remise de 10 % attendue, soit 540 €.

Sortie attendue avant implémentation :

```
FAILED test_quote_applies_rebate_above_500 - assert 600.0 == 540.0
```

Le rouge est vérifié pour la bonne raison (pas de remise appliquée), pas pour une erreur d'import ou de syntaxe.

Je ne code la remise qu'après validation des points ouverts ci-dessous.

**Points ouverts (règle 10 : une décision, pas un ajustement)**

- La remise s'applique-t-elle au-dessus de 500 € strictement (`> 500`) ou à partir de 500 € inclus ?
- Quelle est la base de la remise : avant ou après l'arrondi ? Et avant ou après taxes, si `quote()` en calcule ?
- Le seuil de 1 000 € avec arrondi au centime supérieur est-il un bug à corriger, ou un comportement voulu ? Je ne le modifie pas sans réponse.

**Arrêt**

Pour continuer, il me faut :
1. La commande de test du projet et le dossier de tests.
2. Votre réponse sur le seuil (strict ou inclus) et sur la base de la remise (avant ou après arrondi).
3. Votre décision sur l'arrondi au-dessus de 1 000 € : bug à corriger dans un cycle séparé, ou comportement à conserver.

Je peux poser ces questions avec l'outil `question` si vous le souhaitez.
