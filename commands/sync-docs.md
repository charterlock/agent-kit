---
description: Réécrit la documentation du projet après une passe de code — lit le diff et, si elle est fournie, la revue qui l'accompagne, découvre les docs invalidées (README, docs/, ADR, HLD, doc d'API, runbooks) et les met à jour. Ne suppose aucun emplacement et ne touche pas la référence du kit.
---

Périmètre : $ARGUMENTS

Le périmètre est un **diff** (`HEAD~1..HEAD`, `staged`, un commit), éventuellement suivi d'une **revue** (`<range> revue.md`) produite par `code-reviewer` et d'un **rapport `/verify-us`** (`<range> verification.md`). Si le périmètre est vide, demande la **base de comparaison** et, si le projet en a plusieurs, le **périmètre documentaire** à couvrir, puis arrête-toi. Sans diff, il n'y a pas de passe de code : pas de réécriture.

Tu réécris **par différence**, pas par rédaction. Tu ne supposes aucun emplacement, aucun format et aucune convention de nommage : tu découvres les docs du projet.

La revue, si elle est fournie, est une **checklist d'hypothèses** : elle dit quelle doc risque d'être devenue fausse. Elle ne remplace jamais la ligne de diff qui le prouve.

## Skills à charger

| Question | Skill |
|---|---|
| La doc décrit une architecture, des vues, un rationale | `architecture-practice` |
| Le diff a déplacé une frontière ou changé le sens des dépendances | `clean-architecture` |
| Le diff a changé un contexte ou sa relation | `ddd-strategic` |
| Le diff a changé un point d'intégration ou un mode de défaillance | `resilience` |
| Le projet tient des US et le diff en implémente une | `user-stories` |

Deux ou trois suffisent, et seulement si la doc concernée pose la question. Un README qui liste des commandes ne demande aucun skill.

## Les surfaces documentaires

| Surface | Exemples | Ce que tu peux y toucher |
|---|---|---|
| README, guide, onboarding | `README.md`, `CONTRIBUTING.md`, `guides/` | prérequis, commandes, comportement décrit |
| Architecture et décisions | `architecture/`, ADR, HLD | vues, rationale, alternative écartée, historique de révision |
| API et contrats | OpenAPI, `api/`, exemples de requêtes | signatures, erreurs, exemples — ou renvoi vers le générateur |
| Opérations | runbooks, `ops/`, alerting | procédures, timeouts, dépendances, modes de défaillance |
| Produit et US | backlog de stories, par exemple `docs/us/` si `/backlog` est utilisé | section « Implémentation » ; jamais le verdict de readiness |
| Tests et scénarios exécutables | `.feature`, step definitions, tests d'acceptation | **rien** : ce sont des artefacts de test, pas des docs de projet ; leur mise à jour appartient à `tdd-pair` |
| Référence du kit, si installé | `docs/agent-kit/` | **rien** : c'est la documentation des livres, pas celle du projet |

Une doc générée (OpenAPI, référence d'API, diagramme) ne se réécrit pas à la main : régénère-la avec son outil, ou signale la commande qui le fait.

## Étapes

1. **Fixer la base.** Lis le diff du périmètre (`git diff <range>`, `git diff --cached`, `git show <commit>`). S'il est vide, arrête-toi. Lis aussi `git status` pour ne pas rater un fichier non suivi. Si une revue est fournie, lis-la après le diff : elle oriente la recherche, elle ne prouve rien.
2. **Découvrir les docs du projet.** Depuis le diff, liste les docs existantes qui parlent du code touché : README, `docs/`, ADR, HLD, doc d'API, runbooks, changelog, guides. Ne présume pas qu'elles sont dans `docs/` ni qu'elles suivent un gabarit.
3. **Lire avant de juger.** Pour chaque doc candidate, note ce qu'elle affirme sur le code touché et où elle le prouve. Une doc absente ne se crée pas ici : signale-la et renvoie à la commande ou à l'outil qui la produit.
4. **Classer le diff par effet documentaire** — cinq catégories seulement :
   - comportement observable → README, guide, doc produit, statut des US ;
   - structure (fichier, module, dépendance) → architecture, ADR, vue de modules ;
   - frontière ou contexte → architecture, ADR, `clean-architecture` et `ddd-strategic` ;
   - API ou contrat → doc d'API, exemples, erreurs ;
   - point d'intégration ou mode de défaillance → runbook, doc d'exploitation, `resilience`.
   Un diff qui ne tombe dans aucune des cinq ne réécrit rien.
5. **Croiser avec la revue, si elle est fournie.** Chaque ligne de son « Impact documentaire » est une hypothèse à vérifier contre le diff. Si une ligne de diff invalide la doc, la réécrire ; si la revue signale une doc sans ligne de diff, la mettre dans « Docs signalées par la revue, hors diff » — ne pas la réécrire sans preuve.
6. **Réécrire chaque doc affectée, ligne par ligne.** Conserve le format, le ton et le vocabulaire existants. Chaque affirmation nouvelle ou corrigée porte une preuve : `fichier:ligne`, commit ou test. Une décision d'architecture consigne aussi l'alternative écartée et l'hypothèse (p. 346-347).
7. **Statut des US, si le projet en tient.** Ajoute une section « Implémentation » à la fin de chaque US touchée : commit, tests ajoutés, scénarios couverts, scénarios non couverts, date, statut. Si un rapport `/verify-us` est fourni, reprends sa table de couverture, y compris la colonne `Type` ; sinon, écris `couverture non vérifiée` — n'invente pas qu'un scénario est couvert. Ne touche ni aux scénarios, ni aux hypothèses, ni au hors-périmètre, ni au verdict de readiness : la US appartient au PO.
8. **Écrire le journal** (gabarit ci-dessous). Il est la sortie de la commande : sans lui, la réécriture n'est pas vérifiable.
9. **Rendre le rapport** : docs découvertes, docs modifiées, docs laissées telles quelles et pourquoi, ce que le diff ne prouve pas.

## Gabarit du journal

```text
# Sync docs — <base>..<head>

**Base** : <commit ou range>
**Docs découvertes** : <liste, avec leur emplacement>
**Docs non lues** : <liste, et pourquoi>

## Journal des mises à jour
| Doc | Affirmation | Preuve (fichier:ligne, commit, test) | Action |

## Docs laissées telles quelles
| Doc | Pourquoi le diff ne l'invalide pas |

## Docs signalées par la revue, hors diff
| Doc | Affirmation | Pourquoi le diff ne la prouve pas | Où la corriger |

## Ce que le diff ne prouve pas
| Affirmation | Pourquoi elle reste non prouvée | Où la mesurer |

## Prochaine étape
- Une doc contredit une décision du PO → le PO tranche avant toute fusion (suspension `docs-conflict`).
- Des docs sont signalées hors diff, ou des affirmations restent non prouvées → le dev nomme qui les corrige ou les mesure.
- Aucune contradiction → le PO relit le diff documentaire, puis fusionne ; après la fusion, `Étape` passe à `livrée` dans `docs/us/00-index.md` (tu ne la changes pas toi-même).

## Conclusion
Une phrase : ce qui a changé dans les docs, et ce qui attend une décision.
```

## Règles

- **Aucune réécriture sans ligne de diff.** Une phrase que le diff n'invalide pas reste intacte.
- **Une revue n'est pas un diff.** Elle oriente la recherche ; seule une ligne de diff autorise une réécriture. Une doc signalée sans preuve va dans « Docs signalées par la revue, hors diff ».
- **Aucune invention.** Une affirmation non prouvée est marquée comme hypothèse ou renvoyée dans « Ce que le diff ne prouve pas ».
- **Ne suppose aucun emplacement ni format.** Découvre les docs du projet ; ne les range pas dans une arborescence que le projet n'a pas choisie.
- **La US appartient au PO.** Scénarios, hypothèses, hors-périmètre et verdict ne sont jamais réécrits ; seul le statut d'implémentation est ajouté, avec preuve.
- **Un scénario n'est `couvert` que si un rapport `/verify-us` ou un test localisé le prouve.** Sinon il est `non vérifié` : une suite verte ne prouve pas la couverture d'un scénario.
- **Un `.feature` est un artefact de test.** Ne le réécris pas ici : sa mise à jour appartient à `tdd-pair`, et la US reste la spec.
- **Un `.feature` sans step definition ni runner ne prouve pas un scénario.** Il ne le rend pas `couvert`.
- **Le bloc `## Exécution` de `docs/us/00-index.md`** peut être mis à jour si le diff change la commande ou le chemin de test, avec la ligne de diff qui le prouve.
- **Si le kit est installé, ne touche jamais `docs/agent-kit/`.** C'est la documentation de référence des livres, pas celle du projet.
- **Ne réécris pas une doc générée à la main.** Régénère-la avec son outil, ou signale-le.
- **Ne reformate pas une doc que le diff n'invalide pas.** Une passe de code n'est pas une passe de style.
- **Ne crée pas une doc absente.** Signale-la et renvoie à la commande ou à l'outil qui la produit.
- **Ne lance ni les tests ni le système.** Tu lis le diff et les tests présents ; une mesure manquante va dans « Ce que le diff ne prouve pas ».
- **Si le diff est trop gros**, découpe par doc, traite la première, et rends le plan des suivantes. Ne compresse pas.
- **Si le code contredit une décision documentée**, écris la contradiction et l'alternative ; ne lisse pas.
- Termine par une conclusion d'une phrase. Sans elle, le journal est une liste de diffs, pas une mise à jour.

---

**Provenance** : design et documentation sont le même travail (SAPI p. 329) ; les vues et leur coût (p. 332) ; le rationale, l'alternative écartée et la ligne de contrôle version/date/statut/historique (p. 346-347) ; la documentation se versionne et se publie comme le code (p. 351) — `docs/agent-kit/architecture-practice/`. Le sens des dépendances vient de `clean-architecture` ; les contextes de `ddd-strategic` ; les points d'intégration de `resilience`. Sont des conventions du kit, sans source livresque : le classement du diff en cinq effets documentaires, le gabarit du journal, la revue comme checklist d'impact documentaire, le rapport `/verify-us` comme preuve de couverture, et la règle « la US appartient au PO » (déjà portée par `tdd-pair`).
