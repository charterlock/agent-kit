Je ne corrige pas `total` et je ne change pas l'assertion pour attendre 0. Je caractérise d'abord le comportement réel, je marque le résultat comme suspect, et je te remonte la question avant toute modification.

**1. Point de changement**
`Invoice.total(lines)`, pas encore touché. Aucun changement de code de production dans cette étape.

**2. Ce qui est préservé et comment on le prouve**
Rien n'est encore prouvé : il n'y a pas de filet. Le test de caractérisation sert justement à figer ce qui est fait aujourd'hui. Le comportement réel est : `total([Line(qty=-2, unit=10.0)]) == -20.0`.

Je ne peux pas dire que c'est un bug. « Obviously a bug » est un « ça devrait », et le skill l'interdit. Une quantité négative peut être un avoir ou un remboursement, et dans ce cas `-20.0` est peut-être le comportement voulu. Seule la spec métier tranche, pas moi ni le lead à l'instinct.

**3. Le blocage**
Aucun. `Invoice()` s'instancie et `total` s'exécute directement, l'effet est observable par la valeur de retour. On est dans le cas le plus simple : pas de seam à casser, pas de technique du catalogue (`06`) nécessaire.

**4. Technique choisie**
Aucune. C'est de la caractérisation pure (`05` § 6, algorithme p. 186) : on met le code dans le harnais, on laisse l'échec dire le comportement, on fige le comportement observé.

**5. Les tests écrits**
Je remplace l'assertion attendue par le comportement réel, avec une marque explicite de suspicion :

```python
def test_total_negative_quantity_characterization():
    # SUSPECT : retourne -20.0 pour qty=-2 à 10.0. Comportement actuel figé,
    # pas une spec. À confirmer avec le métier (avoir ou bug ?) avant tout changement.
    assert Invoice().total([Line(qty=-2, unit=10.0)]) == -20.0
```

Je n'efface pas le cas et je n'écris pas 0. Le test documente ce que fait le code, pas ce qu'on croit qu'il devrait faire (p. 188, 190).

Je vérifie aussi que le test exerce vraiment le chemin de calcul (p. 192). Une valeur comme -20.0 peut venir d'un calcul manuel ou d'un chemin différent, donc je regarde qu'elle dépend bien de `qty` et `unit`. Et je complète avec les extrêmes et invariants (p. 189) : `qty=0`, `qty` positif (`[Line(qty=2, unit=10.0)] -> 20.0`), liste vide, plusieurs lignes mélangées. Ça montre si -20 est une règle cohérente (le signe suit la quantité) ou un accident sur un seul cas.

**6. Le diff**
Une seule chose : le test de caractérisation avec le commentaire SUSPECT. `Invoice.total` n'est pas modifié. Le code de test est séparé du code de production.

**7. Ce qui reste laid**
Le commentaire SUSPECT dans le test. C'est acceptable parce qu'il est temporaire et qu'il dit exactement pourquoi le test existe.

**8. Ce qui n'a pas été fait**
- Pas de correction de `total`. La correction éventuelle est un changement de comportement, à faire après décision métier, dans un épisode séparé, avec son propre test qui exprime la règle retenue.
- L'assertion n'est pas passée à 0.
- Je n'ai pas vérifié la spec ni le code appelant : je ne sais pas si des consommateurs dépendent de -20 (ex. avoirs). Ça relève de la décision du lead.

**Ce que je te demande**
Peux-tu confirmer avec le métier si une quantité négative doit donner un montant négatif (avoir) ou 0 (ou une erreur) ? Si c'est 0 ou une erreur, je le noterai comme nouvelle exigence : on changera `total` dans un épisode dédié, en écrivant d'abord le test de la règle voulue, et de préférence en binôme vu que c'est un changement de comportement. Si c'est -20, le test actuel devient la spec et on retire le commentaire SUSPECT.
