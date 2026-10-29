# Erreurs corrigées et échantillons

## Quatre erreurs, quatre corrections

Le chapitre « Mistakes Fixed » montre des cas d'usage réels avant et après correction (p. 143-154).

### 1. Sortir l'interface graphique

Cas réel : « Research a solution » chez FirePond. Version initiale : **8 pages**, dont 6 pour le scénario nominal et les alternatives, en deux colonnes, décrivant une séquence question/réponse (p. 143-148).

Correction : réécriture en une colonne, en se concentrant sur **l'intention** de l'utilisateur à chaque étape. L'auteur imagine une interface totalement différente — des clics sur des images, sans saisie — ce qui lui permet d'extraire le besoin réel (p. 148).

Résultat : un texte **quatre fois plus court**, avec la même information, sans contrainte d'interface (p. 143, 149).

### 2. Remonter le niveau de but

Cas : une commande dont chaque champ était une étape (p. 152).

Corrections (p. 152-153) :

- fusionner les données en un seul « surnom » : « personal information » au lieu de nom, adresse, téléphone séparés ;
- fusionner les informations allant dans le même sens en une étape ;
- chercher le but légèrement supérieur : « valider avec l'entrepôt que la quantité est disponible » au lieu de quatre étapes techniques.

### 3. Remettre l'acteur

Cas : un retrait au distributeur écrit du point de vue de la machine (p. 153).

```
1. Collects ATM card, PIN.
2. Collects transaction type as "Withdrawal"
3. Collects amount desired.
4. Validates that account has sufficient funds.
5. Dispenses money, receipt, card
6. Resets
```

Le texte décrit tout ce que fait la machine, jamais ce que fait l'acteur. Il est plus difficile à comprendre, à vérifier et à corriger, et il omet des informations critiques, souvent de séquencement (p. 153).

### 4. Le motif des trois ours

Emprunté à Kent Beck (p. 153-154) : pour apprendre un dégradé, écrire délibérément **trop** d'un côté, puis **trop** de l'autre, puis choisir le juste milieu. Le livre l'applique aux dégradés de portée, de niveau de but et de taille de pas.

Exercice : trois versions du distributeur — papa ours (trop détaillé), maman ours (trop peu), bébé ours (juste) (p. 154).

## Échantillons d'écriture

Les pages 161-184 contiennent des cas d'usage complets, réels, anonymisés. Ils servent d'étalons de style.

| Échantillon | Ce qu'il montre |
|---|---|
| Handle Claim, business puis system | le même but à deux portées, et le passage de l'un à l'autre (p. 161-165) |
| Register Loss | un cas d'usage plein d'activités parallèles, asynchrones, exceptionnelles (p. 165-170, 70) |
| Buy Goods | un cas d'usage métier avec interaction entre acteurs externes (p. 170) |
| Nighttime bank deposit | le contexte métier autour d'un cas système (p. 172-173) |
| Manage Reports | un cas d'usage CRUD, en style RUP, sans numéros (p. 174-179) |
| Looping inside an extension | une boucle dans une branche d'extension (p. 179) |
| Documenting a framework | des cas d'usage pour documenter une conception interne (p. 180-184) |

### Le cas CRUD

« Manage Reports » est l'exemple du livre pour un cas d'usage CRUD écrit en style RUP : paragraphes, flux alternatifs en sections, pas de numérotation (p. 174-177). Le livre le donne comme une variante acceptable, pas comme un modèle à imiter (p. 67-68).

### Documenter un framework

Six cas d'usage courts (p. 181-184) décrivent des politiques internes de gestion de verrous. C'est l'usage « boîte blanche » : documenter une conception, pas spécifier un besoin.

## Ce que ces échantillons enseignent

1. **Un cas d'usage métier et un cas système peuvent décrire le même but** : les deux sont utiles, à des lecteurs différents (p. 161-165).
2. **Le style varie avec le lecteur** : paragraphes pour un sponsor, étapes numérotées pour une équipe qui doit tester (p. 174).
3. **Les cas d'usage internes existent**, mais ils documentent une conception et ne remplacent pas les exigences (p. 180).
4. **La longueur n'est pas la qualité** : l'exemple corrigé le plus spectaculaire passe de 8 pages à un quart de cette longueur (p. 143).
