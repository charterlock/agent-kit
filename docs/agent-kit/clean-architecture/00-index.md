# Clean Architecture — carte de lecture

Référence de travail pour les agents qui **décident d'une structure de code** : dépendances, frontières, composants, et ce qui doit rester un détail.

**Source** : Robert C. Martin, *Clean Architecture: A Craftsman's Guide to Software Structure and Design*, Prentice Hall, 2017. PDF de **429 pages**. Cet exemplaire n'a **pas de folio imprimé** : toutes les références (`p. 197`) renvoient à la **page du PDF**, pas à celle de l'édition papier.

## Ce que ce kit contient

| Fichier | Chapitres | Contenu | Pages |
|---|---|---|---|
| `01-design-and-values.md` | 1-2 | Coût du désordre, « signature d'un désordre », comportement vs structure | 27-42 |
| `02-paradigms.md` | 3-6 | Les trois paradigmes comme retraits de pouvoir | 43-74 |
| `03-solid.md` | 7-11 | SRP, OCP, LSP, ISP, DIP — la version de Martin, pas le mnémonique | 75-104 |
| `04-component-principles.md` | 12-14 | REP, CCP, CRP, ADP, SDP, SAP ; métriques d'instabilité | 105-140 |
| `05-architecture-and-boundaries.md` | 15-19 | Quatre dimensions, indépendance, tracer des lignes, anatomie, politique et niveau | 141-184 |
| `06-clean-architecture.md` | 20-25 | Règles métier, Screaming Architecture, **la Dependency Rule**, Humble Object | 185-218 |
| `07-details-and-cases.md` | 26-34 | Main, services, tests, embarqué, base, web, frameworks, étude de cas, chapitre de Simon Brown | 219-292 |
| `08-appendix-archaeology.md` | A | Archéologie de systèmes des années 1960-70 | 294-334 |
| `09-quick-reference.md` | 7-34 | Synthèse écrite par le kit, **pas un chapitre** : coût des frontières, composants, SOLID, Screaming Architecture, Humble Object, détails, signaux d'alerte, checklist, refus. Chargée à la demande par le skill `clean-architecture` | — |

## Les chapitres et ce qu'ils règlent

| Ch. | Titre | Question à laquelle il répond | Page |
|---|---|---|---|
| 1 | What Is Design and Architecture? | Pourquoi le désordre coûte-t-il plus cher que le bug ? | 27 |
| 2 | A Tale of Two Values | Comportement ou structure : que défend-on en dernier recours ? | 36 |
| 3 | Paradigm Overview | Que change un paradigme, au fond ? | 43 |
| 4 | Structured Programming | Pourquoi le `goto` a disparu, et ce que cela a légué | 46 |
| 5 | Object-Oriented Programming | Quelle promesse de l'OO tient réellement ? | 52 |
| 6 | Functional Programming | Pourquoi l'immuabilité est une contrainte architecturale | 65 |
| 7 | SRP | Une classe, combien de raisons de changer ? | 75 |
| 8 | OCP | Où placer l'abstraction sans l'anticiper ? | 82 |
| 9 | LSP | Quand un sous-type casse l'architecture, pas le code | 89 |
| 10 | ISP | Pourquoi une dépendance inutile est une dette | 95 |
| 11 | DIP | Qui possède l'interface : le stable ou l'instable ? | 99 |
| 12 | Components | Qu'est-ce qu'une unité de déploiement ? | 105 |
| 13 | Component Cohesion | REP, CCP, CRP : lequel sacrifier ? | 112 |
| 14 | Component Coupling | Cycles, stabilité, abstraction | 119 |
| 15 | What Is Architecture? | À quoi sert l'architecture, si ce n'est à faire marcher le système ? | 141 |
| 16 | Independence | Quelles indépendances faut-il préserver ? | 151 |
| 17 | Boundaries: Drawing Lines | Où tracer une ligne, et quand ne pas la tracer | 161 |
| 18 | Boundary Anatomy | Combien coûte une frontière selon sa forme physique | 174 |
| 19 | Policy and Level | Dans quel sens pointent les flèches | 180 |
| 20 | Business Rules | ENTITIES et USE CASES : deux règles, deux niveaux | 185 |
| 21 | Screaming Architecture | Que crie la structure de votre projet ? | 191 |
| 22 | The Clean Architecture | Le modèle en cercles et la règle unique | 195 |
| 23 | Presenters and Humble Objects | Comment rendre testable ce qui ne l'est pas | 202 |
| 24 | Partial Boundaries | Faut-il toujours une frontière complète ? | 206 |
| 25 | Layers and Boundaries | Combien de couches, et où s'arrête l'abstraction | 210 |
| 26 | The Main Component | Où vit la composition du système | 219 |
| 27 | Services: Great and Small | Les services sont-ils une architecture ? | 224 |
| 28 | The Test Boundary | Les tests sont-ils des composants ? | 233 |
| 29 | Clean Embedded Architecture | Le firmware peut-il rester propre — par James Grenning | 237 |
| 30 | The Database Is a Detail | La base est-elle un modèle ? | 255 |
| 31 | The Web Is a Detail | Le web est-il une architecture ? | 261 |
| 32 | Frameworks Are Details | Que coûte un framework ? | 265 |
| 33 | Case Study: Video Sales | La règle appliquée de bout en bout | 269 |
| 34 | The Missing Chapter | Une autre organisation du code — par Simon Brown | 275 |
| A | Architecture Archaeology | Ce qui survit à quarante ans | 294 |

## Où chercher quoi

| Question concrète | Fichier | Page |
|---|---|---|
| « Pourquoi ce code est-il de plus en plus lent à modifier ? » | `01` | 30-35 |
| « Faut-il livrer la fonctionnalité ou préserver la structure ? » | `01` | 38-40 |
| « Ce framework impose-t-il sa structure ? » | `02`, `07` | 65-71, 265-268 |
| « Cette classe a-t-elle une seule responsabilité ? » | `03` | 75-81 |
| « Pourquoi ce composant est-il impossible à changer ? » | `03`, `04` | 99-104, 126-136 |
| « Comment casser un cycle de dépendances ? » | `04` | 119-125 |
| « Où tracer la frontière entre métier et infrastructure ? » | `05`, `06` | 161-184, 195-200 |
| « Dans quel sens doit aller une dépendance ? » | `06` | 197 |
| « Ma structure raconte-t-elle le métier ? » | `06` | 191-194 |
| « Comment tester ce qui est collé à l'UI ou à la base ? » | `06` | 202-205 |
| « La base de données doit-elle être remplaçable ? » | `07` | 255-260 |
| « Un service = un composant indépendant ? » | `07` | 224-232 |

## Trois parcours de lecture

**Agent qui crée un projet** — `06` (la règle et les cercles), `05` (tracer les lignes), `04` (composants). Le reste à la demande.

**Agent qui relit une architecture existante** — `01` (le coût), `03`/`04` (principe violé), `06` (Dependency Rule) puis le chapitre du détail suspecté (`07`).

**Agent qui doit décider d'un framework, d'une base ou d'un découpage en services** — `07` d'abord, `05` ensuite pour évaluer le coût de la frontière.

## Ce que le livre répète

1. **Design et architecture sont la même chose** : « The goal of software architecture is to minimize the human resources required to build and maintain the required system » (p. 28).
2. **Les paradigmes retirent des pouvoirs**, ils n'en ajoutent pas : `goto`, pointeur de fonction, affectation (p. 43-44).
3. **La structure se défend, même contre la fonctionnalité** : « fight for the architecture » (p. 40).
4. **La Dependency Rule est la seule règle** : « Source code dependencies must point only inward, toward higher-level policies » (p. 197).
5. **L'architecture est passive** : elle ne fait pas fonctionner le système, elle laisse ouvertes les options de développement, déploiement, fonctionnement et maintenance (p. 142).
6. **La base, le web, les frameworks et le `Main` sont des détails** : « The Main component is the ultimate detail—the lowest-level policy » (p. 219).

## Ce que le livre ne donne pas

- **Aucune méthode de migration.** Les principes disent quoi préserver, pas comment découper un monolithe existant.
- **Aucune mesure empirique.** La « signature d'un désordre » du chapitre 1 est une figure illustrative, pas une étude ; le livre l'assume comme un argument, pas comme une preuve.
- **Aucun code réutilisable.** Les exemples (Java, C++, Ruby) illustrent un raisonnement ; ils ne se copient pas.
- **Deux chapitres ne sont pas de Martin** — ch. 29 par James Grenning (p. 237), ch. 34 par Simon Brown (p. 275) — et le second propose une organisation différente de la sienne : c'est la seule divergence interne assumée.
- **Rien sur la cohérence des données distribuées.** Le livre traite la frontière entre services, pas les transactions entre eux.
- **L'annexe est une autobiographie technique** : elle éclaire les décisions d'époque, elle ne fournit pas de règle.

## Provenance

PDF de 429 pages (EPUB converti), texte extractible, sans pagination imprimée. Les figures sont des images et n'apparaissent pas dans l'extraction : les digests le signalent et ne décrivent que ce que le texte en dit. Aucune lacune de texte détectée sur les chapitres 1 à 34 et l'annexe.
