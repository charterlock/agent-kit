# Chapters 1 to 3 — Strategic modeling (p. 1-112)

These three chapters establish the **strategic** part of DDD: deciding whether the project deserves the investment, naming what distinguishes the business, splitting the model into linguistically watertight contexts, then mapping relationships between those contexts. The tactical part only comes afterward.

Vernon does not replace Evans: he tools him. He adds a scoring grid (table 1.1), an anemia self-diagnostic (table 1.2), the **problem space / solution space** distinction, a naming convention (`Name-of-Model Context`), the context map as a hand-drawn working object, and the vocabulary of **DDD-Lite**. The relationship patterns are "largely quoted from [Evans]" (p. 92).

A thesis runs through all three chapters: **language is the boundary**. A context is measured by the ambiguity it removes, not by the number of components it contains.

---

## 1. DDD is an investment

Bug-free software is not thereby well-modeled software (p. 1). DDD targets the point where "our design is exactly the way the software works" (p. 1).

DDD provides two families of tools (p. 7):

| Family | Question | Object |
|---|---|---|
| **Strategic** | Which investments? Which assets to reuse? Who to involve? | contexts, subdomains, map |
| **Tactical** | How to build an elegant model? | ENTITIES, VALUE OBJECTS, AGGREGATES, EVENTS |

The strategic is not the noble phase and the tactical the execution: **the tactical costs more** than the strategic (p. 34). Hence the need for an entry criterion.

### What DDD is not

Neither a technology matter — "DDD is not first a technology matter" (p. 2), its central principles being "discussion, listening, understanding, discovery, and business value" (p. 2-3) — nor a ceremonious process (it leans toward test-first, p. 37-38), nor a model of the real world: when the useful and the realistic diverge, "DDD chooses the useful" (p. 9).

### The entry cost, stated plainly

- The learning curve "can be steep" (p. 2).
- It takes time to discover the language instead of coding in techno-babble (p. 29).
- It takes the commitment of **at least one real expert**: without them, "you will not discover deep domain knowledge" (p. 29).
- Developers' way of thinking must change: less technical, more business-oriented (p. 30).
- An expert is not a job title: they are the people who know the business better than anyone (p. 3).

The decision is structuring, so it is made early: "once a major architecture decision has been made and several use cases developed, we are usually stuck with it" (p. 13).

### The DDD Scorecard (table 1.1, p. 11-12)

A row applies to the project → write the points in the right-hand column. Total **7 or more**: "seriously consider DDD" (p. 10). The six rows add up and cap at 15.

| If your project… | Points | Book's clarification |
|---|---|---|
| is purely data-centric, eligible for CRUD (each operation = one Create/Read/Update/Delete request) | **0** | "do not waste your company's time and money with DDD" (p. 11) |
| requires 30 business operations or fewer | **1** | 25 to 30 **business methods**, not 25 to 30 service interfaces (p. 11) |
| has 30 to 40 user stories or use-case flows | **2** | "your system may be entering DDD territory" (p. 11) |
| will not be complex now, but **will become so** | **3** | at the slightest hint of moderate complexity, "lean toward DDD" (p. 11-12) |
| will see its features change often over several years | **4** | one cannot predict that changes will be simple (p. 12) |
| concerns a domain you do not understand because it is new | **5** | nobody has done it before: complex, or deserving analytical examination (p. 12) |

Three warnings about using the score:

1. The simple/complex boundary is not obvious — "it is not because an application is not pure CRUD that it deserves DDD" (p. 11).
2. Developers systematically underestimate complexity and effort (p. 11).
3. The score guides a judgment, it does not replace it: managers and the team decide together whether the system "deserves the cost of a DDD investment" (p. 10).

### Why it is worth the investment

Eight benefits are listed (p. 26-29): useful domain model, more precise definition of the business, experts contributing to the design, better user experience, clean boundaries, better-organized enterprise architecture, agile and continuous modeling, new strategic and tactical tools.

Two are operational:

- **Zero translation** between experts, developers, and software: "not a few translations. Zero" (p. 7).
- **Design is code, code is design** (p. 7). A whiteboard drawing "is not the design, just a way to discuss model challenges" (p. 20).

---

## 2. The ANEMIC DOMAIN MODEL

### The two-question diagnosis (table 1.2, p. 13-14)

| Question | Yes / No |
|---|---|
| Does the "domain model" have only public getters and setters, and little or no business logic — objects that are merely holders of attribute values? | |
| Do the components that use it concentrate most of the business logic, and call these getters and setters heavily? (Service or Application layer — never the user interface) | |

Reading the result (p. 14):

- **No / No**: the domain is in good health.
- **Yes / Yes**: the "domain model" is "very, very sick. It is anemic".
- **Yes / No** or **No / Yes**: denial, or "another neurological disorder caused by anemia". Re-examine.

The instruction is explicit: the answer to both questions must be an emphatic "yes" or an emphatic "no". No mixed answers.

### Why it is serious

Anemia makes you pay "most of the high cost of developing a domain model" for "little or no benefit" (p. 14). The concrete cost is object-relational mapping: a lot of time converting objects to storage and back.

The verdict is harsher than Fowler's: "what you have is not a domain model at all, but just a data model projected from a relational model" (p. 14). It is an impostor, "perhaps closer to the definition of Active Record"; the team can simplify its architecture by admitting it is actually using a form of Transaction Script (p. 14).

### Historical causes

Vernon rejects the lazy explanation ("procedural mindset") and gives three, dated (p. 15):

1. **Copied sample code.** Examples aim to demonstrate an API "in the simplest possible way", hence with getters and setters, then are copied "without a second thought for design" (p. 14).
2. **Visual Basic.** Properties and property sheets in the form designer made it popular: a few controls, a full sheet, a Windows application in minutes (p. 15).
3. **The JavaBean standard, then Hibernate.** JavaBean is specified for visual programming tools; almost all frameworks and libraries "jumped on the bandwagon", including Hibernate. Yet at first, any persisted model had to expose public getters and setters for each attribute: even a behavior-rich POJO had to expose its innards (p. 15).

Nuance Vernon insists on adding: this critique of Hibernate is **historical**. Hibernate has long supported hidden accessors and direct field access (p. 15). Today's problem is no longer the ORM, it is the reflex. Web frameworks extended the effect: hence "anemia everywhere" (p. 16).

### The `saveCustomer()` example and its three defects

The method takes twelve parameters, reads the customer, creates it if it does not exist, then calls twelve setters and saves (p. 16-17). A second version adds an `if (param != null)` around each setter: every parameter becomes optional (p. 18).

What the code does not say: "we have no idea, not exactly, of the business situations in which this `saveCustomer()` method is used" (p. 17). The original intent and the motivations for changes have disappeared "a few weeks or a few months" after creation (p. 17).

The `null`-based version can serve "at least a dozen business situations" (p. 18-19). It "could fail in more ways than it can work correctly" (p. 19). You must read the database to know the constraints — and discover that they are missing or incomplete (p. 19).

The three problems, numbered by Vernon (p. 19):

1. The `saveCustomer()` interface reveals almost no intent.
2. Its implementation adds hidden complexity.
3. The `Customer` "domain object" is not an object: it is a mute data holder.

Clinical name: **anemia-induced memory loss** (p. 19). Experts cannot help: "they would have to be programmers to understand the code" (p. 19).

### The repair

Three moves, in the book's order:

1. **Name the business goals on the object.** `Customer` exposes `changePersonalName`, `relocateTo`, `disconnectHomeTelephone`, `primaryEmailAddress`… instead of twelve setters (p. 23).
2. **One flow per Application Service method.** `changeCustomerPersonalName` does only that, and no longer requires "ten `null`s after the first-name and last-name parameters" (p. 24).
3. **Put the rules into behavior.** `backlogItem.commitTo(sprint)` replaces `setSprintId()` + `setStatus()`: the guard "must be planned for a release" is in the method, disengagement from another sprint too, and the event is published at the right moment (p. 32-34).

The contrast is clear: in the data version, the client must know what to modify; if it changes the status without the sprint, or vice versa, nothing signals it (p. 32). And publishing the event from the client "would leak domain logic out of the model. Bad" (p. 34).

Honest cost: the second version requires "more thought, more effort, more collaboration" — but "not to the point that DDD becomes heavy" (p. 34).

---

## 3. UBIQUITOUS LANGUAGE

### The definition, and the three misinterpretations

Vernon first eliminates three false answers (p. 20-21):

| Proposal | Answer |
|---|---|
| "It is the language of the business." | "Well, no." |
| "It is adopting the industry's standard terminology." | "No, not really." |
| "It is the jargon used by domain experts." | "Sorry, but no." |

The definition: "The UBIQUITOUS LANGUAGE is a shared language developed by the team — a team composed of both domain experts and developers" (p. 21).

It is therefore **not the experts' jargon imposed on developers**: "it is not just a bunch of business jargon forced on developers" (p. 21). It is a **fabricated** language, with experts as a strong but not exclusive influence, "more centered on the way the business itself thinks and operates" (p. 21).

### Consensus, compromise, quality

- Experts disagree among themselves, and "they are indeed wrong on some points" because they have not thought of every case (p. 21).
- The team moves by "consensus and compromise" to find the best concepts, terms, and meanings (p. 21).
- But it "never compromises on the quality of the language" — only on the choice of concepts (p. 21).
- The language lives: it grows and changes "like any living language" (p. 21).

### The three-sentence test (table 1.4, p. 22)

The domain is flu vaccine administration.

| Formulation | Code produced | Verdict |
|---|---|---|
| "We don't care, just code it." | `patient.setShotType(TYPE_FLU); setDose(); setNurse();` | far off the mark |
| "We give flu shots to patients." | `patient.giveFluShot();` | better, but concepts are missing |
| "Nurses administer flu vaccines to patients in standard doses." | `vaccines.standardAdultFluDose(); nurse.administerFluVaccine(patient, vaccine);` | what the team wants to convey |

The third sentence is not prettier: it is **more accurate**. It brings out the vaccine as an object, the dose as a concept, and the nurse's role as an actor.

### Capturing the language

Four practices (p. 22-23): draw the physical and conceptual domain and label names and actions, avoiding any UML ceremony that stifles discussion; keep a glossary of simple definitions, listing **alternative terms, those that promised and those that failed, and why**; failing that, produce a document with informal drawings, the aim being to make terms emerge; have the rest of the team review, and edit without mercy.

### The most counterintuitive point

Capturing artifacts are **disposable**. Drawings, glossaries, and documents "will very likely become obsolete" (p. 23). What remains, and is the only thing that counts: "the team's speech and the model in the code" (p. 23).

### Ubiquitous, but not universal

Seven points (p. 25). "Ubiquitous" means "everywhere present", not "universal". There is **one UBIQUITOUS LANGUAGE per BOUNDED CONTEXT**. Contexts are "relatively small", large enough "only to capture the ubiquitous language of the isolated business domain, and no more". The language is ubiquitous only within the context's team. Every serious project has several contexts, hence several languages, with partial overlaps. And "if you try to apply a single UBIQUITOUS LANGUAGE to an entire enterprise, or worse, universally across several enterprises, you will fail".

Application instruction: in the context, "reject all concepts that are not part of the agreed language" (p. 25).

And the two-pillar rule: UBIQUITOUS LANGUAGE and BOUNDED CONTEXT are the two pillars of DDD, and "one does not hold properly without the other" (p. 20).

---

## 4. DOMAIN and SUBDOMAIN

### DOMAIN

"A DOMAIN, in the broad sense, is what an organization does and the world in which it does it" (p. 44). Each organization has its kingdom of know-how and its way of operating. When developing for it, you work in its DOMAIN.

The term is overloaded: it designates sometimes the whole business, sometimes a precise area. Vernon then qualifies: CORE DOMAIN, SUBDOMAIN (p. 44).

Decisive point: the words "domain model" must not suggest that **one** model of the whole enterprise is needed. An attempt to define the business of an even moderately complex organization "in a single totalizing model" will be "at best extremely difficult" and "usually fails" (p. 44).

### The three natures of subdomains

| Type | Definition (p. 51-52) | Investment |
|---|---|---|
| **CORE DOMAIN** | part of the domain "of primary importance to the success of the organization"; the business must excel there | maximum priority, highly knowledgeable experts, best developers, room to maneuver |
| **SUPPORTING SUBDOMAIN** | models an essential but non-core aspect; the business creates it because it is "somewhat specialized" | important, without obligation of excellence |
| **GENERIC SUBDOMAIN** | captures "nothing special to the business", but is required by the solution | important, without obligation of excellence; candidate for purchase |

"Being Supporting or Generic does not mean unimportant" (p. 52). The difference is not usefulness, it is **the obligation to excel**.

### Problem space / solution space

This is chapter 2's major conceptual contribution (p. 57):

| Space | Content | Tool |
|---|---|---|
| **Problem space** | the CORE DOMAIN to build + the SUBDOMAINS it must use | SUBDOMAINS, to split the problem |
| **Solution space** | one or more BOUNDED CONTEXTS, that is, concrete software models | BOUNDED CONTEXT, software realization |

The subdomains of the problem space "differ from one project to another", since they serve to explore a given strategic problem (p. 57). The solution space, for its part, is constrained by existing technology and the assets to create (p. 59).

### Aligning 1:1, without making it a dogma

- The one-to-one alignment subdomain ↔ context is "a desirable goal": it separates models by business objective and welds problem space and solution space together (p. 58).
- It is achievable on greenfield. On legacy, "SUBDOMAINS often intersect BOUNDED CONTEXTS" (p. 58).
- A context may cover several subdomains; several contexts may serve the same subdomain (p. 57-58).
- You can logically split a large context into subdomains for analysis, without claiming to have refactored the software (p. 46). That is what figure 2.1 does: dotted lines are conceptual, solid lines show actual integrations.

### The mapping service case (p. 61)

It gives the relativity test of the core:

- For the company developing the Inventory Context, mapping is a **GENERIC SUBDOMAIN**: nothing special, several possible vendors, can be changed.
- For the organization selling the mapping service, it is its **CORE DOMAIN**: it must constantly refine its model to retain subscribers.
- And in the solution space, the external service is not in the Inventory Context: the two languages are "mutually exclusive", so they are two contexts, with at minimum a minimal translation (p. 61).

Conclusion: **the core is defined from the viewpoint of the subject who invests**, not in the absolute.

### The evaluation questions

Problem space (p. 58): name and vision of the CORE DOMAIN; concepts that are part of it; SUBDOMAINS needed; who does what; can the right teams be assembled.

Solution space (p. 59): reusable assets; assets to acquire or create; existing and upcoming integrations; effort required; probability of success of each project; where languages differ completely; where there is overlap of concepts and data; how these overlaps are translated; which context carries the CORE DOMAIN and which tactical patterns will be used there.

Keep the evaluation high-level but rigorous, and ensure "all stakeholders are aligned and committed" (p. 59). To decide: "ask the domain experts" (p. 52).

---

## 5. BOUNDED CONTEXT

### Definition

"A BOUNDED CONTEXT is an explicit boundary within which a domain model exists" (p. 62). Inside, all terms and sentences of the UBIQUITOUS LANGUAGE have a specific meaning, and the model reflects the language accurately.

It is "primarily a linguistic boundary" (p. 62). The good-usage test is one sentence: in two explicitly different models, objects with the same name have different meanings; the boundary makes each meaning certain.

### What the context is not

- **Not an artifact**: "it is not a component, a document, or a diagram" — hence not a JAR or a DLL, even if those can be used to deploy it (p. 62, 71).
- **Not a technical split**: a technical component "does not define the context" (p. 71).
- **Not a global model**: seeking a single global meaning for each concept is a trap; agreement is already unlikely in a small company, and impossible to obtain from all actors in a large one (p. 62).

### The word "Account" test (table 2.1, p. 63)

| Context | Meaning | Example |
|---|---|---|
| **Banking Context** | record of debits and credits indicating a customer's financial state | Checking Account, Savings Account |
| **Literary Context** | set of literary expressions about one or more events | *Into Thin Air: A Personal Account of the Mt. Everest Disaster* |

Nothing in the name `Account` distinguishes the two. Only the name of the conceptual container — the context — does: "context is king" (p. 63).

The book's case (p. 64-65) goes further: conceptualization, contract, editing, layout, translation, manufacturing, marketing, sales, shipping. "Is there a single correct way to model a Book? Absolutely not." Each stage has its definition; identity circulates, the model does not. A central model would produce "a lot of confusion, disagreement, and conflict, and little deliverable software".

### What the context contains

The model is "the principal occupant", but not the only one (p. 66-68):

| Element | Inside? | Condition |
|---|---|---|
| Domain model | yes | always |
| Database schema | yes | if driven by the model; outside if pre-existing or imposed by another team |
| User interface views | yes | if they render the model and trigger its behaviors |
| Application services | yes | security management, transactions, facade to the model |
| REST / SOAP / messaging entry points | yes | these are the exposed services |
| Smart UI | no | explicitly rejected anti-pattern |

Summary formula: the context "primarily encapsulates the UBIQUITOUS LANGUAGE and its domain model", but also includes "what exists to interact with the model and support it" (p. 68).

### Size

"A BOUNDED CONTEXT should be as large as needed to fully express its UBIQUITOUS LANGUAGE" (p. 68). The reference is musical: the emperor tells Mozart there are "simply too many notes"; Mozart answers "there are just as many notes as I required, neither more nor less" (p. 69). The right number of MODULES, AGGREGATES, EVENTS, and SERVICES is that.

Two symmetrical errors (p. 69): **too tight**, gaping holes and vital contextual concepts missing; **too bloated**, waters so troubled that the essentials can no longer be seen.

### The two causes of a badly sized context

1. **Architectural influence.** The way a platform, framework, or infrastructure conditions packaging and deployment makes the context treated as a technical boundary (p. 70).
2. **Task allocation.** Splitting to give smaller lots to available developers. "There is no need to impose false boundaries to manage technical resources" (p. 70).

In both cases, "the language fragments and loses its expressiveness" (p. 70). The remedy is tactical: well-chosen MODULES can collapse several pseudo-contexts into one, and also serve to distribute responsibilities (p. 70).

### Technical alignment and team size

In Java, the top-level package often carries the context name (`com.mycompany.optimalpurchasing`), then subdivides by architectural responsibility: `presentation`, `application`, `domain.model`, `infrastructure` (p. 71). The context can be deployed as one or more JARs, WARs, or EARs, with independent versioning of loosely coupled parts (p. 72); in .NET, assemblies and DLLs play the same role, the manifest recording versions and dependencies (p. 72).

But: "one team should work in one BOUNDED CONTEXT" (p. 71). Two distinct teams produce "a divergent and poorly defined UBIQUITOUS LANGUAGE" (p. 72). People can be assigned elsewhere; responsibility for the language cannot.

### The duplicated-objects signal

If the same objects appear identically in several contexts, "it is probably a modeling error, unless both contexts use a SHARED KERNEL" (p. 66). Correct separation is recognized by **different** properties and operations.

---

## 6. SaaSOvation: a real split

Three contexts, aligned one-to-one on three subdomains after the fact (p. 73):

| Context | Subdomain | Product | Role |
|---|---|---|---|
| **Collaboration Context** | Supporting | CollabOvation | collaborative tools, add-on to ProjectOvation |
| **Identity and Access Context** | Generic | IdOvation | tenants, users, groups, roles |
| **Agile Project Management Context** | Core | ProjectOvation | Scrum: products, backlogs, releases, sprints |

### The initial error: two models in one

The CollabOvation team starts in **DDD-Lite**: it takes tactical patterns for the technical benefit, without discovering or cultivating the UBIQUITOUS LANGUAGE, and without BOUNDED CONTEXTS or mapping (p. 41). Result: "core concepts were mixed with generic concepts, creating two models in one" (p. 53).

The symptom is linguistic. A `Forum`, a `Post`, a `Discussion`, a `Calendar` are coupled to `User` and `Permission`. The senior developer decides: "the linguistics are wrong here" (p. 54). `User` and `Permission` are identity and access concepts — security concepts. The correct concepts of the collaborative context are `Author`, `Owner`, `Participant`, `Moderator` (p. 54, 78).

The faulty code is shown (p. 75-76): `Forum.startDiscussion(String aUsername, String aSubject)` queries a `userRepository`, tests `user.hasPermissionTo(Permission.Forum.StartDiscussion)`, then reassembles three author attributes by hand. Vernon's comment: "it was really bad design" (p. 76). Developers should not even be able to reference `User` here, much less a REPOSITORY. And the missing concept — `Author` as a VALUE OBJECT — was missed.

### The way out, in two steps

1. **SEGREGATED CORE as an intermediate step.** Two options are examined (p. 77): RESPONSIBILITY LAYERS (rejected — these layers serve large-scale models, and these concepts have no business being in the core) and SEGREGATED CORE (retained). The pattern applies when "the essential part of the model is obscured by a large amount of supporting capability" (p. 77). The code is moved into separate modules; Application Services check security and permissions before calling the core; `Forum.startDiscussionFor(navigation, author, subject)` now knows only collaborative concepts (p. 77-79).
2. **Separate BOUNDED CONTEXT.** Identity and Access becomes an autonomous context, a GENERIC SUBDOMAIN for the other two, product named IdOvation (p. 80). It carries `Tenant`, `Group`, `Role`, `User`, `Person`, `RegistrationInvitation`, and publishes past-tense Domain Events: `TenantProvisioned`, `UserPasswordChanged`, `PersonNameChanged` (p. 81).

### The lesson transferred to the core

When ProjectOvation starts, the temptation is to start from a **branch of CollabOvation's source code**. "That would have been a huge mistake" (p. 82). The team refuses: the roles `ProductOwner` and `TeamMember` are created **within** the agile context, from the users and roles managed by IdOvation (p. 82-83).

And the model remains autonomous: if IdOvation or CollabOvation goes down, ProjectOvation keeps working, with a brief accepted delay (p. 83).

### The same word, two types

`Discussion` exists in both contexts. In Collaboration, it is an AGGREGATE managing `Post`s. In Agile PM, it is a VALUE OBJECT holding only a reference to the actual discussion (p. 107-108). Same name, different state and behavior: the context decides, not the dictionary.

Same for `Product`: a Scrum product with `BacklogItem`s has nothing to do with an item in a cart. "The team did not need to name it `ScrumProduct` to communicate the difference" (p. 84).

---

## 7. CONTEXT MAP

### Why it is indispensable

An isolated context leaves problems unresolved for lack of an overview. The map serves two functions (p. 88):

1. **Inventory**: which systems must I integrate, with what type of relationship.
2. **Cross-team communication catalyst**: it makes explicit what each party assumes.

The canonical misunderstanding example (p. 89): your team believes it is in CUSTOMER-SUPPLIER with a legacy monolith; the legacy only provides what it already has, so you are actually in **CONFORMIST**. "This invisible but real relationship could delay your delivery or even cause your project to fail."

The Evans quote Vernon takes up (p. 89): identify each model and define its context, name each context and make those names part of the UBIQUITOUS LANGUAGE, describe contact points exposing translation and highlighting shared parts.

### How to draw it

| Rule | Statement | Page |
|---|---|---|
| Map the present | "map the present, not the imagined future"; update when the landscape changes | 89 |
| Start simple | whiteboard and dry-erase markers; keep the tool informal | 90 |
| Do not confuse with architecture | it is "neither an enterprise architecture nor a system topology diagram" | 90 |
| Display it | on the team wall; the wiki only if it is visited — otherwise "a place where information goes to die" | 91 |
| Zoom | you can add MODULES, significant AGGREGATES, team assignments, translations | 90 |
| Resist detail | "the more ceremony you add, the less people will want to use the map" | 90 |

Two forms of expression (p. 87): the simple diagram, and — more detailed — **the source code of the integrations**. The diagram "only illustrates how existing contexts are connected"; it prescribes nothing. The map is also a governance tool: it "can help identify sticky governance problems" and organizational blockers harder to see otherwise (p. 91). But it remains "hidden in plain sight" if the team does not comment on it regularly (p. 91).

### The nine relationships (p. 92-94)

Vernon gives nine, "largely quoted from [Evans]". Only one typically exists between two given contexts.

**PARTNERSHIP** — two teams succeed or fail together. Coordinated planning, joint integration management, interfaces that evolve for both, interdependent features delivered in the same release (p. 92).

**SHARED KERNEL** — a subset of the model and code is shared, with an explicit boundary. "Keep the kernel small." It has special status, does not change without consultation, and requires continuous integration that keeps the model tight and aligns the languages (p. 92). It is an "intimate" relationship, "less common and generally avoided if possible" (p. 72).

**CUSTOMER-SUPPLIER DEVELOPMENT** — upstream/downstream relationship where upstream can succeed independently of downstream. Downstream's priorities enter upstream's planning; tasks are negotiated **and budgeted** so that commitment and schedule are understood by all (p. 92).

**CONFORMIST** — upstream has no motivation to serve downstream. "Altruism may motivate promises, but they are unlikely to be kept." Downstream "slavishly adheres" to the upstream model to eliminate translation (p. 93).

**ANTICORRUPTION LAYER** — when control or communication allows neither SHARED KERNEL, nor PARTNERSHIP, nor CUSTOMER-SUPPLIER, translation takes on a "defensive tone". Downstream creates an insulating layer that provides upstream functionality **in the terms of its own model**, talks to the other via its existing interface, and translates in one or both directions (p. 93).

**OPEN HOST SERVICE** — define a protocol that gives access to the subsystem as a set of services, open it to all, enrich it for common needs; the idiosyncratic needs of a single team go through a one-off translator, "so that the shared protocol stays simple and consistent" (p. 93).

**PUBLISHED LANGUAGE** — use a shared, well-documented language capable of expressing the necessary business information, as a common medium, with translation to and from. "Often combined with OPEN HOST SERVICE" (p. 93).

**SEPARATE WAYS** — two feature sets with no significant relationship can be "completely detached". "Integration is always expensive, and sometimes the benefit is small." The context is then declared without connection to the others (p. 93).

**BIG BALL OF MUD** — parts of systems, often large, where models are mixed and boundaries inconsistent. A boundary is drawn around the mess and named. "Do not try to apply sophisticated modeling in this context." And watch for the tendency to overflow (p. 93-94).

### Relationship mistakes

| Mistake | What the book says about it | Page |
|---|---|---|
| Assuming a relationship without verifying it | Imagined CUSTOMER-SUPPLIER, suffered CONFORMIST: possible failure | 89 |
| Forcing everyone into CONFORMIST | "SaaSOvation's management will not let any team force the others"; CUSTOMER-SUPPLIER commits the supplier | 94 |
| Replicating upstream databases downstream | "replication would force the local system to take on undesirable responsibilities" and would create a SHARED KERNEL, hence no autonomy | 100 |
| Believing autonomy removes dependency | the core context remains "downstream" of the others even if it works alone | 99-100 |
| Using an architecture diagram as a map | the map is not a topology; the core may appear at the bottom | 90, 98-99 |
| Putting two teams on one context | divergent and poorly defined language | 72 |

### Upstream/downstream reading

The metaphor is hydraulic: upstream activities have effects on downstream populations, "whether positive or negative"; a city can pollute without suffering (p. 99). Hence the `U` and `D` labels on each relationship, and the fact that the CORE DOMAIN can be drawn **at the bottom**: it is a visual clue of dependency, not a hierarchy of value (p. 98-99).

### Zoom and the Translation Map

SaaSOvation uses, upstream, **OHS/PL**; downstream, **ACL** on all three connections (p. 100).

- Identity and Access is the most upstream: it impacts Collaboration and Agile PM (p. 100).
- Collaboration is upstream of Agile PM, which depends on its model and services (p. 100).
- Agile PM remains autonomous "as much as practical", but stays downstream (p. 100).

The zoom shows the boundary objects (p. 102-106): `CollaboratorService` (Domain Service, the ACL interface), `HTTPClient` (facade), `CollaboratorTranslator`, `UserResource` and `UserRoleAdapter` on the upstream side. The **Translation Map** (p. 103) makes the conversion explicit: a `User` in the `Moderator` role becomes a `Moderator` VALUE OBJECT — "a concept of the downstream model, not the upstream model" (p. 101).

For Agile PM, synchronization goes through event notifications: `NotificationResource`, current log and archives, `MemberSynchronizer` → `MemberService.maintainMembers()` → `IdentityAccessNotificationAdapter` → `MemberTranslator` → `ProductOwner` or `TeamMember` (p. 105-106).

Three technical rules that are also model rules:

1. **State minimalism.** Only strictly necessary attributes are copied, to limit synchronization **and** because it is a modeling choice (p. 104).
2. **No hybridization.** If `ProductOwner` and `TeamMember` take on too many characteristics of the remote `User`, they become "a `UserOwner` and a `UserMember`" without anyone deciding it (p. 104).
3. **Unavailability is a state.** `DiscussionAvailability` is `ADD_ON_NOT_ENABLED`, `NOT_REQUESTED`, `REQUESTED`, or `READY`; the VALUE OBJECT protects its usages and displays a suitable message. "Working around eventual consistency is not at all a hack. It is just another valid state that must be modeled" (p. 108-109).

A signal of overly heavy translation: if the translated object looks very much like the one in the other model, "you are probably using too much of the foreign context" (p. 103).

---

## 8. Summary table — strategic patterns

| Pattern | Question it answers | Typical mistake | Page |
|---|---|---|---|
| **DDD SCORECARD** | Does this project deserve the DDD investment? | scoring a project whose experts are bored, or underestimating future complexity | 10-12 |
| **DOMAIN** | What is the business, and what world surrounds it? | wanting a single model of the whole enterprise | 44 |
| **SUBDOMAIN** | Which parts of the problem must be addressed? | confusing logical split and code split | 45-46, 57 |
| **CORE DOMAIN** | Where must the business excel? | entrusting the core to the least experienced developers, or defining it by apparent centrality | 51, 61 |
| **SUPPORTING / GENERIC** | What is needed without having to excel there? | investing core effort in what does not distinguish the business, or forgetting that these subdomains remain important | 52, 61 |
| **BOUNDED CONTEXT** | Where does a term have a single meaning? | splitting by technical components or developer workload | 62, 70 |
| **UBIQUITOUS LANGUAGE** | What exactly does the team talk about? | taking experts' jargon for the language, or freezing it in a glossary | 21, 23 |
| **CONTEXT MAP** | What actual relationship exists between two contexts? | drawing the dreamed organization or the target architecture | 89-90 |
| **PROBLEM / SOLUTION SPACE** | What to solve, and with which models? | treating subdomains as software deliverables | 57-59 |

---

## 9. Summary table — context map relationships

| Relationship | When to use it | Accepted cost | Page |
|---|---|---|---|
| **PARTNERSHIP** | both teams succeed or fail together | coordinated planning, co-managed integration, coupled releases | 92 |
| **SHARED KERNEL** | a small common subset is identified and both teams want to collaborate | kernel frozen without consultation, cross continuous integration; "generally avoided if possible" | 72, 92 |
| **CUSTOMER-SUPPLIER** | one-way dependency, upstream can live without downstream, but a common direction exists | negotiation and budgeting of downstream tasks; upstream commitment | 92 |
| **CONFORMIST** | upstream has no motivation to serve downstream | downstream has no recourse and adopts a model it did not choose | 93 |
| **ANTICORRUPTION LAYER** | insufficient control or communication for cooperative relationships | defensive translation layer, to build and maintain | 93 |
| **OPEN HOST SERVICE** | a subsystem serves several clients and wants a stable protocol | protocol to design; one-off translators for isolated needs | 93 |
| **PUBLISHED LANGUAGE** | a common medium is needed between models, often with OHS | language to document and maintain; frequent combination with OHS | 93 |
| **SEPARATE WAYS** | no significant functional relationship | integration refused; the link will remain costly if the need appears | 93 |
| **BIG BALL OF MUD** | an existing tangle that cannot be untangled now | no fine modeling inside; risk of overflow | 93-94 |

Reading note: in the SaaSOvation case, OHS/PL upstream and ACL downstream **coexist** — "it is not a contradiction": downstream keeps isolation principles with "less complexity than consuming a BIG BALL OF MUD" (p. 94).

---

## Warning signals

| Observed signal | What the book says about it | Page |
|---|---|---|
| Model objects have only getters and setters, and logic is in the layer above | Confirmed anemia; "it is not a domain model at all" | 14 |
| No one knows in which business situations a method is called | "anemia-induced memory loss"; intent is lost within weeks | 17, 19 |
| A method takes twelve parameters, ten of them `null` | A single interface flow for a dozen business situations | 18-19, 24 |
| An `if (x != null)` is added per parameter to "handle" cases | The method "can fail in more ways than it can work correctly" | 18-19 |
| Experts cannot read the code | "They would have to be programmers": the model has failed | 19 |
| The glossary is up to date, the code is not | The team's speech and the code are the only guaranteed denotations | 23 |
| The same objects appear identically in two contexts | Probable modeling error, unless SHARED KERNEL | 66 |
| The context follows package or JAR structure | The boundary is technical, not linguistic | 70-71 |
| Two teams work in the same context | Divergent and poorly defined language | 72 |
| Security concepts populate the core model | Two models in one; "the linguistics are wrong here" | 53-54 |
| A core service must query another domain's REPOSITORY to act | The model is contaminated; the missing concept (`Author`) was not seen | 76 |
| The map shows the desired organization | It must capture the existing terrain | 89 |
| The actual relationship is not what was believed | Assumed CUSTOMER-SUPPLIER, suffered CONFORMIST: delay or failure | 89 |
| The downstream context replicates the upstream database | Undesirable responsibilities; this is no longer autonomy | 100 |
| The translated object looks exactly like the distant object | Too much foreign model absorbed | 103 |
| The map is no longer commented on | It is "hidden in plain sight", hence useless | 91 |
| The project applies tactical patterns without language or context | It is DDD-Lite; capped benefit, probable drift | 41 |
| A `saveCustomer()`-style method takes a dozen parameters | Missing business intent, hidden complexity | 16-19 |

---

## What the book forbids

- **Using DDD on pure CRUD.** "Do not waste your company's time and money with DDD" (p. 11).
- **Taking experts' jargon for the UBIQUITOUS LANGUAGE.** It is neither the business language, nor industry terminology, nor experts' jargon (p. 20-21).
- **Imposing a single language on the whole enterprise.** "You will fail" (p. 25).
- **Keeping a concept in the context that is absent from the language.** "If it is not in your UBIQUITOUS LANGUAGE, it should not be introduced into your model" (p. 69).
- **Letting an `if (param != null)` stand in for a business rule.** The guard belongs in the object's behavior, not the setter (p. 32-34).
- **Publishing domain events from the model's client.** "That would leak domain logic out of the model. Bad" (p. 34).
- **Splitting contexts according to technical components or task allocation.** "Technical components do not define the context"; false boundaries fragment the language (p. 70-71).
- **Putting two teams on a single BOUNDED CONTEXT.** "One team should work in one BOUNDED CONTEXT" (p. 71).
- **Drawing the map of the future or of the target architecture.** "Map the present, not the imagined future" (p. 89); it is not a topology diagram (p. 90).
- **Applying sophisticated modeling in a BIG BALL OF MUD.** Draw the boundary, name it, and watch for overflow (p. 93-94).
