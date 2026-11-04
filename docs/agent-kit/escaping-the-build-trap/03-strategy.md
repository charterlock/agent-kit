# Partie III — La stratégie

## 11. La stratégie n'est pas un plan

> A good strategy is not a plan; it's a framework that helps you make decisions. (p. 55)

Le CTO de Marquetly demandait un « document de spécification » de trois mois, un plan, alors que l'équipe ne savait pas encore quel problème elle résolvait (p. 61). Confondre stratégie et plan est ce qui mène au build trap : on ajoute des features à la liste sans jamais pouvoir évaluer si ce sont les bonnes dans le contexte global (p. 62).

La définition retenue, de Stephen Bungay (*The Art of Action*) :

> Strategy is a deployable decision-making framework, enabling action to achieve desired outcomes, constrained by current capabilities, coherently aligned to the existing context. (p. 62)

Une bonne stratégie transcende les itérations de features et tient des années. La changer tous les ans ou tous les mois sans raison de donnée ou de marché, c'est la traiter comme un plan (p. 63).

Le cas Netflix (p. 56-59) : une vision (« rendre les films et séries les plus faciles à regarder »), trois intentions (« devenir grand sur le DVD, mener le streaming, s'étendre mondialement »), et la capacité à **tuer Project Griffin** (le futur Roku) quelques jours avant le lancement parce que le hardware ne faisait pas partie de la vision cœur. Netflix s'engage sur les **outcomes**, pas sur les solutions (p. 59). Biddle résumait le critère : « delight customers, in margin-enhancing, hard-to-copy ways » (p. 58).

## 12. Les trois écarts stratégiques (Bungay)

Quand la stratégie est traitée comme un plan, trois écarts apparaissent entre outcomes, plans et actions (p. 65-69) :

- **Knowledge Gap** : l'écart entre ce que la direction voudrait savoir et ce que l'entreprise sait. Le réflexe — demander toujours plus d'information détaillée — aggrave le problème. Le remède : limiter la direction à **l'intention stratégique** (le but), pas au détail (p. 65-66).
- **Alignment Gap** : l'écart entre ce que font les gens et ce que la direction veut. Le réflexe — donner plus d'instructions détaillées — aggrave. Le remède : laisser chaque niveau définir **comment** il réalisera l'intention du niveau supérieur (p. 67-68). Le cas « Company B » : des consultants ont dicté une roadmap que les équipes savaient fausse, mais leurs revues de performance dépendaient de la livrer ; elles ont construit la mauvaise chose **en connaissance de cause** (p. 68).
- **Effects Gap** : l'écart entre ce qu'on attend de nos actions et ce qui arrive. Le réflexe — mettre plus de contrôles — est « la pire chose à faire » ; il faut donner aux équipes la liberté d'ajuster leurs actions vers le but (p. 68-69).

Ces écarts se remplissent par l'**autonomie** : diriger par l'autorité est un vestige industriel. On paie des gens intelligents très cher pour décider ; il faut leur laisser la place (p. 70).

## 13. Créer un bon cadre stratégique

Une stratégie d'entreprise a deux volets (p. 72) : le **cadre opérationnel** (faire tourner le quotidien) et le **cadre stratégique** (réaliser la vision par le produit sur le marché). Beaucoup les confondent ; c'est le cadre stratégique qui influence le product management.

Deux erreurs récurrentes : des OKR **orientés output** (« livrer la première version de la plateforme » / « livrer en juin 2018 », sans outcome — p. 72), et le cycle annuel artificiel où novembre = panique de planification et janvier = exécution aveugle (p. 73). Spotify pense en **DIBBs** (Data, Insights, Beliefs, Bets) : le travail est un **pari**, pas un mandat (p. 73).

**Déploiement de la stratégie** : les stratégies sont des histoires à des échelles de temps différentes (Jabe Bloom, p. 74). Les dirigeants racontent des histoires à cinq ans, les équipes agiles à deux-quatre semaines. Déployer, c'est poser le bon niveau de contrainte à chaque étage pour que les équipes puissent agir : « l'équipe non contrainte est la plus effrayée d'agir » (p. 74).

**Quatre niveaux** (p. 75) :

1. **Vision** (niveau entreprise)
2. **Intention stratégique** (niveau entreprise)
3. **Initiative produit** (niveau produit)
4. **Option** (niveau produit)

**Création de la stratégie** : partir de la vision, identifier les obstacles, expérimenter pour les lever, répéter jusqu'à la vision — la boucle d'amélioration continue de Toyota (le *Improvement Kata* de Mike Rother), adaptée en **Product Kata** (p. 76-77). La vision n'est pas descendue uniquement du haut : toute l'organisation remonte ce qu'elle apprend (*Information Physics*, p. 78).

## 14. Vision d'entreprise et intentions stratégiques

**Vision** : le pivot de l'architecture stratégique. Mission = pourquoi l'entreprise existe ; vision = où elle va (p. 80). Une bonne vision est courte, mémorable, sans jargon, et donne un *comment* suffisant : « devenir le meilleur » seul est trop large ; la vision de Netflix précise le comment (licencier du contenu, créer des marchés accessibles) (p. 80). Exemples : Warby Parker, Bank of America, Netflix (p. 80).

**Intentions stratégiques** : les quelques buts, concis et orientés outcome, qui focalisent l'entreprise sur comment atteindre la vision. Elles changent avec la maturité, durent de un à plusieurs années, et sont alignées sur l'état présent (p. 81). **Peu** : une pour une petite entreprise, trois pour une grande. Le livre cite une entreprise de 5 000 personnes avec **80 intentions** : elle ne livrait qu'une feature par trimestre (p. 83). Marquetly a fini avec deux : « s'étendre à l'entreprise » et « doubler la croissance du revenu individuel » (p. 83).

## 15. Vision produit et portefeuille

**Initiative produit** : traduit le but business en problème à résoudre avec le produit — elle répond au *comment* (p. 85). Exemple Netflix : « en tant qu'abonné, je veux regarder Netflix n'importe où, avec n'importe qui, confortablement ». Les **options** sont les paris : les solutions possibles explorées pour résoudre l'initiative (p. 85).

**Vision produit** : pourquoi on construit quelque chose et la proposition de valeur pour le client. Elle **émerge de l'expérimentation**, puis se consolide ; elle décrit les **capacités principales** sans être trop prescriptive (p. 86). Amazon la matérialise par un « Press Release » d'une à deux pages par produit (p. 86).

**Portefeuille produit** : plusieurs produits enveloppés ensemble (Adobe Creative Cloud). Le CPO répond : comment nos produits forment-ils un système ? quelle valeur unique chacun apporte-t-il ? que faut-il arrêter de construire ? (p. 88). L'innovation exige de **faire de la place** dans le portefeuille — « ce n'est pas que vous n'avez pas le temps d'innover, c'est que vous ne le prenez pas » ; Amazon a dédié une équipe entière des années à l'Echo (p. 88-89).
