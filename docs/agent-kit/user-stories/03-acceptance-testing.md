# Proxies and acceptance tests — chapters 5-6

Source: Mike Cohn, *User Stories Applied for Agile Software Development*, 2004. Pagination:
printed pages 55-74 (PDF 78-97).

## Chapter 5 — Working with User Proxies

### The starting point: the real user is irreplaceable

Cohn opens with a requirement he will not negotiate: "It is vital that a project include one or
more real users on the customer team" (p. 55). The reason is epistemic, not political:
others can *guess* what a user wants, only a person who actually uses the software *knows*. The
proxy is therefore posited from the outset as a stopgap, never as an equivalent.

Access is often blocked: shrinkwrap products whose users are scattered across the country, or
internal software where you are told you cannot talk to users. When you cannot bring together enough
users to represent the different perspectives, you must rely on *user proxies* — people who are not
necessarily users, but whose role on the project is to represent users. Choosing them is critical:
you must examine their background and motivations. "A user proxy with a marketing background will
approach the stories differently than will a user proxy who is a domain expert" (p. 55). The whole
chapter elaborates this sentence.

### The Users' Manager

The most frequent internal case: the organization refuses open access to users but grants access to
their manager. Cohn is clear: "Consider this a bait-and-switch unless the manager is also a true user
of the software" (p. 55). And even if the manager uses the software, their usage patterns almost
certainly differ from those of a typical user.

Call-center example: the team gets access to shift supervisors. They use the software, but mostly
ask for call-queue management and transfer between agents — features of almost no importance to the
supervised agents, the real recipients of the product. Without developers insisting on access to
more typical users, these infrequent features would have been overweighted (p. 55-56).

Ego variant: the manager appoints herself spokesperson because she believes she knows better than
her users what they need. She acknowledges not being a typical user but claims legitimacy. The
developer must then work around this partially without offending (see p. 61).

**Sidebar "Five Minutes Does Not Equal One Minute" (p. 56).** On an internal project, the "user"
is a vice president who never uses the software and has several levels of managers between her and
the end users. She prioritizes database query speed. The team is puzzled: they measure execution
times daily, with no sign of a problem. Yet the VP claims some queries take "up to five minutes".
The history shows a few one-minute queries — long, but within the expected envelope given the
volume and rarity of this type of search. The amplification chain is reconstructed: the user tells
her manager one minute, the manager tells the VP two minutes to be heard, the VP tells the
developers five minutes. "Users' managers can be sources of misinformation. Whenever possible,
corroborate their statements by talking to real users" (p. 56). Cost of the proxy: not
maliciousness, but **hierarchical distortion** of information, undetectable without an independent
source.

### A Development Manager

Cohn ranks this among the worst possible choices, unless the software is aimed precisely at
development managers (p. 57). Three reasons:

1. **Technical conflict of interest**: he may prioritize stories because they speed up the
   introduction of a technology that excites him.
2. **Unaligned corporate objectives**: his annual bonus may be indexed to a delivery date, which
   leads him to consider the project finished earlier than a real user would.
3. **No practical experience**: most have not used the software they have built and are not domain
   experts.

Nuance: if he is *also* a domain expert, treat him as such and read the next section before
deciding.

### Salespersons

The salesperson is a poor proxy because of **sales-memory bias**: the story most important to them
is the one whose absence cost them the last sale. "If she lost a sale because the product does not
have an undo feature, you can bet that the undo story card will be instantly sorted right to the
top of the pile" (p. 57). Writing one or two additional stories for a lost sale may be desirable;
a company that overreacts to every lost sale loses strategic long-term vision.

They retain an irreplaceable value: they are a **channel to users**. Cohn recommends introductions,
calls, customer visits, and even holding a booth at the industry trade show (p. 57).

**Sidebar "Talk to Your Users" (p. 58).** In 1995, a team must create one of the first major health
information sites, with no competitor to draw inspiration from. The proxy is a director from
marketing; his background nevertheless lets him understand the value of talking to future users, but
under schedule pressure he builds the site on intuition. A month after launch, Cohn walks into his
office: on the screen, a pornographic site. The director does not even look at it — he stares at
the visit counter and says of the competitor's site: "they've had 100,000 hits since yesterday.
We've had 200" (p. 58). "If you want your software to be used, you have to talk to those who will
use it" (p. 58).

### Domain Experts

Domain experts (or *subject matter experts*) are critical for their understanding of the domain.
Cohn contrasts two experiences: software for lawyers and paralegals, complex but understandable;
then software for geneticist statisticians, saturated with *phenotype*, *centimorgan*, *haplotype*,
where every developer depended heavily on an expert (p. 58).

The value of the proxy depends on a precise criterion: are they a **current or recent** user of the
type of software targeted? Payroll example: you want a CPA (Certified Public Accountant) as expert,
but the users will be payroll clerks, not CPAs — and they are the ones who will give the best
stories. "Domain experts are ideal resources when building a domain model and identifying business
rules, but workflow and usage issues are better derived from actual users" (p. 58). Second risk: the
expert writes for users who resemble them; the product becomes too complex or ill-suited to the
target audience (p. 59).

### The Marketing Group

Cohn relies on Larry Constantine and Lucy Lockwood (1999): marketing groups understand *markets*
rather than *users* (p. 59). Typical consequence: focus on the **quantity** of features rather than
their **quality**. Marketing can guide high-level relative priorities, but often lacks the fineness
for story detail.

### Former Users, then Customers

A former user can be excellent if their experience is very recent; check as always the alignment of
their goals and incentives (p. 59).

Foundational distinction: "Customers are those who make the buying decision; they are not
necessarily users of the software" (p. 59). Their wishes must be considered because "they, not
your users, are the ones who write the check" (p. 59), except when customers and users are the same
people.

Example: office software in a company. IT chooses the word processor for all employees; IT is the
customer, all employees are users — including IT, which is both. The product must have enough
features that users do not complain too loudly, but also features that appeal to the decision-maker:
security, unimportant to the office user, is vital to IT (p. 59-60).

**Sidebar "Talk to Your Users Redux" (p. 60).** A company sells printed books of medical rules
negotiated between hospitals and insurers — an appendectomy is justified only if, among other things,
the white blood cell count exceeds a threshold. The marketing group serves as customer proxy for the
software replacing paper. It refuses to talk to the books' users, believing it knows what they want,
chooses a book metaphor and delivers an "automated book" instead of exploiting software flexibility;
users are disappointed — the company could have known very early with real users (p. 60). Second
case: an application fed from customers' existing systems. The customer is the CIO, but the users of
the feature are the IT staff who will write the extraction program. The CIO chooses XML, a recent and
"certainly sexier" technology than a nonstandard CSV; at delivery, users refuse it and would have
preferred CSV, simpler to generate. Stories obtained directly from users would have avoided this lost
time (p. 60).

### Trainers and Technical Support

The intuition seems good — they talk to users all day — and it is misleading. With a trainer as
proxy, you get a system **easy to train**; with someone from support, a system **easy to support**.
Support will for example under-prioritize advanced features whose support load it anticipates. Ease
of training and maintainability are good goals, "but they are most likely not what a true user would
prioritize" (p. 61).

### Business or Systems Analysts

Cohn is more favorable: many analysts make good proxies because they have "one foot in the
technology world and one foot in the domain of the software" (p. 61). An analyst who balances these
cultures *and* talks to real users is often excellent. Two flaws to watch: **intuition instead of
research** (some believe they can deduce from their office what users want) and **over-investment
upfront** (three weeks where a two-hour workshop of role modeling and story writing is enough to
detail a four-month release plan).

### What to Do When Working with a User Proxy

Cohn concedes that you can write excellent software with a proxy. Toolbox, classified by situation.

**Existing users but limited access (p. 62).** Work with the proxy while establishing a connection
with field users. Best technique: ask permission to create a *user task force*, of a few real users
up to two dozen. It serves as a sounding board; the proxy remains the final decision-maker. They
generally accept, "especially as it gives her a safety net to protect her against bad decisions"
(p. 62). Then more and more day-to-day decisions are transferred to them: meetings by parts of the
application, then identification, writing and prioritization of stories by the task force. Concrete
case: one-month iterations, first days devoted to prototyping and task force meetings; the proxy —
here the users' manager — keeps fine control of strategic direction, implementation details pass to
the task force (p. 62).

**No user available (p. 62-63).** Three techniques:

1. **Multiply proxies** to avoid a system satisfying exactly one person — and take them from
   *different types*: domain expert with someone from marketing, not two experts. Either two
   designated proxies, or one but encouraged to rely on informal proxies.
2. **Analyze competitors**: which features are mentioned in reviews, discussed in newsgroups, and are
   they discussed because they are too complex to use? Cohn slips in a side argument: he has never
   seen a project end with an exact and up-to-date use case model, whereas he has seen many end with
   an exact and up-to-date user guide (p. 63).
3. **Deliver early**, even as a preliminary or beta: this reveals gaps between the proxy's thinking
   and real users' thinking — and opens a communication channel for what follows (p. 63).

**"Can You Do It Yourself?" (p. 63).** Trap to avoid: believing you know your users' minds and can
do without the proxy. Each proxy has a flaw that makes them inferior to a real user, but "most
developers come with even more shortcomings for pretending to be a real user": no marketing culture
to arbitrate the relative value of features, not the salespeople's customer contact, not domain
expertise.

### Constituting the Customer Team

"A real user beats a proxy any time" (p. 63): put real users on the customer team whenever possible,
supplement with proxies only afterward, making sure one member's strengths compensate for another's
weaknesses.

Cohn announces **four steps** and develops only three in this text:

1. **Add real users**, one per type. Example of a healthcare application whose users were nurses: the
   customer team included general practitioners, oncology specialists, diabetes specialists, etc.
   (p. 63-64).
2. **Designate a single project champion**, "first among equals". In software publishing, very often
   a *product manager*. They coordinate the customer team's collaboration; all members are
   responsible, to the extent of their means, for a consistent message: "While there may not be one
   customer, there must be one customer voice" (p. 64).
3. **Determine critical success factors**, variable depending on the projects. For a new generation
   of an existing product, ease of migration for current users is critical — a trainer is then added
   to the customer team to cover this factor (p. 64).

[missing content] The fourth step is announced but not enumerated: the sentence "There are four
steps in creating a customer team" is followed by only three developed steps.

### The qualities of a good proxy (chapter synthesis)

Cohn does not give a standard list, but the chapter makes it possible to reconstruct one; these
criteria are therefore a reading, not a quotation.

- **Be a real user of the type of software targeted**, or have been very recently (p. 58-59).
- **Have representative usage**, not edge usage: the manager, supervisor or expert have usage
  patterns that are not those of the majority (p. 55, 58-59).
- **Have goals aligned** with those of real users — the counter-example is the development manager
  whose bonus depends on a date (p. 57), or the salesperson judged on sales (p. 57).
- **Stay in contact with field users**, directly or through the task force (p. 61-62).
- **Know and declare their biases**: this is explicitly a responsibility of the customer who is not a
  user (p. 65).
- **Do not confuse their job with the need**: training, supporting, selling or understanding a market
  are not user needs (p. 57-61).

### Responsibilities stated at the end of the chapter

Developers (p. 65): help the organization choose the right customer; understand how each type of
proxy reasons and how their background influences interactions. Customer (p. 65): if you are not a
user of the software, know which category of proxy you belong to; know your biases and know how to
overcome them, by relying on others or otherwise.

## Chapter 6 — Acceptance Testing User Stories

### What acceptance tests are for

First reason: **capture details from conversations** between customer and developers. Rather than
long lists of "The system shall…", tests are used to fill in a story's details (p. 67).

Testing is a **two-step** process: (1) **notes of future tests** scribbled on the back of cards, at
any time, as soon as someone thinks of a test; (2) their transformation into **complete tests**
demonstrating that the story was correctly and completely coded (p. 67). For "A company can pay for a
job posting with a credit card", the notes on the back will be: test Visa, MasterCard and American
Express (success); test Diner's Club (failure); test good, bad and missing card numbers; test expired
cards; test different amounts, including one above the limit.

These notes **capture the customer's assumptions**. With BigMoneyJobs, the customer writes "A Job
Seeker can view details about a specific job"; the conversation identifies the facts to display —
title, description, location, salary range, application procedure. But not all companies provide
everything: if no salary is provided, the customer does not even want to see the "Salary range"
label. This expectation must become a test, because the programmer may assume every listing has a
salary (p. 67-68).

Second function: provide a **completion criterion**, the best way not to spend too much — or not
enough — time on a story. Domestic analogy: when his wife makes a cake, her acceptance test is to
insert a toothpick; if it comes out clean, the cake is baked. He accepts the cake by running a finger
through the frosting and tasting (p. 68).

### Write Tests Before Coding

Tests give programmers information **before** the code: the test "different amounts, including one
above the limit" reminds that insufficient-credit refusal must be handled; without it, some will
forget (p. 68). Three moments of writing: when customer and developers discuss the story and want to
capture explicit details; during a dedicated effort at the start of the iteration, **before**
programming; when new tests are discovered during or after programming.

At the start of an iteration, the customer goes back over the stories and writes all the tests they
can think of, asking four questions per story (p. 68): what do the programmers still need? what am I
assuming about the implementation? are there circumstances where the story will behave differently?
what can go wrong?

**Story Card 6.1 (p. 69).** On a scanning system, a user can scan pages and insert them into a **new**
document; if a document is already open, the application must warn and close the current document.
The expectation is here on the front, but could be a test on the back. The essential point: "the
expectation is reflected somewhere on the card prior to the programmers starting on the story"
(p. 69). Otherwise, programmers would likely code the other behavior — inserting pages into the
current document.

### The Customer Specifies the Tests

The software realizes a vision carried by the customer: acceptance tests must therefore be specified
by the customer. The customer can work with a programmer or tester to produce them, but at minimum
must **specify** the tests that will tell whether the story is correctly developed. The team —
especially if it includes experienced testers — will generally add tests the customer did not think
of (p. 69).

### Testing Is Part of the Process

Counter-example: in a company, the tester understood the software through the programmers. They
coded a feature, explained it, she validated that the program did what had been described. The
programs passed those tests, then were riddled with errors as soon as users used them. "The tester
was testing that the programmer did what she said she did. Without involvement from customers or
users, no one was testing that the software did what they wanted it to do" (p. 69-70).

With user stories, testing is **part of the development process**, not what happens "after coding is
done" (p. 70). Specification is often shared between a *product manager* — organizational objectives
— and a tester — their "suspicious mindset". At the start of an iteration, they specify together as
many initial tests as possible; then, as details become clearer, additional tests appear.

### How Many Tests Are Too Many?

The customer keeps writing tests **as long as they add value and clarification**: no point testing
that an expired Visa is refused if an equivalent test exists for an expired MasterCard (p. 70). A
good team also has **unit tests** for many low-level cases — for example identifying February 30 and
June 31 as invalid dates. The customer is not responsible for all possible tests; they focus effort
on those that clarify the story's intent (p. 70).

### The Framework for Integrated Test

An acceptance test demonstrates that the application is acceptable in the eyes of the customer who
guided its development. So **it is the customer who must run the tests**, at minimum at the end of
each iteration. Since working code can be broken by the next iteration, tests from **all** previous
iterations must be replayed — execution becomes increasingly costly, hence the recommendation to
automate all or part of it (p. 70).

The tool highlighted is Ward Cunningham's *Framework for Integrated Test*, FIT, where tests are
written in a spreadsheet or familiar tabular format. Bob and Micah Martin produced **FitNesse**, an
extension of FIT that makes writing easier; tests are tables in web pages, which greatly reduces
effort on the customer side (p. 70-71).

**Table 6.1 (p. 71)** — card validity, columns `CardType`, `Expiration`, `Number`, `valid()`. Each
row is a data set; the last column gives the expected result: Visa 05/05, number 4123456789011,
valid; Visa 05/23 with too long a number, invalid; MasterCard valid; MasterCard expired 12/98,
invalid; MasterCard with a manifestly too short number, invalid; American Express valid. A
programmer writes the code that responds to FIT commands and invokes the application validator; the
customer only has to create the table. At execution, the result column turns green (success) or red
(failure) (p. 71).

### Types of Testing

For most systems, story testing is largely **functional testing**. But customer and team must
together verify that the other necessary types are practiced (p. 72): **user interface** (UI
components behave as expected), **usability** (the application is easy to use), **performance**
(behavior under different loads), **stress** (extreme values of users, transactions, or anything
that puts the system under tension).

**Sidebar "Testing for Bugs, Not Coverage" (p. 72).** On an agile project driven by stories, testing
is not the antagonistic activity it becomes elsewhere: no "I gotcha" mentality when a bug is found,
no culprit designated when a bug reaches production — the "we're all in this together" mentality
prevents it. You test to **find and eliminate bugs**, not necessarily for 100% coverage or all edge
conditions; you rely on intuition, knowledge and experience, and testing is done by whoever is best
equipped. The customer specifies acceptance tests, with help from developers and dedicated testers.
Back to Table 6.1: the only expired card tested is a MasterCard, whereas full coverage would require
the other types; but by talking to developers, the customer learns that all cards are processed
identically and that one invalid card of one type is enough. Over time, frequent communication and
observing failing tests teach the team where to focus effort (p. 72).

### Responsibilities and chapter summary

Developers (p. 73): automate execution if the team chooses so; think of additional tests at the
start of a story; write their unit tests so acceptance tests do not have to cover petty details.
Customer (p. 73): write the acceptance tests; run them.

The summary (p. 73) adds two useful formulations: tests **document the customer's assumptions** that
may not have been discussed with a developer; and they are written **by the customer, not by a
developer**.

End-of-chapter questions (p. 74) cover both axes: who specifies tests, who helps; and why specify
tests before stories are coded.

## What the book asserts without proving

- **The superiority of the real user over the proxy** is a principle ("a real user beats a proxy any
  time", p. 63), illustrated by anecdotes, never by a measured comparison: no data quantifies the
  story-quality gap or the rework cost between proxy and real user. -
  **The proxy typology** rests on Cohn's consulting experience and recounted cases (call center, VP
  and her five minutes, 1995 health site, medical rule books, CIO and XML): illustrations, not a
  sample. - **The effectiveness of the user task force** is asserted on one success case ("one
  project team I worked with", p. 62), with no failure condition and no quantified coordination
  cost. - **The non-antagonistic nature of agile testing** ("no 'I gotcha' mentality", p. 72) is
  posited as a property of the method; Cohn does not discuss cases where delivery pressure recreates
  the antagonistic relationship. - **"Stop when tests stop adding value"** (p. 70) is true but
  circular: the customer alone assesses value, with no observable signal of the point of
  diminishing returns. - **FIT and FitNesse reduce customer effort** is asserted without measurement
  (p. 71); cost shifts to *fixtures* on the programmer side, mentioned but not quantified. - **The
  growth of re-execution cost** is identified (p. 70), but no rule arbitrates between automating,
  sampling or abandoning old tests. - **The story-test link** is treated as obvious: without an
  expectation on the card before coding, "it is likely the programmers could have coded different
  behavior" (p. 69). Plausible, not demonstrated. - Chapter 5 announces **four steps** for
  constituting the customer team and develops only three (p. 64): a text defect, which leaves
  unknown whether a step was omitted in editing.

## What an agent can conclude, and what it cannot

**What an agent can do.**

1. **Choose a proxy with awareness of the cost.** Each substitute has a nameable bias: the manager
   amplifies information through hierarchy (p. 56); the development manager has divergent goals and
   no real usage (p. 57); the salesperson reasons in lost sales (p. 57); the domain expert writes for
   experts (p. 58-59); marketing counts features (p. 59); the trainer optimizes training and support
   optimizes supportability (p. 61).
2. **Distinguish questions that require a user.** Domain model and business rules: the expert is
   enough. Workflow and real usage: a user is needed (p. 58). An operational criterion for routing a
   question.
3. **Apply the fallback sequence**: real users → task force supervised by the proxy → proxies of
   different types → competitive analysis → early delivery (p. 62-63). The order is explicit and
   prioritized.
4. **Refuse to substitute oneself.** Developers accumulate the flaws of all proxies without their
   advantages (p. 63). An agent that "knows what the user wants" without a source reproduces the
   analyst intuiting from their office (p. 61).
5. **Structure test work**: notes on the back of cards then complete tests; tests before coding; four
   follow-up questions; stop when the test no longer clarifies; low-level cases sent back to unit
   tests (p. 67-70).
6. **Assign roles**: the customer specifies and runs; the programmer tools and completes; the tester
   brings doubt; the product manager organizational objectives (p. 69-73).

**What an agent cannot conclude.**

- That a proxy is *equivalent* to a user, nor extrapolate an error rate: the book provides no
  comparative basis.
- That a task's success with a proxy guarantees satisfaction of real users — the health site (p. 58)
  and "automated book" (p. 60) sidebars show the opposite.
- That "the customer specifies the tests" means "the customer writes test code": the text separates
  specification (customer) and automation/*fixtures* (team).
- That the number of tests is a quality metric: Cohn rejects full coverage (p. 72) and makes stopping
  depend on a value judgment.
- That FIT or FitNesse are necessary: they are examples of "excellent" and popular tools (p. 70-71),
  not a condition of the practice.
- Reconstruct the fourth step of constituting the customer team (p. 64).
- Generalize the anecdotes to an undescribed context — notably a user or customer who would not be
  human: the book assumes a human customer able to commit their responsibility.
