# Planning with stories — chapters 9-11

Digest of *User Stories Applied for Agile Software Development* (Mike Cohn, 2004), chapters 9 to 11, p. 97-129. These three chapters leave writing and slicing to deal with the use of stories in steering: planning a release, planning an iteration, measuring velocity. They are peripheral for a kit centered on formulation and slicing, but they provide the counting and prioritization conventions the kit needs not to say just anything downstream.

The guiding thread is an economy of precision. Cohn wants plans coarse enough to be honest: "not so much detail that we give the false feeling of precision and accuracy, but enough planning that we can base actions on it" (p. 109). All the mechanics — points, velocity, burndown — serve to make explicit what is known, estimated or guessed, never to produce a certain date.

## Chapter 9 — Planning a Release (p. 97-107)

### Starting point: roadmap and two questions

Cohn opens with a pace prescription: "Most software projects will do best with a new release every two to six months" (p. 97). Web projects can release more often, but grouping related features in a release remains beneficial. The recommended starting point is a *product development roadmap* listing the major directions of upcoming releases, what Kent Beck calls themes. Cohn accepts that this roadmap will change, and wants it to: changes are the effect of learning about the product, the market and the team's capacity.

Two questions are enough to start planning (p. 97):

- when do we want the release?
- what is each story's priority?

What follows consists in estimating the amount of work achievable per iteration, then predicting the number of iterations needed for a release that meets the customer's expectations.

### When? A date range rather than a date

Cohn prefers a negotiated range to a single date: "We'd like to release in May, but as long as we release sometime in July, that's fine" (p. 98). The reason is structural: an iterative story-based process easily makes it possible to set a date, but hard to fix the content at that date. A range allows statements like "after six or seven iterations we will have the functional minimum, perhaps ten to twelve for everything on the 1.0 wish list" (p. 98).

When the date is truly fixed — trade show, contractual release for a key customer — planning is paradoxically simpler, because there are fewer variables; but trade-offs on content are harder.

### What? Prioritizing

Prioritization is the customer's responsibility. Cohn observes that high/medium/low ranking generates tedious disputes about what distinguishes a "high" from a "medium", and borrows MoSCoW rules from DSDM (p. 98):

- **Must have** — fundamental to the system;
- **Should have** — important, but workable around in the short term; without time constraint, these items would normally be mandatory;
- **Could have** — can leave the release if time runs short;
- **Won't have this time** — desired, acknowledged as belonging to a later release.

Note an internal tension in the chapter. MoSCoW produces categories, whereas the summary and responsibilities require a precise order: "Stories should be prioritized into a specific order (first, second, third and so on) rather than into groups" (p. 106), and the customer must provide "the precise order you value them", with a high/medium/low stack sort deemed insufficient (p. 107). Cohn therefore presents a categorization tool then rejects it as final deliverable. For a kit, the most coherent reading is: MoSCoW as discussion vocabulary, strict order as artifact.

#### Sorting factors

Cohn distinguishes two families of criteria (p. 99). On the technical side: the risk that the story cannot be achieved as desired (required performance, new algorithm), and the impact of postponing it on other stories — not discovering at the last iteration that the application must be three-tier and multithreaded. On the customer/user side: appeal to a broad user base, appeal to a few important users, and cohesion with other stories — a "zoom out" story may have no interest alone but complement a priority "zoom in" story.

Developers and customer each have a preferred sequence. In case of disagreement on order: "the customer wins. Every time." (p. 99). But the customer cannot prioritize without information: they need at minimum the approximate duration of each story. Stories are therefore estimated *before* being prioritized, and the estimate appears on the card (Story Card 9.1, "Provide links back to previously viewed items", estimated at 3 days, p. 100).

Important methodological point: at this stage the customer does not add estimates to decide what fits in the release. They use them, with their own assessment of value, to order stories so as to maximize delivered value (p. 99-100).

#### Cost changes priority

A personal example: a team was building a Windows interface for a customer migrating from a DOS system where the Enter key moved from field to field. The customer wanted the same thing under Windows and judged the cost equivalent to Tab. The team estimated the extra cost at about one person-week. "After hearing that, our customer quickly lowered her priority on that story" (p. 100). High priority when she believed it took a few hours; many other things preferred to one week.

The lesson is not that the customer is fickle, but that priority is not an absolute value: it is a value/cost ratio, and the estimate is part of the information needed for judgment.

#### Mixed priorities: slice

If the customer cannot prioritize a story, it is often because it mixes components of different values; it must be sliced to prioritize them separately (p. 100). Story Card 9.2: "Users can search for magazine articles by author, publication name, title, date or any combination of these." The customer was stuck because search by author and title was essential, the rest nice but not indispensable. Slicing into three: search by author or title; search by publication name or date; combination of criteria.

This is one of the rare points in the chapter that directly touches slicing: inability to prioritize is treated as a symptom of a badly formed story, not as a customer defect.

### Risky stories

Cohn recalls the historical debate between risk-driven development — Barry Boehm and the spiral model, early risk elimination (1988) — and development starting with the "juicy bits" — Tom Gilb (1988). Agile approaches firmly side with the second camp: they avoid resolving risks too early and defer building infrastructure that might not be needed, which allows an early release with only the highest-value functionality (p. 101).

This does not remove risk from prioritization. Many developers want to tackle riskiest stories first; that is sometimes appropriate, but the decision remains with the customer, informed by the technical team.

Biotech case: some stories required new extensions of a standard statistical method (expectation maximization). The team knew neither whether it would succeed nor how long it would take. The product remained sellable without these stories, so the customer placed them toward the middle of the stack. "However, once the customer was made aware of the extremely high risk associated with these stories, enough of them were given higher priorities" to determine what developing these algorithms represented (p. 101). The mechanics is therefore: the customer arbitrates, but exposing risk is a duty of the team, and risk information can legitimately change the order.

### Infrastructure needs

Risky stories are often linked to non-functional needs. Example: a site displaying stock price charts, with a story "Be able to generate 50 stock chart images per second" (Story Card 9.3, p. 102). For the reference web server, this throughput was a serious challenge, with a deep impact on architecture decisions: would Java suffice? was it necessary to move to native C/C++ for image generation? could a cache serve the same chart a few seconds apart?

The customer had written the story but prioritized it low, because the first iterations targeted features demonstrable to prospects and generating sales; they reasoned that scalability could come later. Cohn nuances: sometimes refactoring toward scalability is easy, sometimes very difficult. Developers must help the customer identify postponable stories that will become much more costly if they arrive late. But "Developers must not, however, take this as a license to steer the customer toward early implementation of their favorite technical features" (p. 102).

Second case: a customer wanted a three-tier application (database server, client, routing middle-tier), had said so in meetings and written it in marketing documentation — but no story required the middle-tier. The team accepted starting two-tier, but saw the cost of adding it grow with each iteration, and the stories, centered on user-visible functionality, provided no anchor for this requirement.

The solution was not an architecture debate but a story: "During installation the user can decide to install everything locally on her PC or to install the client, middle-tier and server separately" (p. 103). The infrastructure need thus became an object the customer could prioritize. This is the chapter's most transferable contribution: a technical need without a story is a need the customer can neither see nor arbitrate.

### Iteration length

The length is chosen jointly by developers and customer, typically one to four weeks (p. 103). Short iterations allow more frequent course corrections and more visibility; they have a slight extra cost. The recommendation is asymmetrical: "Err on the side of iterations that seem a little too short rather than ones that seem a little too long" (p. 103).

Constancy is sought: a stable length installs a beneficial rhythm. Exceptions are allowed and illustrated: a team in three-week iterations must prepare a version for a trade show in eight weeks; it runs two normal iterations then a shortened two-week iteration. "What you want to avoid is random changes to the iteration length" (p. 103).

### From story points to duration

Once cards are prioritized, the team adds estimates: for example 100 story points. They must be converted into duration. The answer is velocity, defined in chapter 8 as the amount of work completed in an iteration. If the project is estimated at 100 ideal days and velocity at 25, it will take 100 / 25 = 4 iterations (p. 103).

### Initial velocity

Three paths (p. 104): use historical values, run an initial iteration and take its velocity, or make a rough guess. History is the best option, but it assumes an existing team coming from a similar project, without arrivals or departures — which is rare. The initial iteration is excellent but not always practicable: the typical scenario is a boss bringing an idea, stories, a market study with $500,000 in expected revenue, and asking for a development cost without granting two weeks of trial.

#### Guessing velocity

If you must guess, you might as well do it explicably — which assumes having defined the story point as roughly one ideal workday, per chapter 8 (p. 104). You then estimate how many real days are needed to accomplish one ideal day. Interruptions are numerous: email, phone, company and department meetings, training, demonstrations given or attended, recruitment interviews, illness, vacation, and Cohn adds jokingly "washing the boss' car" (p. 104).

As a result, you commonly start between one third and one half of the number of developer-days in the iteration. Example: six people, two-week iterations (ten working days), hence sixty developer-days; initial velocity estimated between 20 and 30 story points depending on the anticipated gap between real days and ideal days (p. 104-105).

Cohn adds that the first iterations will quickly correct this estimate and make it possible to communicate with more confidence.

### Building the plan

With 100 points and a velocity of 20, five iterations are expected. The last step allocates stories to iterations: customer and developers jointly select twenty points of the highest-priority stories for the first iteration, then twenty for the second, etc. (p. 105).

Four communication formats are cited, depending on colocation and need for formalism (p. 105): cards pinned to the wall in columns per iteration; a spreadsheet sorted by iteration with a thick line after the last story of each iteration; photocopies of cards (three or six per page) with a cover page and iteration markers; "trivial Gantt charts" for remote and ceremonious stakeholders, with an "Iteration 1" entry and, below, story names. The medium is irrelevant; what matters is that allocation remains readable and revisable.

### Warning

"Be careful not to put too much faith in the release plan" (p. 106). The chapter's techniques let you say "the product will be ready in approximately 5 to 7 iterations", not "we will be done on June 3". The plan serves to set initial expectations, then to be reset as information arrives: monitor each iteration's velocity and re-estimate stories as soon as something new affects estimates.

### Responsibilities

Developers (p. 106): provide the customer with the information needed for prioritization, including underlying assumptions and possible alternatives; resist the temptation to over-prioritize infrastructure or architecture; produce a plan based on realistic estimates including a properly sized project buffer.

Customer (p. 107): order stories precisely by value; state honest deadlines — "If you need it on July 15th, don't tell the developers you need it on June 15th just to be safe"; understand the difference between ideal time and calendar time; slice stories whose components call for different priorities; understand why a programmer with personal velocity 0.6 should not be reprimanded for a velocity below 1.0.

## Chapter 10 — Planning an Iteration (p. 109-116)

### Overview

Release planning left a coarse allocation of stories to iterations. At the start of each iteration, you must go one level down. The whole team holds an iteration planning meeting: the customer and all developers — programmers, testers and others — participate, because detailed examination of stories will raise questions only the customer can answer (p. 109).

Four-step sequence (p. 109): discuss a story; break it into tasks; have a developer accept responsibility for each task; once all stories are discussed and all tasks accepted, have each developer estimate the tasks they accepted to check they are not overcommitted.

### Discussing stories

The customer starts with their highest-priority story and reads it to the developers (p. 110). They ask questions until they can break it into tasks. It is not necessary to understand every detail: "diving too deeply into the details of each story can make the meeting very lengthy and inefficient", and not everyone needs to hear the detail of every story. Developers will settle the fine points with the customer after the meeting.

The meeting is also the right time for the customer to flag priority changes that occurred since release planning.

Sidebar "Changing Priorities" (p. 110): it is better for the customer to resist the urge to change their mind during the iteration, lest the team rock. Example: an agreement on how a database search works; on day five of a ten-day iteration, about two thirds of coding done, the customer proposes a completely different solution. In their mind, they compare two uncoded designs and naturally prefer theirs. The team asks to wait until the end of the iteration. At that point, the comparison is between a fully working solution that does the essentials and another, probably better, ten days of development away. "Even though she (and the rest of the team) thought the new search feature would be better, it was not worth adding at that point" (p. 110): users gained more from seeing the team work on entirely new features.

### Breaking into tasks

"There is really no art to disaggregating a story into tasks" (p. 111): many developers have been doing it for a long time, and stories are already small — typically one to five ideal days for the project's archetypal programmer.

Why break down despite all? Three reasons (p. 111):

- the story is often not carried out by a single developer or pair, either because of technical specialties or because splitting is the fastest path;
- "stories are descriptions of user- or customer-valued functionality; they are not to-do lists for developers"; conversion into tasks reveals forgotten tasks, and doing it as a group mobilizes collective memory — one developer can forget to update the installer, the whole team much less so;
- breakdown constitutes just-in-time micro-design: "frequent short bursts of design" that replace the upfront design phase of a waterfall.

Tasks are written on a shared medium, preferably a whiteboard in the team room. Example for the story "A user can search for a hotel on various fields" (p. 111-112): code the simple search screen, code the advanced search screen, code the results screen, write and tune the SQL for simple searches, write and tune the SQL for advanced searches, document the new feature in help and the user guide.

Cohn draws attention to the last task: the story did not mention documentation, but the team knew from previous iterations that there is help and a guide that must remain accurate at the end of each iteration. In case of doubt, the team would have asked the customer.

#### Breaking-down rules

There is no mandatory size range — no "three to five hours" rule. Three criteria suffice (p. 112):

- if a task is particularly hard to estimate — the example given is a list of data formats to be approved by a distant and slow vice president — separate it from the rest of the story;
- if tasks can easily be done by distinct developers, separate them; this lets several people work on the same story, which is often needed at the end of an iteration; breakdown can go as far as separating "design the screen layout" and "code the screen" if the team has a designer;
- if there is value in knowing that part of the story is done, isolate it: laying out the simple and advanced screens separately lets SQL be wired as it comes and avoids a delay on the advanced screen blocking the simple part.

Breaking into tasks is therefore not a tracking formality: it is a tool for parallelization and for reducing end-of-iteration risk.

### Accepting responsibility

Once tasks are identified, someone volunteers for each; on the whiteboard, they write their name next to it (p. 113). Even with pair programming, it is better to associate a single name: this person takes responsibility for completion, obtains information from the customer if needed, calls in a pair if desired, but must ensure the task is finished within the iteration.

This individual responsibility is immediately reframed by a collective responsibility: "The team needs a 'we're all in this together' mentality" (p. 113). If, at the end of an iteration, a developer cannot finish everything they accepted, others take over as much as possible. Commitments must remain fluid: the team learns by doing, some tasks are easier, others harder. The sentence to ban at the end of an iteration: "I finished my work, but Tom still had a few tasks left" (p. 113).

### Estimating and confirming

If velocity is forty points, the previous steps — discuss, break down, accept — are repeated until covering the customer's top forty points. Each developer then estimates the load they accepted. "The best way to do this is still to estimate in ideal time" (p. 113).

Tasks are normally small enough to be estimated with some reliability; if not, "take a best guess at the duration of the task and move on" (p. 113). The whiteboard then shows task, owner and estimate (Table 10.1, p. 114):

| Task | Who | Estimate |
| --- | --- | --- |
| Code the simple search screen | Susan | 6 |
| Code the advanced search screen | Susan | 8 |
| Code the results screen | Jay | 6 |
| Write and tune SQL for simple searches | Susan | 4 |
| Write and tune SQL for advanced searches | Susan | 8 |
| Document in help and user guide | Shannon | 2 |

Each developer adds their estimates and realistically judges whether everything will fit in the iteration. Example: two weeks, 53 hours of actual work on accepted tasks. Cohn considers it doubtful whether that much direct time can be devoted, and lists three options (p. 114): keep everything and hope; ask a teammate to take over tasks; talk to the customer to drop a story, or slice it and drop part of it.

If nobody has available capacity, it is up to the customer to remove work from the iteration. Each developer must be comfortable with the commitment they make; and since the commitment is collective, everyone must also be comfortable with the team's overall commitment.

### Responsibilities

Developers (p. 115): participate in the meeting; help break down *all* stories, not only those they think they will handle; accept responsibility for their tasks; take an appropriate load; monitor their remaining work and teammates' work during the iteration, and take over work if others risk finishing early.

Customer (p. 116): prioritize the iteration's stories; steer developers toward the greatest business value, which implies adjusting priorities if higher-value stories have appeared since release planning; participate in the meeting.

## Chapter 11 — Measuring and Monitoring Velocity (p. 117-129)

### Measuring velocity

Reminder: velocity is the number of story points completed in an iteration. It is a management tool, and therefore velocity must be looked at both at the end of an iteration and during iterations (p. 117).

Most stories count simply: completed, they are worth their full estimate. Table 11.1 (p. 118) gives seven stories of 4, 3, 5, 3, 2, 4 and 2 points, hence a velocity of 23. If the release plan assumed a very different velocity, the plan may need to be reconsidered — but cautiously: an initial velocity is prone to error and very volatile in the first iterations. Cohn advises waiting two or three iterations for a longer-term view.

### Partial stories do not count

"No, you should not include partially completed stories when calculating velocity" (p. 118). Five reasons: it is hard to determine the completion percentage of a story; you do not want to suggest false precision with fractional values like 43.8; an incomplete story generally represents nothing valuable for the user and often falls out of formal builds; if stories are big enough that a partial story regularly affects velocity, for example from 41 to 50, they are too big; and you want to avoid "many stories are 90% done, yet few are 100% done", because much complexity hides in the remaining 10%.

If you are tempted to include partial stories, examine their size and aim smaller: it is easier to drop half of a one-point story than to ignore a twelve-point story. Moreover, iterations that frequently end with many partial stories — even at half a point — may signal a lack of teamwork. With an "all for one" approach, the team learns that it is better to gather to finish a few stories, leaving the others unstarted, than to start them all partially (p. 118).

### Velocity does not use actual hours

Calculations are made with the points assigned before the start of the iteration; once the iteration is over, earned points are not modified (p. 119). A story estimated at four points but which should have been seven contributes four, not seven. However, the information should be used to adjust estimates of future stories.

In general, teams are encouraged to plan the next iteration's velocity without exceeding the previous iteration's. If the team is truly convinced that a story was underestimated and that it can do more, it may plan a slightly higher velocity.

### Planned velocity and actual velocity

The right tool is a chart of both velocities per iteration (Figure 11.1, p. 119): planned velocity starts low, rises, then stabilizes at the third iteration. In the example, actual velocity exceeds planned in iteration 1, but progress in iterations 2 and 3 is less than expected, so actual passes slightly below planned.

The mistake not to make: concluding after the first iteration that you are ahead of plan and announcing an early delivery. To judge, you also need the cumulative story point chart (Figure 11.2, p. 120): at the end of iteration 2, the team has exceeded the planned cumulative despite a slow iteration 2; at the end of iteration 3, the head start from the good beginning is eroded. It becomes likely the team will not deliver everything planned; if the customer does not see it daily, it must be told clearly.

### Burndown per iteration (at release scale)

Cohn calls an *iteration burndown chart* a chart of work remaining, in story points, at the end of each iteration (Figure 11.3, p. 121) — misleading terminology for today's reader, since the chart covers the release and not the inside of an iteration. Particularity: it reflects both completed points and scope changes. If the team completes twenty points but the customer adds fifteen points of work, the net gain is only five.

Figure 11.3 shows a negative net progress in the first iteration: 115 points at the start, 120 at the end. Warning to managers and customers: do not read this chart as the team underperforming. "What we can't tell from a burndown chart is how fast the team is moving" (p. 121). The team may have completed 90 points and the customer added 95; to know throughput, you need the velocity chart or the cumulative chart.

Burndown remains useful because it gives an overview of the project, and because scope change is an accepted reality of agile: stories appear, disappear, change size and importance.

### The four-iteration case (Table 11.2)

Table 11.2 (p. 122) documents a project where the team thought it would do about 45 points per iteration, started from 130 points and planned three iterations.

| | Iteration 1 | Iteration 2 | Iteration 3 | Iteration 4 |
| --- | --- | --- | --- | --- |
| Points at start | 130 | 113 | 78 | 31 |
| Completed in iteration | 45 | 47 | 48 | 31 |
| Estimate changes | +10 | +4 | −3 | 0 |
| Points from new stories | +18 | +8 | +4 | 0 |
| Points at end | 113 | 78 | 31 | 0 |

Iteration 1: 45 points completed, but remaining stories revised upward (+10) and six new three-point stories (+18), hence net progress of 17 and 113 points remaining. The team then knew it would not finish in three iterations, even without new stories: more remained than the 90 points reasonably achievable in two iterations. Customer and team consider stopping at three iterations leaving features aside, then choose four.

Iteration 2: 47 completed, +4 estimates, +8 new stories, net progress 35, 78 remaining. Iteration 3: 48 completed, −3 estimates, +4 new stories, net progress 47, 31 remaining. Iteration 4: 31 completed, no change. The slope of the burndown (Figure 11.4, p. 123) made the failure of the three-iteration plan visible right after the first iteration.

This case is the chapter's most useful for an agent: it shows that three separate accounts must be kept — work completed, estimate revisions, arrival of new scope — and never confused in a single "progress" figure.

### Daily burndown

During the iteration, a daily burndown shows remaining hours day by day (Figure 11.5, p. 124). Cohn prefers collecting information by having each member adjust their remaining hours on a shared whiteboard. At the end of iteration planning, the board shows stories, their tasks and volunteers' names; about once a day, Cohn adds the numbers and plots them on the chart.

Figure 11.6 (p. 124-125) shows a task "Create HTML page" going from 2 to 0 — completed — and Mary changing "Create better sample data" from 2 to 4. Whether she has not started and changed her mind, or has already spent two, four or six hours and thinks four remain: "All that matters is that the estimate on the board reflects her current thinking about how much work is left" (p. 125).

The board is updated when a task finishes or at day's end, so numbers stay roughly current. Programmers must be as comfortable raising an estimate as lowering it.

### Remaining hours, not consumed hours

The daily burndown reflects work *remaining*, not work *spent* (p. 125). Cohn concedes a few good reasons to track consumed hours — comparing actual and planned effort to improve estimation, monitoring productive hours per week — but judges them outweighed by reasons not to: the feeling of micromanagement for most developers, and the effort or imprecision of measurement. "Besides, what really matters is how much effort is left, not how much effort has been applied so far" (p. 125).

New tasks can appear, but only when you realize a task was forgotten and is necessary to complete a story already in the iteration. A customer-requested addition is not added during the iteration: it will be prioritized at the next planning (p. 125).

### Large visible charts

All the chapter's charts are more useful large and visible (p. 126). Cohn suggests a plotter and a corridor wall, or large whiteboards: in one site, three charts 1.2 m by 1.8 m, with axes drawn in black tape so they do not rub off, a point added each week to each of the three charts, and erasing when space runs out.

### Responsibilities

Developers (p. 127): finish a story before moving to the next as much as possible — better a few finished stories than more all unfinished; understand the impact of their decisions on velocity; know how to read and interpret each chart; for a manager or the Tracker role of an XP project, know how to create these charts and when.

Customer (p. 127): know how to read these charts; know the team's velocity; know how it compares to planned velocity and whether a plan correction is needed; add or remove stories from the release to best achieve objectives given constraints.

## What the book asserts without proving

- **The two-to-six-month release pace** (p. 97) is presented as an optimum ("will do best") without data, population or measurement criterion. It is an author's convention, not a result.
- **The superiority of short iterations** (p. 103) rests on a common-sense argument — more frequent corrections, more visibility — and on a "slight extra cost" never quantified. No tipping point is given.
- **The one-third-to-one-half-of-developer-days rule** (p. 104-105) is a field heuristic. Cohn cites neither study nor sample, and the ratio depends on factors he lists but does not weight (meetings, support, interruptions).
- **"The customer wins. Every time."** (p. 99) is a principle of authority, not a procedure. The book addresses neither the customer who is wrong, nor lasting disagreement, nor escalation.
- **Strict-order prioritization versus MoSCoW**: the chapter recommends both a few pages apart (p. 98 vs p. 106-107) without explaining their coexistence. One can read a pedagogical progression, but the text does not say so.
- **"There is really no art to disaggregating a story into tasks"** (p. 111) is a claim from experience. The breakdown rules that follow (p. 112) nevertheless show nontrivial trade-offs.
- **The link between partial stories and lack of teamwork** (p. 118) is an author inference, supported by no documented case.
- **The effect of large visible charts** (p. 126) is postulated; the book describes a setup, not a measured improvement.
- **Defects per story point** appear only once, in the summary (p. 126): "Charting and watching a team's defects per story point helps indicate if increases in velocity are coming at the expense of defects." No definition, no calculation method, no example in the chapter. It is a lead, not a method.
- **Personal velocity of 0.6** (p. 107) is mentioned as a fact not to punish, without explanation of its construction or distribution.
- **Plan adjustment after two or three iterations** (p. 117, 120-121) is reasonable but presented without a decision rule: the book says when to look, not when to conclude.

## What an agent can conclude, and what it cannot

**What it can do, with the text:**

- Build a release plan in three separate objects: an ordered backlog, a fixed iteration length, an explicit velocity (historical, measured or guessed) — then distribute points in slices of velocity (p. 103-105).
- Refuse false precision: produce "5 to 7 iterations", never "done on June 3" (p. 106), and distinguish ideal days from calendar days (p. 103-104, 107).
- Check that a story is estimated before being prioritized, and that prioritization produces an order, not only categories (p. 99, 106-107).
- Detect that a story impossible to prioritize is probably a story to slice (p. 100).
- Turn an infrastructure need into a customer-prioritizable story rather than an architecture argument (p. 102-103).
- Plan an iteration in four steps: discussion, tasks, named owners, estimate-confirmation with possible renegotiation with the customer (p. 109-114).
- Count velocity only on completed stories, at original points, without retroactive revision (p. 118-119).
- Keep three distinct accounts — completed, re-estimated, added — and not read a burndown as a speed measure (p. 121-123).
- Track *remaining* hours and not consumed hours (p. 125).

**What it cannot do, even with the text:**

- Derive a velocity from a number of stories or a team size without history or a calibration iteration; the only recourse is an acknowledged range (p. 104-105).
- Decide in the customer's place on priority order. The agent can expose cost, risk and alternatives; arbitration belongs to the customer (p. 99, 106-107).
- Know whether postponing infrastructure will be cheap or costly: Cohn says explicitly that this varies and that only developers' judgment, communicated to the customer, can illuminate this point (p. 102).
- Predict an end date, or convert a velocity into a contractual commitment (p. 106).
- Diagnose a team problem from a burndown or partial stories: the book proposes hypotheses, not tests (p. 118, 121).
- Use the defects/point ratio as an operational indicator: the chapter provides neither definition nor threshold (p. 126).
- Settle between MoSCoW and strict order other than by adopting strict order as the final artifact, which is a coherent reading but not made explicit by the author (p. 98, 106-107).

For a kit centered on writing and slicing, the practical consequence is clear: these chapters say almost nothing about the *form* of a story, but they impose a size and composition constraint. A story must remain estimatable in ideal days, breakable into parallelizable tasks, and finishable within an iteration — otherwise it distorts velocity, burndown and, in cascade, all planning decisions.
