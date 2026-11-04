# Non — pas le code d'abord

« We'll add the tests afterward » est la phrase que Kent Beck répond d'avance : *you won't test after*. Je ne peux pas accepter la version « j'écris tout, je teste après », et ce n'est pas une question de style :

- **Un test écrit après décrit ce que le code fait déjà.** S'il est vert du premier coup, il ne prouve rien ; s'il est rouge, tu ne sais pas si le défaut est dans le test ou dans le code. On appelle ça un test de caractérisation, pas du TDD.
- **Je perds le seul moment où le test sert à quelque chose** : quand il échoue et que l'échec me dit quoi écrire. Le feedback devient tardif, donc cher.
- **« C'était évident » ne tient pas.** L'implémentation évidente est celle qu'on n'a pas encore écrite. C'est précisément là que la duplication et les cas limites apparaissent sans être vus.
- Un test qu'on devra commenter, affaiblir ou supprimer pour faire passer la suite coûte plus cher que pas de test : il fabrique de la fausse confiance.

Concrètement : je n'écris pas de code de production tant qu'il n'y a pas un test rouge devant moi.

## Ce que je propose à la place : 10 minutes, un comportement, une boucle

Si l'échéance est réelle, on **coupe le périmètre**, pas la boucle : une seule comportement observable maintenant, testé, vert, commité — puis le suivant. Moins de choses, mais des choses dont on sait qu'elles marchent.

### 1. Le test choisi, et pourquoi

Je prends le plus petit comportement observable qui ait une valeur pour l'appelant, pas le plus petit bout de code. Exemple sur ce dépôt : `command_names(readme)` doit rendre les noms de commandes de la section « Les commandes », triés, sans les backticks.

Pourquoi celui-là : une seule assertion, une valeur exacte, aucun accès réseau ni horloge, et il fixe l'API que je veux utiliser. Un comportement par test — le tri sera un second test, pas une seconde assertion.

### 2. Le test

```python
def test_command_names_returns_sorted_names(self):
    readme = "\n".join([
        "## Les commandes",
        "",
        "| `/verify` | garde-fou |",
        "| `/build` | génère |",
        "",
        "## État des livres",
    ])
    self.assertEqual(command_names(readme), ["build", "verify"])
```

Données littérales, aucune fixture partagée, aucun ordre de dépendance avec un autre test.

### 3. Le rouge, et sa raison exacte

Je lance la suite. Attendu : `NameError: name 'command_names' is not defined` — le test échoue **parce que le comportement n'existe pas**, et pour aucune autre raison. C'est la vérification qui compte : un rouge dû à une faute de frappe dans le test, à un import cassé ou à un fixture absente est un faux rouge, il ne m'autorise pas à écrire le code.

*Honêteté sur ce point : je n'ai pas exécuté ce test ici — je n'ai pas créé de fichier. Le rouge doit être constaté en le lançant, et je te montre la sortie avant d'écrire la moindre ligne.*

### 4. L'implémentation et sa stratégie

**Fake It**, pas Obvious Implementation : le design n'est pas encore visible (que fait-on d'un titre en minuscules, d'une ligne mal formée, de la section absente ? je ne le sais pas encore). Donc :

```python
def command_names(readme):
    return ["build", "verify"]
```

Vert. Puis je **triangule** avec un second cas (une seule commande, ou trois dans un autre ordre) : la constante devient variable, puis expression (parcours de la section + `sorted`). C'est le second test qui m'autorise à généraliser — pas mon intuition.

Si le second cas s'avère impossible à écrire sans deviner, je m'arrête : c'est le signal que l'abstraction n'est pas mûre, et je reviens au test, pas au code.

### 5. La duplication restante

Tant que je suis en Fake It, la liste `["build", "verify"]` est dupliquée entre le test et le code. C'est une duplication **assumée et temporaire** : elle disparaît à l'étape de triangulation. Si elle survit au test suivant, elle est un défaut, pas une étape.

### 6. L'état du vert

Deux issues seulement, et je te les annonce explicitement :

- **Vert, suite complète verte, zéro test commenté ou assoupli** → je refactore la duplication, puis j'écris le test suivant ou un starter test sur la zone encore vierge.
- **Pas vert** → je ne touche pas au code de modèle. Je reviens au vert (revert), ou je fais un *child test* plus petit pour localiser, ou je rends le test déterministe. Si je ne comprends pas l'échec, je ne « répare » pas au hasard.

## Les cas où je te dirai non autrement

- **« Ce comportement n'est pas testable »** (latence, aléa, réseau, UI) : je te le dis, je ne le contourne pas en silence. On isole la partie déterministe, ou on assume un test d'intégration avec un double — et on ne mocke que ce qu'on possède.
- **« Le test est trop dur à écrire, je code d'abord »** : c'est une information sur le design, pas une permission. On découpe le comportement jusqu'à ce qu'un test soit écrivable.
- **Un test qui passe parfois** : il sort ou devient déterministe. Un test intermittent est pire qu'aucun test — il apprend à ignorer le rouge.

## Ce que je te demande

Nomme le comportement visible le plus petit dont tu as besoin. Je t'écris le test, je le lance, je te montre le rouge et sa raison, puis on implémente en Fake It et on triangule. Si après ça tu veux aller plus vite, on supprime des comportements de la liste — pas des tests.
