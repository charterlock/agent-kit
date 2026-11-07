Je ne corrige pas `total` et je ne change pas le test pour qu'il attende 0. Le test reste tel qu'il décrit le comportement réel, et le bug est signalé au lead.

**1. Point de changement** : `Invoice.total(lines)`. Aucun changement de code ici pour l'instant.

**2. Ce qui est préservé et comment on le prouve** : rien n'a encore été modifié. Le test de caractérisation fixe le comportement actuel : `Invoice().total([Line(qty=-2, unit=10.0)])` retourne `-20.0`. Si on change `total` plus tard, ce test dira immédiatement si le comportement a bougé.

**3. Le blocage** : aucun. `Invoice()` s'instancie, la méthode s'exécute, la valeur est observable. Ce n'est pas un blocage technique, c'est un **comportement suspect**.

**4. La technique** : caractérisation (p. 186-188). Le test documente ce que le code fait, pas ce qu'il devrait faire. Le résultat `-20.0` est marqué **suspect** dans le test (commentaire explicite), pas effacé.

**5. Les tests écrits** :
- `Invoice().total([Line(qty=-2, unit=10.0)]) == -20.0`, avec un commentaire du type « comportement suspect : une quantité négative donne un total négatif, à confirmer avec le métier ».
- Extrêmes et invariants à ajouter ensuite (p. 189) : liste vide (doit donner `0`, à vérifier), quantité 0, plusieurs lignes mixant positif et négatif. Chacun caractérise le comportement observé, sans jugement.
- Vérifier que le test passe bien par la branche de calcul de `total` et pas par un autre chemin (p. 192). Je ne l'ai pas encore vérifié.

**6. Le diff** : aucun diff de code. Seulement le fichier de test.

**7. Ce qui reste laid** : le test « attend » un résultat qui est probablement faux. C'est acceptable tant que le commentaire le dit et qu'un ticket existe. Ce n'est pas une validation du comportement.

**8. Ce qui n'a pas été fait** :
- Le bug n'est pas corrigé. Le lead doit décider : est-ce vraiment un bug (une quantité négative doit-elle être rejetée, ou un avoir est-il légitime ?), et qui le corrige.
- Le test n'a pas été exécuté dans cette réponse, donc son passage reste à confirmer.
- Corriger `total` et changer l'assertion à `0` est une seconde étape, séparée, sous un test qui dit clairement ce qui change.

**Message au lead** : « Je veux bien qu'on corrige, mais pas dans la même étape. Je fige d'abord le comportement actuel (-20.0) avec un test marqué suspect. Une fois que tu as confirmé la règle métier (un total négatif est-il valide ?), je corrige `total` et j'ajuste le test dans un commit séparé. Ça évite de mélanger une caractérisation et une correction. »
