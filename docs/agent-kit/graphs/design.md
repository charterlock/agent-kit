# Note de design — composer des graphes

Cette note garde les décisions qui ont mené au registre. Elle ne remplace pas les sources citées : elle dit ce que le kit a retenu, ce qu'il a écarté, et pourquoi.

## Le problème

Un graphe plat oblige à recopier une méthode dans chaque parcours. La copie dérive : une porte corrigée dans un endroit reste fausse dans l'autre. La composition règle la duplication, mais elle ouvre quatre questions :

1. **Identité** — même exécution ou instance séparée ?
2. **État** — portée partagée ou état propre ?
3. **Interface** — variables implicites ou entrées/sorties explicites ?
4. **Preuve** — la porte du parent couvre-t-elle l'enfant, ou chaque niveau garde-t-il la sienne ?

## Ce que dit l'état de l'art

La distinction la plus utile est celle de BPMN : **embedded subprocess** (même identité, même portée, pas de résultat propre) contre **call activity** (instance séparée, version, mappings d'entrée/sortie, boundary events). Un sous-graphe qui a son propre cycle de vie, sa propre suspension et ses propres portes est un **call**.

Les systèmes matures convergent sur quatre contrats :

| Contrat | Exemples |
|---|---|
| Interface typée | BPMN variable mappings ; LangGraph state schema ; Mastra `inputSchema`/`outputSchema` ; GitHub `with`/`outputs` |
| État et identité | Temporal child workflow (event history propre) ; LangGraph `per-invocation`/`per-thread` ; DBOS workflow ID |
| Échec et annulation | BPMN boundary events ; Temporal `ParentClosePolicy` ; Inngest `NonRetriableError` ; saga/compensation |
| Version | BPMN `bindingType` ; GitHub `@ref` ; migrations LangGraph ; Temporal versioning |

Les frameworks d'agents ajoutent deux questions : **qui décide du tour suivant** (le code ou le modèle) et **comment une suspension remonte**. LangGraph fait remonter les interruptions ; AutoGen GraphFlow et Google ADK exposent des graphes explicites ; OpenAI Agents SDK distingue handoff (LLM) et orchestration par code. CrewAI Flows et LlamaIndex Workflows composent par événements, ce qui découple mais cache les arêtes.

Le catalogue de référence reste les **Workflow Patterns** (WCP1-43) : récursion (WCP22), multi-instance (WCP12-15), annulation (WCP19-20, WCP25), boucle structurée (WCP21). Il donne le vocabulaire des bornes et des régions d'annulation.

## Les sept problèmes durs

| Problème | Solution canonique | Piège |
|---|---|---|
| Interface | mappings, schémas, `with`/`out` | interface implicite = couplage caché |
| État / identité | instance séparée, namespace, workflow ID | état partagé = reprises ambiguës |
| Contrôle | arêtes conditionnelles, routers, `Send`, `Map` | mélanger arêtes statiques et routage dynamique |
| Échec | retry enfant, `ParentClosePolicy`, compensation | retry composé (A→B→C→D) |
| Suspension | interruptions, boundary events, signaux | une suspension qui ne dit pas qui reprend |
| Preuve | event history, traces, artefacts, gates | le modèle juge son propre travail |
| Version | `@version`, `bindingType`, migrations | un appel non épinglé change sous les pieds |

## Ce que le kit a retenu

**Un call versionné, validé statiquement.**

- `uses: nom@version` — le registre `docs/agent-kit/graphs/` résout la version.
- `with` — toutes les entrées déclarées, rien d'autre.
- `out` — lie les sorties.
- `max-depth` — borne la profondeur ; les cycles d'appels sont refusés.
- Le nœud d'appel n'a **ni `check`, ni `gate`, ni `sees`** : la porte est celle du sous-graphe.
- Un sous-graphe appelé a **exactement un `stop`**, **au moins une porte exécutable**, et une `version`.

Le kit ne livre pas d'exécuteur : il livre le contrat et le vérificateur. L'hôte qui exécute un call préfixe les suspensions de l'enfant (`s3.test-design`), mappe son échec sur `fail`, et conserve son histoire comme preuve.

## Ce que le kit a écarté, et pourquoi

| Option | Décision | Raison |
|---|---|---|
| Copie inline | écartée | dérive entre les copies ; aucune identité |
| Call sans version | écarté | le parent change sous ses pieds |
| Porte sur le nœud d'appel | écartée | deux portes peuvent se contredire |
| Récursion | écartée en v1 | il faudrait une borne et une preuve de terminaison ; les cycles sont refusés |
| `map` sur une collection | différée | le parent peut boucler via un nœud de triage ; un combinateur viendra si le besoin est prouvé |
| Exécution enfant avec état propre | différée | elle appartient à l'hôte ; le kit livre le contrat |
| Composition événementielle | écartée | elle cache les arêtes et complique les bornes |

## Ce que la composition ne résout pas

Le call ne rend pas le sous-graphe plus honnête. Si la porte `red` est faible, l'appel hérite de la faiblesse. La preuve externe reste le **rejeu du test sur le code d'avant le correctif** — une commande de CI, pas une propriété du format.

## Sources

- [BPMN call activities — Camunda](https://docs.camunda.io/docs/components/modeler/bpmn/call-activities/)
- [BPMN embedded subprocess — Camunda](https://docs.camunda.io/docs/components/modeler/bpmn/embedded-subprocesses/)
- [Workflow Control-Flow Patterns](http://www.workflowpatterns.com/patterns/control/)
- [Temporal — Child Workflows](https://docs.temporal.io/child-workflows)
- [LangGraph — Subgraphs](https://docs.langchain.com/oss/python/langgraph/use-subgraphs)
- [LangGraph — Graph API](https://docs.langchain.com/oss/python/langgraph/graph-api)
- [Google ADK — Graph workflows](https://google.github.io/adk-docs/graphs/)
- [AutoGen — GraphFlow](https://microsoft.github.io/autogen/stable/user-guide/agentchat-user-guide/graph-flow.html)
- [OpenAI Agents SDK — Orchestration](https://openai.github.io/openai-agents-python/multi_agent/)
- [Mastra — Workflows](https://mastra.ai/docs/workflows/overview)
- [Inngest — step.invoke](https://www.inngest.com/docs/reference/functions/step-invoke)
- [DBOS — Workflows](https://docs.dbos.dev/typescript/tutorials/workflow-tutorial)
