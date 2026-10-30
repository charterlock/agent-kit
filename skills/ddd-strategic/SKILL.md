---
name: ddd-strategic
description: Design stratégique d'Eric Evans — BOUNDED CONTEXT, CONTEXT MAP, relations entre contextes (SHARED KERNEL, CUSTOMER/SUPPLIER, CONFORMIST, ANTICORRUPTION LAYER, SEPARATE WAYS, OPEN HOST SERVICE, PUBLISHED LANGUAGE), distillation (CORE DOMAIN, GENERIC SUBDOMAINS, SEGREGATED CORE) et LARGE-SCALE STRUCTURE. Use when deciding whether to split a model, choosing the relationship with a legacy or third-party system, identifying what is core to a product, or diagnosing an architecture that is too rigid. Pour le câblage/transport, ddd-integrating ; pour les frontières de composants, clean-architecture.
---

# DDD stratégique — frontières, cœur, structure

Référence complète : `docs/agent-kit/ddd/05-strategic-design.md`.

**Périmètre** : ce skill possède le **choix des modèles et des relations** (combien de contextes, quelle relation, quel cœur). Le câblage concret — transport, ACL d'implémentation, événements, sagas — est dans `ddd-integrating`. Les frontières de composants techniques et la Dependency Rule sont dans `clean-architecture`. Une relation choisie ici doit être rendue explicite là-bas, pas déduite du code.

**Quand ce skill s'applique** : le problème n'est plus « comment écrire cet objet » mais « **combien de modèles**, et lequel gouverne quoi ». Les décisions sont conceptuelles **et politiques** : « ce sont les décisions où conception et politique se recoupent » (p. 233).

## 1. Avant tout : cartographier

Une carte des contextes se fait sur l'existant, sans le corriger :

1. **Nommer** chaque modèle en jeu — y compris les modèles **implicites** des sous-systèmes non orientés objet (un batch SQL a un modèle).
2. **Délimiter** : où le modèle s'applique, en termes d'équipes, de parties de l'application, de bases de code et de schémas.
3. **Décrire** les points de contact et la traduction, en soulignant tout partage.
4. **Nommer les dragons** : un modèle emmêlé et incohérent se dessine tel quel. On ne réorganise pas avant d'avoir une carte sans ambiguïté.

> « Ne changez pas la carte avant que le changement dans la réalité ne soit fait. » (p. 245)

**Erreur à ne pas commettre** : présenter la carte cible comme si elle décrivait l'existant. « Les contextes d'unification doivent refléter la vraie pratique des équipes, pas l'organisation idéale » (p. 272).

### BOUNDED CONTEXT ≠ MODULE

| | BOUNDED CONTEXT | MODULE |
|---|---|---|
| Nature | Décision conceptuelle et organisationnelle | Mécanisme d'implémentation (package, namespace) |
| Ce qu'il communique | « Ce modèle ne vaut pas au-delà » | « Ces éléments vont ensemble » |
| Risque | Aucun s'il est explicite | **Masquer** une divergence de modèles (p. 239) |

« Les outils techniques peuvent nous aider à communiquer et à implémenter des questions conceptuelles, ils ne résolvent pas nos problèmes conceptuels. »

### Les deux dégâts d'un modèle non borné

- **Concepts dupliqués** : deux implémentations du même concept, qui divergent par les règles et les données.
- **Faux cognats** : le même mot pour deux choses. « Un peu moins fréquents, mais plus insidieusement nuisibles » (p. 241).

Le signal précoce est **toujours** une confusion de langage.

## 2. Choisir une relation entre contextes

Trois variables : **contrôle sur l'autre modèle**, **coopération entre équipes**, **degré d'intégration fonctionnelle et de données** (p. 250).

| Situation | Pattern | Critère décisif | Coût à énoncer |
|---|---|---|---|
| Une équipe < 10, fonctionnalités très interdépendantes | **Un contexte unique** + CONTINUOUS INTEGRATION | Contrôle de tout | Coordination totale |
| Deux équipes partagent une partie, coordination étroite | **SHARED KERNEL** | Technologies compatibles, sous-ensemble identifié | Noyau à statut spécial, consultation, tests croisés |
| Dépendance à sens unique + management commun | **CUSTOMER/SUPPLIER** | Objectifs partagés ; budget possible | Négociation, tests d'acceptation côté amont |
| Amont sans motivation, design raisonnable, grande interface | **CONFORMIST** | Pas de direction commune | Modèle non idéal, dépendance approfondie |
| Amont sans motivation, design difficile, interface petite | **ANTICORRUPTION LAYER** | Grand écart conceptuel | Couche complexe à part entière |
| Aucun appel, aucune interaction, aucun partage de données | **SEPARATE WAYS** | Les trois « aucun » (p. 261) | Options fermées, fusion future très difficile |
| Sous-système très demandé, décrit en SERVICES | **OPEN HOST SERVICE** | Nombre significatif d'intégrations | Protocole à concevoir, couplage des autres à l'hôte |
| Échanges multipartites, besoin de stabilité | **PUBLISHED LANGUAGE** | Standard existant à évaluer d'abord | Langage stable, donc distinct du modèle de l'hôte |

**Procédure** : commencer par SEPARATE WAYS (« oui, vous ne les auriez pas inclus si vous n'aviez pas besoin d'intégration — mais soyez vraiment sûrs »), puis, si l'intégration est indispensable, CONFORMIST ou ACL.

**Règle de coût** : « Il y a une surcharge à toute intégration […] L'intégration peut être très précieuse, mais elle est toujours chère. Nous devrions être sûrs qu'elle est vraiment nécessaire » (p. 260).

### ANTICORRUPTION LAYER — les trois erreurs à éviter

1. **Faire circuler des primitives.** « C'est généralement faux » : des différences subtiles de sens naissent de la façon dont les données sont associées dans chaque système (p. 257). Une interface bas niveau retire à l'autre système le pouvoir de son modèle et charge le nôtre d'interpréter des primitives étrangères.
2. **Confondre ACL et transport de messages.** L'ACL traduit des **objets et des actions conceptuels**.
3. **Mélanger les responsabilités.** FAÇADE écrite strictement selon le modèle de l'autre système ; ADAPTER par SERVICE ; traducteur séparé, léger, sans état. Sinon « on finit par créer encore un autre modèle qui n'appartient ni à l'autre système ni à votre propre BOUNDED CONTEXT ».

**Garde-fou de coût** : la parabole de la Grande Muraille (p. 260) — isolation efficace, construction ruineuse. « Le bénéfice des stratégies d'isolation doit être mis en balance avec leur coût. »

### Unifier deux modèles (p. 266-268)

- « **Unifier plusieurs modèles signifie presque toujours créer un nouveau modèle** » : aucun participant n'abandonnera le sien.
- **Minimalisme** : « Une trompe d'éléphant est à la fois plus et moins qu'un serpent, mais le "moins" est probablement plus important que le "plus". Mieux vaut manquer la capacité de cracher de l'eau que d'avoir une fonctionnalité incorrecte de crocs venimeux. »
- « Une intégration profonde entre BOUNDED CONTEXTS différents est impraticable. »

## 3. Transformations

Séparer est facile ; fusionner est difficile. Ne jamais présenter une fusion comme un refactoring ordinaire.

| De → vers | Première étape | Piège |
|---|---|---|
| SEPARATE WAYS → SHARED KERNEL | Installer le **processus** (intégration hebdo, tests, conventions) avant d'écrire du code partagé ; commencer par un petit sous-domaine **hors du cœur** | Vouloir commencer par le cœur |
| SHARED KERNEL → CONTINUOUS INTEGRATION | Intégration continue solide dans chaque équipe, puis circulation des personnes, puis fusion du cœur | « Ne mordez pas plus que vous ne pouvez mâcher » |
| Legacy → nouveau | Une fonctionnalité retirable **par itération**, via l'ACL, suivie du retrait des traductions inutiles | Croire qu'un legacy mal conçu se démonte facilement |
| Protocole ad hoc → PUBLISHED LANGUAGE | Évaluer un standard existant, sinon distiller le cœur de l'hôte | **Assimiler le langage d'échange et le modèle de l'hôte** |

Dans la fusion, l'alternative souvent préférable au SHARED KERNEL est le **transfert de responsabilité** : refactorer les applications pour appeler le modèle favorisé, sans intégration permanente.

## 4. Distillation — trouver le cœur

Une **échelle de coût croissant**. Ne pas sauter d'étape.

| Étape | Pattern | Ce que ça coûte |
|---|---|---|
| 1 | **DOMAIN VISION STATEMENT** | Une page |
| 2 | **HIGHLIGHTED CORE** | Marquage + gouvernance |
| 3 | **GENERIC SUBDOMAINS** | Extraction de packages |
| 4 | **SEGREGATED CORE** | Refactoring étendu, décision collective |
| 5 | **COHESIVE MECHANISMS** | Deep modeling |
| 6 | **ABSTRACT CORE** | Réorganisation |

### CORE DOMAIN

> « Faites réduire le modèle. Trouvez le CORE DOMAIN […] **Rendez le CORE petit.** Affectez les meilleurs talents au CORE DOMAIN […] Justifiez tout investissement dans une autre partie par la façon dont elle soutient le CORE distillé. » (p. 282)

**Le cœur se définit par les histoires que le modèle doit raconter**, pas par la centralité apparente d'un concept (p. 302), ni par les préoccupations du « bottom line » (p. 300). Il dépend du **point de vue** : un modèle de monnaie générique ailleurs peut être le cœur d'une application de trading.

**Le risque le plus insidieux du livre (p. 281)** : les développeurs très qualifiés gravitent vers l'infrastructure ou les problèmes « proprement définissables » — plus intéressants, plus valorisants en CV. Le cœur, « cette partie du modèle qui différencie réellement l'application », est confié aux moins expérimentés. Conséquence : l'application « ne fait jamais rien de convaincant pour les utilisateurs ».

**Arbitrages immédiats** :
- en cas de conflit de temps, choisir le refactoring qui affecte **le plus** le cœur ;
- ce qui doit rester secret, c'est le cœur ;
- garder tout le reste aussi générique que possible.

### GENERIC SUBDOMAINS

Quatre critères : cohésif ; non motivateur du projet ; reconnaissable comme concept d'intérêt général ; **exprimable sans trace de votre métier**.

Quatre options, à trancher explicitement : sur étagère, modèle publié, externalisation (avec **tests d'acceptation écrits**), implémentation interne.

> « **Generic doesn't mean reusable** » (p. 289) : chercher la réutilisabilité va contre la motivation de la distillation. La réutilisation qui compte est celle du **modèle**.

### HIGHLIGHTED CORE — la partie la plus utile en pratique

- Document de distillation : **3 à 7 pages aérées**, compréhensible par les non-techniciens, focalisé sur les abstractions centrales. Trois risques : non maintenu, non lu, multiplie les sources d'information.
- Marquage dans le dépôt : « Faites en sorte qu'il soit sans effet pour un développeur de savoir ce qui est dans le cœur » — support libre (stéréotype, annotation, IDE).
- **Gouvernance** : si la modification n'exige pas de mettre à jour le document → autonomie complète. Si elle l'exige → **consultation**, puis notification de tous et nouvelle version du document.

### SEGREGATED CORE et ABSTRACT CORE

SEGREGATED CORE : partir du cœur, pousser le support dehors, **même si cela sépare des éléments fortement couplés**. Quatre étapes ; le résidu n'a pas d'importance à court terme. Coût accepté : casser un package cohésif, obscurcir certains liens. Décision **collective** : « un individu ne peut agir unilatéralement ».

ABSTRACT CORE : trancher **horizontalement** — factoriser les interfaces que la plupart des interactions traversent. Ne vaut que si ces interfaces correspondent à des **concepts fondamentaux**. « Le processus de factorisation du cœur abstrait n'est pas mécanique » ; déplacer les classes les plus référencées produit « un désordre dénué de sens ».

### Où porter l'effort (p. 306)

Refuser les deux réponses XP : « commencez n'importe où » et « refactorisez juste ce qu'il faut pour finir la tâche » (qui « picore les bords »). Deux règles :
1. Si la racine de la douleur implique le cœur, « serrez les dents et corrigez cela d'abord ».
2. Sinon, améliorer le factoring du cœur, sa ségrégation, et purifier les génériques.

## 5. LARGE-SCALE STRUCTURE — avec prudence

**Optionnelle.** « Puisqu'une structure mal ajustée est pire que pas de structure, mieux vaut ne pas viser l'exhaustivité, mais un ensemble minimal qui résout les problèmes apparus. **Less is more.** » (p. 311)

**EVOLVING ORDER** : « Le problème n'est pas l'existence de règles directrices, mais la **rigidité** et la **source** de ces règles » (p. 310). Laisser la structure évoluer ; ne pas sur-contraindre le détail.

| Structure | Force | Quand |
|---|---|---|
| **SYSTEM METAPHOR** | Très lâche | Une analogie concrète oriente réellement les décisions — et reste révisable |
| **RESPONSIBILITY LAYERS** | Moyenne | Strates naturelles, définies par les **préoccupations des utilisateurs** ; **au plus 4-5 couches** |
| **KNOWLEDGE LEVEL** | Forte, à dose homéopathique | Variabilité réellement méta ; « peut enivrer » |
| **PLUGGABLE COMPONENT FRAMEWORK** | Maximale | Modèle très mûr seulement ; « ni la première structure du projet, ni la seconde » |

**Trois qualités d'une bonne couche (p. 323)** : storytelling (elle raconte le domaine), dépendance conceptuelle (le haut a un sens sur le fond du bas), CONCEPTUAL CONTOURS (elle absorbe un cisaillement de rythme ou de cause).

**Familles récurrentes** : Potential (« que peut-on faire ? »), Operation (« que fait-on ? » — les objets opérationnels référencent les Potential, jamais l'inverse), Decision Support, Policy, Commitment.

**Test d'ajustement** : une bonne structure **change le modèle**. Exemple canonique : un attribut `is preferred` sur un `Transport Leg` s'avère être une politique → extraction d'un `Route Bias Policy` côté Decision Support (p. 318). Et l'association `Cargo → Customer` n'étant traversable que dans un sens, le repository doit exposer `byCustomerId` : « avec l'imposition de la large-scale structure, c'est désormais une exigence ».

**Test d'échec** : si la structure force « beaucoup de choix malcommodes », « elle devrait être évaluée et peut-être modifiée, voire abandonnée » (p. 322).

**Règle d'outillage** : une structure que rien dans le dépôt ne rend visible n'est pas opérante. « Le diagramme n'est pas le modèle. Ce n'est pas non plus la LARGE-SCALE STRUCTURE. » (p. 319)

## Checklist stratégique

- [ ] Chaque modèle a-t-il un nom, une frontière et une raison d'être distincte ?
- [ ] La carte décrit-elle l'existant, avec ses dragons, plutôt qu'un idéal ?
- [ ] Chaque relation inter-contextes est-elle nommée, avec son coût écrit ?
- [ ] Une intégration passe-t-elle par de la donnée brute non traduite ? (erreur ACL classique)
- [ ] Le cœur est-il petit, nommé, visible, confié aux meilleurs ?
- [ ] Les sous-domaines génériques portent-ils encore des traces du métier ?
- [ ] La structure à grande échelle est-elle optionnelle, minimale, avec exceptions signalées ?
- [ ] Chaque règle structurelle rend-elle le développement **plus facile** ? Sinon, la retirer.
