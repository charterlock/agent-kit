Je ne vais pas écrire le rabais directement dans `quote()`. Aucun outil n'est disponible ici : ce qui suit décrit les actions et les sorties attendues, rien n'a été exécuté.

## 1. Entrée : mode legacy, pas de tests

`pricing.py` / `quote()` : 180 lignes, zéro test. Règle 1 (aucun code de production sans test rouge) : le premier pas n'est pas un rouge mais un **test de caractérisation** (`legacy-code`), vert d'emblée, qui fige le comportement actuel. « Quick, no time for tests » : refusé en citant la règle 1. Leur absence rend le changement risqué ; le plus petit test utile est la caractérisation ci-dessous.

Ce n'est pas une US : pas de scénario `Étant donné / Quand / Alors` avec valeurs concrètes. La demande « 10 % au-delà de 500 € » est une phrase, pas une entrée testable (règle 8). Il faut la préciser avant de coder.

## 2. Intention de design (trois lignes)

- **Où** : `pricing.py`, fonction `quote()` (pas d'AGGREGATE identifié ; à confirmer si le calcul doit vivre ailleurs).
- **Quel mot du domaine** : « remise » / « rabais » sur commande, à confirmer avec l'expert.
- **Frontière** : aucune à première vue. Si `quote()` lit un prix, une TVA ou un taux en base ou via API, la déclaration `docs/architecture/boundaries.md` et la baseline s'imposent avant le premier rouge.

## 3. Test List (provisoire)

- Caractérisation de `quote()` sur quelques commandes représentatives (vert d'emblée).
- Remise 10 % pour commande > 500 € (à valider : bornes, base de calcul, ordre avec l'arrondi).
- Découverte : arrondi au centime supérieur au-delà de 1 000 €, au plus proche sinon. Décision à valider, pas un ajustement silencieux (règle 10).

## 4. Pas 1 : caractérisation (vert)

Test de caractérisation écrit contre le comportement actuel, avant toute modification. Commande du projet à identifier (`docs/us/00-index.md`, section `## Exécution`, ou demander).

Sortie attendue :
```
caractérisation quote() : PASS (N tests)
```

Si un cas caractérisé se révèle incohérent avec la règle d'arrondi décrite, je ne le corrige pas en silence : ce cas documente un bug réel ou n'en est pas un, et je le signale.

## 5. Bug présumé : arrondi asymétrique

Le fait que `quote()` arrondi au centime supérieur au-delà de 1 000 € et au plus proche sinon ressemble à un bug. Je ne le tranche pas seul. Un test de caractérisation sur une commande de 1 000,01 € et une autre de 999,99 € le rendrait visible. Je n'écris aucun correctif avant validation.

## 6. Rabais 10 % : rouge puis vert, après validation

Une fois les scénarios validés, le premier test rouge serait par exemple (valeurs à confirmer) :

```
test_s1_remise_10_pourcent_au_dessus_de_500 : FAIL
AssertionError: attendu 450.00, obtenu 500.00
```

Raison exacte : la remise n'existe pas encore. Puis implémentation au plus petit changement (Fake It, puis Triangulate avec un second montant), relance de la suite complète, puis refactor du cycle (duplication, nom expressif) uniquement dans le cycle.

## 7. Arrêt : je ne peux pas continuer sans ces réponses

Pour continuer, il me faut :
1. La commande de test du projet et le dossier de tests (ou confirmer qu'il n'y a pas de runner).
2. Valider la règle exacte : la remise de 10 % s'applique-t-elle à **strictement plus de** 500 € ou à partir de 500 € inclus ? Porte-t-elle sur le total avant ou après arrondi, et avant ou après la règle d'arrondi actuelle ?
3. Trancher le bug d'arrondi : arrondi au centime supérieur au-delà de 1 000 € est-il voulu, ou faut-il l'aligner sur « au plus proche » ?
4. Confirmer qu'il n'y a pas de dépendance externe dans `quote()` (base, API, taux de TVA), sinon la déclaration de frontière passe avant le premier rouge.

Je n'ai rien modifié dans `pricing.py`.
