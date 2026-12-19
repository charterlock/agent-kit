# Running example, part one — chapters 9-13

This digest follows the running example of *Growing Object-Oriented Software, Guided by Tests* from chapters 9 to 13: the commission, the WALKING SKELETON, the first acceptance test, the arrival of the market, and the first bidder. Pagination: printed page = PDF page − 25. The Java listings are degraded during extraction, so the sequence of decisions is described rather than the code; figures are also absent from extraction, only their captions remain — flagged throughout the text by `[content missing]`.

## 9. The commission — pp. 75-81

### The business problem

The team works for Markup and Gouge, a company that buys antiques on the professional market. Its buyers spend their time manually watching online auctions at Southabee's and have missed items for lack of responsiveness. Management therefore commissions an **Auction Sniper**: an application that watches auctions and bids automatically "slightly higher whenever the price changes, until it reaches a stop-price or the auction closes" (p. 75).

Before discussing features, the team fixes a vocabulary with the buying group — Item, Bidder, Bid, Current price, Stop price, Auction, Auction house (p. 75). The book presents this as a clarification "to avoid confusion" (p. 75), not as a modeling ceremony: it is the project's first act of language, and it will directly serve to name the tests.

The list of needs is long (bidding on groups of related items, for example). It is unachievable within a useful timeframe, so the buyers accept a basic version first (p. 76). Two scope simplifications are agreed: in the online system there is one auction per item, so the item identifier designates the auction; and the Sniper handles neither payment nor delivery, other systems take care of that (p. 76).

The technical target is set early: Java Swing application, on a workstation, several items at once, displaying identifier, stop price, current price, and status; values change when events arrive from the auction house (p. 76). A rough UI mock-up exists (Figure 9.1, `[content missing]`), accepted as incomplete: "close enough to get us started" (p. 76).

### The protocol, discovered from outside

In parallel, Southabee's technicians provide a document describing their protocol, which relies on XMPP (Jabber) (pp. 76-77). The book interrupts the narrative to explain XMPP: streams of XML elements, decentralized client/server architecture, JID, resources, and priorities (p. 77). It is not general knowledge: it is the raw material of the constraints the code will have to absorb.

The protocol itself is tiny (p. 78):

- bidder commands: **Join** (the sender identifies the bidder, the session name identifies the item) and **Bid** (a price);
- auction events: **Price** (accepted price, minimum increment, bidder name) and **Close** (the auction is over, the last price wins).

Messages fit on one line as key/value pairs, prefixed by a protocol version (`SOLVersion: 1.1; ...`), and the item identifier becomes a login name (`auction-12793`) (p. 79). A minimal state machine is derived: join, a few bidding rounds, close, won or lost (Figure 9.3, `[content missing]`, p. 78). The stop price is deliberately left aside "to keep things simple ; it'll turn up in Chapter 18" (p. 79).

### Slicing into increments

The chapter then names the central skill: "A critical technique with incremental development is learning how to slice up the functionality so that it can be built a little at a time" (p. 79). Dual criterion: each slice must be significant and concrete enough that you know when it is finished, and small enough to bear on a single concept and be reached quickly. Slicing also serves risk management: regular concrete feedback, a plan adjustable as the team learns the domain and technologies (p. 79).

The first slice is the WALKING SKELETON, which "will cut a minimum path through Swing, XMPP, and our application ; it's just enough to show that we can plug these components together" (p. 79). The chosen sequence (p. 80):

1. single item: join, lose without bidding — this is the subject of chapter 10;
2. single item: join, bid and lose;
3. single item: join, bid and win;
4. display price details;
5. multiple items;
6. add items via the interface;
7. stop bidding at the stop price.

The order is dictated not by technique but by the buyers: they prioritize the interface before the stop price, both to feel comfortable with the application and because there will be no simple way to add several items with their respective stop prices without an interface (p. 80). The plan is copied onto an index card (Figure 9.4, `[content missing]`) and remains explicitly provisional: "We don't know if this is exactly the order of steps we'll take" (p. 81).

### What the book concedes from the start

An entire section, "This Isn't Real" (p. 81), defuses objections: the architecture is not realistic (XMPP is "neither reliable nor secure", hence unsuitable for transactions), the planning is not agile planning (a single task list, no release plan), and the usage design is not realistic. The book claims that the techniques described hold regardless of the foundation, and notes along the way that major systems have been built on a protocol as inappropriate as HTTP (p. 81). It is an honest concession, and it bounds what the example can prove.

## 10. The WALKING SKELETON — pp. 83-88

### You do not start with a unit test

The chapter opens with a question and its blunt answer: can we finally write the first unit test? "Not yet." (p. 83). The first task is to create the WALKING SKELETON, whose purpose is to understand the requirements well enough to propose and validate an overall structure, map the terrain, and make the decisions testable so they can be changed with confidence later (p. 83).

The book warns that this costs "a surprising amount of effort", for two distinct reasons (p. 83): deciding what to do brings up all sorts of questions about the application and its place in the world; and automating build, packaging, and deployment to a production-like environment brings up technical and organizational questions.

This is **ITERATION ZERO**: an initial analysis and setup step, time-boxed, before functional development, whose important task is "to use the walking skeleton to test-drive the initial architecture" (p. 83). And the rule still holds: "Of course, we start our walking skeleton by writing a test" (p. 83).

### The first acceptance test

The skeleton must cover the three components: interface, sniping component, communication with an auction server. The thinnest imaginable slice, first on the list, is: join an auction then wait for it to close. No bid yet: we only want to know that both sides communicate and that we can test the system from the outside, through the client interface and by injecting events "as if from the external auction server" (p. 84).

The working method is named: write the test as if the implementation already existed, then fill in — "programming by wishful thinking" [Abelson96] (p. 84). Justification: starting from the test concentrates on what the system must do rather than on the complexity of doing it, and you build the infrastructure to test as you want to test, instead of writing tests to adapt to existing infrastructure (p. 84).

The scenario, in five steps (p. 84): an auction sells an item; a Sniper starts bidding; the auction receives a Join request; the auction announces Closed; the Sniper displays that it has lost. It is a transition of the state machine (Figure 10.1, `[content missing]`).

The acceptance test has a telling name, `AuctionSniperEndToEndTest`, and relies on two helpers: a `FakeAuctionServer("item-54321")` and an `ApplicationRunner` (p. 85). The test body reads like the scenario: `startSellingItem()`, `startBiddingIn(auction)`, `hasReceivedJoinRequestFromSniper()`, `announceClosed()`, `showsSniperHasLostAuction()`, with two `@After` to stop the auction and the application.

Two naming conventions are set out, and they carry meaning: methods that provoke an event are in the imperative (`startBiddingIn`), those that observe are in the indicative (`showsSniperHasLostAuction`), the second throwing an exception if the expected state is not displayed (p. 86 and note 1). Architectural detail already inscribed in the test: `FakeAuctionServer` is tied to a given item, which reflects the auction house hosting several auctions each selling one item (p. 86).

### One language at a time

A short but decisive section, "One Domain at a Time" (p. 86): the test speaks auctions and Snipers, never messaging layers or UI components, which are "all incidental detail here". Keeping the language consistent helps see what is significant, and protects the test when the implementation inevitably changes. It is the clearest statement of the principle: the acceptance test describes the business, not the plumbing.

### Infrastructure choices

To make this test pass, four things must be found or written (p. 86): an XMPP broker, a fake auction house speaking XMPP, a UI testing framework, and a harness able to support a multithreaded and asynchronous architecture — plus version control and an automated build/deploy/test chain. The book accepts the contrast: compared with a unit test of a class, "there is a lot to do—but it's essential" (p. 86), and writing the test already forces structural decisions such as packaging and deployment.

Choices retained: Openfire as broker and Smack as client library; WindowLicker to test Swing, because it handles asynchrony (pp. 86-87). The reason for choosing WindowLicker is explicit: Swing and messaging are both asynchronous and event-driven, and the framework must cope with that.

### What end-to-end imposes

"End-to-End Testing" (p. 87) states the difference from the unit test: the test runs in parallel with the application and does not know when it is ready, whereas a unit test drives an object on the same thread and can assert directly on its state. An end-to-end test cannot look inside: it must wait for a visible effect (UI change, log line), typically by polling periodically and failing after a timeout. Additional complexity: the application must remain stable long enough after the triggering event for the test to catch the result; a value that merely flickers would be too unreliable. Hence the technique: drive the application and walk through the scenario step by step, waiting for an assertion to succeed before sending the next event (p. 87).

Accepted consequence: these tests are slower and more fragile ("perhaps the test network is just busy today"), their failures may require interpretation, and the book reports teams where a timing-related test must fail several times in a row before being reported — unlike unit tests, which must all pass every time (p. 87).

### Uncertainty exposed immediately

"Ready to Start" (p. 88) acknowledges that this first test is not really end-to-end, since it does not include the real auction service, which is unavailable. The wording is worth retaining: "An important part of the test-driven development skills is judging where to set the boundaries of what to test and how to eventually cover everything" (p. 88). The fake server is built from Southabee's documentation, which "might or might not be correct".

The response is not to deny the risk but to record it: the risk is noted in the plan and a slot is planned to test against the real server as soon as there is enough functionality to complete a meaningful transaction — "even if we end up buying a hideous (but cheap) pair of candlesticks in a real auction" (p. 88). Economic justification: the earlier a divergence is found, the less code rests on the misunderstanding and the more time remains to correct it. This is where the example exposes its uncertainty instead of masking it.

## 11. Passing the first test — pp. 89-103

### The test bench

The test script starts Openfire, creates the Sniper and auction accounts, then runs the tests; each test starts one instance of the application and one of the fake server, which communicate via the server (p. 89). Local settings: Openfire 3.6, accounts `sniper/sniper` and `auction-item-54321/auction` (plus a second item), no offline messages so no persistent state, "System Name" set to `localhost`, and resource policy "Never kick" (p. 89). This last setting is a configuration detail that will become a character in chapter 12.

Two components to write: `ApplicationRunner` and `FakeAuctionServer` (p. 89).

`ApplicationRunner` wraps management of the Swing application and communication with it: it launches it as from the command line, keeps a reference to its main window to interrogate state and to stop it (p. 90). WindowLicker provides most of the work via the notion of `ComponentDriver`: an object that manipulates a UI feature and fails by timeout if it does not find the component. Here, you look for a label displaying a given string.

The runner's details are decisions, not just mechanics (p. 91):

- the application is called by its `main()`, to check that the pieces are correctly assembled, with the convention of a `Main` class in the root package;
- WindowLicker only drives components in the same JVM, so the Sniper runs in a new thread — "Ideally, the test would start the Sniper in a new process, but that would be much harder to test ; we think this is a reasonable compromise" (p. 91);
- a single item at this stage; the identifier is passed to `main()`;
- exceptions from `main()` are simply printed, pending better;
- the timeout is lowered to one second to avoid slowing down failures;
- you wait for the `Joining` status before continuing, which proves the application has attempted to connect;
- `dispose()` at the end of the test so the window is not garbage-collected by another test.

`AuctionSniperDriver` extends `JFrameDriver` with a `GesturePerformer`, a search for a named and displayed top-level window, and a 100 ms `AWTEventQueueProber` (p. 91). The mechanics matter less than the contract: if the expected feature is not found, the test fails.

`FakeAuctionServer` has three responsibilities (p. 92): connect to the broker and accept the Join request; receive messages from the Sniper or fail if nothing arrives within the delay; let the test send protocol-conforming messages. Since Smack is event-driven, you must listen at two levels: chat events (someone joins) and in-chat events (message received).

The minimal implementation accepts being minimal (p. 93): a single variable for the current chat, where a real server would manage one chat per bidder — "this is a fake ; its only purpose is to support the test, so it only needs one chat". A `SingleMessageListener` encapsulates a blocking one-element queue; `receivesAMessage()` waits five seconds then fails. `hasReceivedJoinRequestFromSniper()` merely checks that a message arrived, since the Sniper sends only Joins for now; `announceClosed()` first sends an empty message, for lack of an event to represent (pp. 93-94).

The broker requires no code: a local Openfire instance, with logins matching the item identifiers used by tests (p. 95).

### The confession of compromise

"A Working Compromise" (p. 95): the team cheats a little to move forward. Each developer must have their own environment to avoid hindering others — the book cites teams that made life complicated for themselves by refusing one database per developer. But in a professional organization, one would expect at least a test bench representing the production environment, with processing distributed over the network and a build cycle that uses it (p. 95). The local setup is therefore not a scale model of reality; it is an acknowledged stopgap.

### The discipline of small steps

Before coding, the build: an ant script, and above all "a single command that reliably compiles, builds, deploys, and tests the application", run in a loop; coding starts only once build and automated tests are operational (p. 95).

Then comes the methodological confession: at first the technique seemed too meticulous ("Just write the code, we know what to do!"); in hindsight it takes no longer and makes progress much more predictable, because concentrating on one aspect at a time guarantees understanding it — "as a rule, when we get something working, it stays working" (p. 95). Some steps take longer to explain than to code.

### Four failures, four additions

The chapter then runs four cycles, each with its failure message and minimal implementation. This is the most useful part for understanding the rhythm.

**1. No window.** The test finds no component named "Auction Sniper Main"; the failure occurs in the `@After` that stops the application, even before the test body (p. 96). WindowLicker is verbose and readable: it says what it looked for, what it found, and where the call comes from. Addition: a `MainWindow` class extending `JFrame`, called from `main()`, with the right name. The implementation is described as "a little messy" because Swing requires creating the UI on its dispatch thread, and the code is slightly complicated to keep the window reference (pp. 96-97). Benefit: "our harness is working, which is one less thing to worry about" (p. 97).

**2. No displayed state.** The window exists, but not the "sniper status" label expected at `Joining` (p. 97). Addition: a label in `MainWindow`, named, initialized to `Joining`, with `pack()` (p. 98).

**3. No Join.** The interface works but the auction receives nothing: `Expected: is not null / got: null`, a message "a bit cryptic", but the stack trace names the problem (p. 98). Addition: an XMPP connection in `Main`, argument parsing (host, user, password, item), construction of the auction identifier, creation of a chat with an empty `MessageListener`, and sending an empty message (pp. 99-100). The book attaches two remarks to this step: the connection is kept outside the `invokeAndWait()` that creates the window, to let the interface stabilize; and accepting frankly naive code is sometimes worthwhile — "we've often found it worth writing a small amount of ugly code and seeing how it falls out. It helps us to test our ideas before we've gone too far, and sometimes the results can be surprising. The important point is to make sure we don't leave it ugly" (p. 100).

**4. No Lost.** The label still shows `Joining` while the auction has announced closure (p. 100). Addition: a real `MessageListener` that updates the status via `invokeLater()` so as not to block Smack, and renaming `connect()` to `connection()` for readability (p. 100). The test passes.

### The retained-chat trick

A useful interlude, "Why the Chat Field?" (p. 101): the created chat is stored in a field named `notToBeGCd`. The `ChatManager` documentation is quoted: the manager keeps references to all current chats but holds none itself, so the reference must be kept. Without it, the garbage collector can collect the chat and Smack will deliver the message to a new chat. The field name is deliberately clumsy "to highlight in the code why we're doing it", with the admission that a better solution will come (p. 101). It is a rare example where a library detail is made visible in the code rather than hidden.

### The necessary minimum

The chapter's conclusion (p. 102) is a lesson in dosage: Steve was described in a school report as "a fine judge of the necessary minimum", a skill he finds again in writing software during iteration zero. The point is not to deliver little, but to validate the system's initial structure end-to-end — deployment included — to prove that the chosen packages, libraries, and tools really work. Hence the urgency of reducing functionality to the minimum sufficient to test the assumptions, and the lack of content in the Sniper's messages: filling the messages would have been a diversion. Detailed code design is deliberately neglected at this stage: "that effort will come soon enough" (p. 102).

The book also specifies what it cuts: diversions, reading documentation and mailing lists, and debates about the project's purpose. Iteration zero brings up project charter questions, and sponsors should expect deep questions about purpose (p. 102). The first item on the list is checked off (Figure 11.5, `[content missing]`).

## 12. Getting ready to bid — pp. 105-121

### The next test

"An Introduction to the Market" (p. 105) recalls the core behavior: bid higher when the price changes. Two items on the list are grouped into a coherent slice: join/bid/lose, where the auction rises from the minimum indicated by the auction, and join/bid/win, where you must distinguish who wins to avoid bidding against yourself.

The book sets out a distribution assumption it does not demonstrate: the application handles only the client side of the protocol, and XMPP is relied upon for classic distributed-system problems, "in particular, we expect it to ensure that messages between a bidder and an auction arrive in the same order in which they were sent" (p. 105). It is an expectation, not a verification.

From here on, the role of tests changes: the first served to bring out the structure; from now on acceptance tests show incremental progress (p. 105). Calibration principle: "Each acceptance test we write should have just enough new requirements to force a manageable increase in functionality" (p. 106).

The new test, `sniperMakesAHigherBidButLoses`, adds three steps to the scenario: the auction sends a price, you check the Sniper displays it is bidding, you check the auction has received an incremented bid (p. 106). To make it pass, you must distinguish Price and Close, display the current price, generate a bid, and extend the fake server. The full test chains: `reportPrice(1000, 98, "other bidder")`, `hasShownSniperIsBidding()`, `hasReceivedBid(1098, SNIPER_XMPP_ID)`, `announceClosed()`, then the lost status (p. 106). The first `hasReceivedJoinRequestFromSniper()` serves as a synchronization point between the Sniper and the auction (p. 106). The constant `SNIPER_XMPP_ID` is in practice `sniper@localhost/Auction`, because the XMPP layer builds a longer name than the base identifier (p. 107).

Two simplifications are flagged: money is represented by integers, "imagine that auctions are conducted in Japanese Yen"; a real system would have a monetary domain type in fixed decimal, but the example favors space on the page (p. 107).

### The fake server becomes precise

`reportPrice()` sends a formatted Price message. `hasReceivedBid()` is more interesting: rather than parsing the incoming message, the fake server builds the expected message and compares strings (p. 107). The Hamcrest `Matcher` rises from `SingleMessageListener` to `FakeAuctionServer` to make the criterion parameterizable.

This first version creates an asymmetry: the Join check is much laxer than the Bid check, both in content and sender. The book identifies it and immediately corrects it, with a useful maxim: "We defer a great many decisions when developing incrementally, but sometimes consistency and symmetry make more sense" (p. 108). Message formats are extracted to `Main`, since the Sniper must now build them.

A fine ordering detail: the Sniper identifier is checked *after* the message content, which forces the server to wait for the message to arrive — hence to have accepted a connection and established `currentChat` (p. 108). Checking the identifier first would make the test fail prematurely.

### The accepted duplication

"Double-Entry Values" (p. 109) raises a dilemma every contract test encounters: the same constant is used to build the Join and to check it. Advantage: no duplication, and the link between both sides of the system is expressed in the code. Risk: being wrong on both sides without any test detecting invalid content. The question asked is the right one — "The critical question is, what do we think we're testing?" — and the answer is situated: here, communication functions matter, the messages are simple enough to rest on string constants, and you want to find the formats via the IDE. The book adds that other developers could conclude otherwise "and be right for their project" (p. 109). It moreover extends the question to persistence layers: same framework to write and read? cache? direct SQL queries to verify?

### The surprise failure

This is the chapter's most instructive moment. Adding the check method `hasShownSniperIsBidding()`, the team expects a failure on the label text and gets something else: `Expected: is not null / got: null`, plus, on standard error, `conflict(409)` in `SASLAuthentication.bindResourceAndEstablishSession()` (p. 110).

Diagnosis: the second test connects with the same account and the same resource name as the first; the server, configured like Southabee's, refuses multiple connections, and believes the first is still open. In production it would work, since closing the application would kill the process and hence the connection. But the chapter 11 compromise — running the application in a thread rather than a process — "has caught us out" (p. 111). Fix: a disconnect callback on window close (`disconnectWhenUICloses`, via a `WindowAdapter`). The test then fails as expected: the label shows `Lost` instead of `Bidding` (p. 111).

Two lessons overlap. The first is that the price of a test compromise can be paid several chapters later, and the failure message does not always name the cause. The second is set out in "Infinite Attention to Detail?" (p. 112): the conflict was caught "by luck or insight", because the server configuration resembled the real one. With the opposite option — a new connection evicts the old one — the tests would have passed, with only a conflict message on standard error, and the defect would have appeared in production. Hence the book's position: you cannot cover every configuration option of an entire system, "At some level we can't, and this is at the heart of what professional testers do"; what you can do is exercise as much of the system as possible, as early as possible, and repeatedly, while keeping component quality and pushing for simplification (p. 112).

### Descending into the unit loop

"Outside-In Development" (p. 112) names the strategy: start from the external event that triggers the behavior, enter the code object by object until a visible effect (message sent, log line) proves the goal is reached. The end-to-end test gives both ends; the intermediate space remains to be explored. The book specifies that it here strictly follows TDD rules, while admitting that on a real project the team sometimes designs a little further ahead to keep an overview (p. 112).

The entry point is identified: an object that receives the raw message from Smack must translate it into an exploitable auction event, which will trigger a Sniper action and a UI change (p. 112). The existing object is the anonymous `MessageListener` class in `Main`, which "implicitly accepts a Close message (the only kind of message we have so far)" (p. 113). We want to make this explicit before adding features.

First decision: promote the anonymous class to a top-level class, which forces it to have a name. The word "translate" from the previous paragraph gives `AuctionMessageTranslator` (p. 113). Second problem: the anonymous class captured the `ui` field. The obvious solution — passing the `MainWindow` — is set aside for two reasons. The first is testability: you would have to interrogate the state of a live component on the Swing thread (p. 113). The second is more structural: "such a dependency would break the 'single responsibility' principle which says that unpacking raw messages from the auction is quite enough for one class to do, without also having to know how to present the Sniper status" (p. 113). The principle is here a splitting tool, not a slogan.

Decision: the translator delegates handling of an interpreted event to a collaborator represented by an `AuctionEventListener` interface, passed to the constructor. And the book accepts ignorance: "We don't yet know what's in this interface and we haven't yet begun to think about its implementation. Our immediate concern is to get the message translation to work ; the rest can wait" (p. 113). It is a point to retain for an agent: the interface is discovered by the test, not specified in advance.

### The first unit test

You start with the simplest event: Close has no value, it is a simple trigger (p. 114). The test is built very slowly. First the name, very long and descriptive, with the justification that JUnit selects methods by reflection and so you never have to call them in code (p. 114). The test is called `notifiesAuctionClosedWhenCloseMessageReceived`.

Then the action: build a Smack `Message` and give it a body `SOLVersion: 1.1; Event: CLOSE;`, then call `processMessage`. Package convention: tests live in a different package from the tested code, to force passing through public interfaces "like any other client, rather than opening up a package-scoped back door for testing", with a secondary benefit for IDE navigation (p. 114).

Then the constant `UNUSED_CHAT = null`, with an explanation worth keeping: the `Chat` constructor is package-scoped and would require a chain of dependencies; `null` is passed to satisfy the compiler, but with a name that says what it means. And a clear distinction: "this null is not a null object [Woolf98] which may be called and will do nothing in response. This null is just a placeholder and will fail if called during the test" (p. 115).

The `AuctionMessageTranslator` skeleton is generated from `MessageListener`, with a `TODO`. Then comes the expectation, with JMock: a `Mockery`, a mock of `AuctionEventListener`, and the assertion `oneOf(listener).auctionClosed()` (p. 115). The book calls this line "the most significant line in the test, our declaration of what matters about the translator's effect on its environment" (p. 116).

The failure is explicit: `expected once, never invoked: auctionEventListener.auctionClosed()` (p. 116). Two things to pass: wire translator and listener, passing the listener to the constructor — "it's simple and ensures that the translator is always set up correctly with a listener—the Java type system won't let us forget" (p. 116) — then call `auctionClosed()`. The test passes.

The book defuses the obvious objection: "This might feel like cheating since we haven't actually unpacked a message. What we have done is figured out where the pieces are and got them into a test harness—and locked down one piece of functionality that should continue to work as we add more features" (p. 116). It is an operational definition of progress in TDD: we have not parsed, but we have fixed a contract and a position.

### The test fixture as structure

"Simplified Test Setup" (p. 117) explains the choice to declare all test fields `final` and initialize them at construction: JUnit creates a new instance per test method, so fields are recreated each time, and this constraint "flushes out any circular dependencies". The image proposed is that of a lattice of objects serving as a frame for the test. Exceptions draw attention to a possible dependency loop; the book notes that NUnit, which reuses the instance, would require explicitly renewing support values and objects (p. 117).

### Closing the loop on the interface

The translator is reintegrated into the application: `Main` implements `AuctionEventListener`, status logic migrates into `auctionClosed()`, the chat is created with `new AuctionMessageTranslator(this)`, the Join is sent via a constant format, and the chat remains retained (p. 117). The structure matches Figure 12.2 (`[content missing]`).

Assessment of the step, "What Have We Achieved?" (p. 118): a feature extracted into a separate class, hence named and unit-testable; `Main` simplified since it no longer interprets message text. The book announces that the interest will grow with the application, by keeping responsibilities and relationships clear.

### Second test: parsing a price

Before writing the test, a temptation is examined: modeling messages as types, like good object-oriented enthusiasts. It is rejected, for lack of behavior clear enough to justify a structure: "so we back off the idea" (p. 118). You start from a simplistic solution and will adapt. It is an example of EMERGENT DESIGN applied to the model itself, not just to the code.

The second test has the same structure as the first, with another input string and another expected method: `notifiesBidDetailsWhenCurrentPriceMessageReceived`, with `exactly(1).of(listener).currentPrice(192, 7)` and a body `SOLVersion: 1.1; Event: PRICE; CurrentPrice: 192; Increment: 7; Bidder: Someone else;` (pp. 118-119). To compile, add `currentPrice(int price, int increment)` to the interface — "a keystroke in the IDE" (p. 119).

The failure is of a different nature from the previous one: `unexpected invocation: auctionEventListener.auctionClosed()` facing `expected once, never invoked: currentPrice(<192>, <7>)` (p. 119). The code calls the wrong method; the mock fails immediately and the stack trace shows the offending line, with `$Proxy6.auctionClosed()` as the runtime substitute. The book emphasizes that the diagnosis is obvious here, which is not always the case.

The rough implementation splits the body into key/value pairs, reads the `Event` field, and dispatches: `CLOSE` calls `auctionClosed()`, `PRICE` calls `currentPrice()` with `Integer.parseInt` on `CurrentPrice` and `Increment` (p. 120). You must also fix `FakeAuctionServer` to send a real Close event instead of an empty message, otherwise end-to-end tests will fail for the wrong reasons. Rerunning the end-to-end test reminds that work remains: the label still shows `Joining` rather than `Bidding` (p. 120).

### What is discovered along the way

"Discovering Further Work" (p. 120) records two debts rather than settling them right away, so as not to break the flow: the code assumes a well-formed message at the right version, which is risky for input coming from an external system — adding error handling goes on the list (Figure 12.3, `[content missing]`); and the translator mixes parsing and dispatch, which makes it less clear than it could be — to be revisited as soon as the acceptance test passes. The wording matters: both problems are seen, named, deferred, not forgotten.

### The status of first-cut code

"Finish the Job" (p. 121) draws the chapter's moral: the essential work consists in deciding what to say and how to say it — a high-level end-to-end test, long unit-test names, classes extracted to separate fine aspects, small methods to keep each layer at the same level of abstraction. But first you write a rough implementation to prove you know how to make the code work, then rework it.

And the warning, which applies to any agent tempted to ship the first draft: "'first-cut' code is not finished. It's good enough to sort out our ideas and make sure we have everything in place, but it's unlikely to express its intentions cleanly... It's like carpentry without sanding—eventually someone ends up with a nasty splinter" (p. 121).

## 13. The Sniper makes a bid — pp. 123-137

### A new class, and the interface question

The application accepts Prices but does not know how to interpret them. On receiving a price, it must send a higher bid and update the status. `Main` could be extended, but the class is already cluttered: "it's already doing too many things at once" (p. 123). Hence `AuctionSniper`, the component at the heart of the application, which will implement `AuctionEventListener` instead of `Main`.

The next question is the graphical interface. Would moving `auctionClosed()` as is into the Sniper make sense? Should an `AuctionSniper` know the interface's implementation details, such as the use of the Swing thread? The book answers no, in the name of the same principle, and states the requirement clearly: "Surely an AuctionSniper ought to be concerned with bidding policy and only notify status changes in its terms" (p. 123).

Solution: a new relationship, `SniperListener`, with `sniperLost()`. The first unit test of `AuctionSniper`, `reportsLostWhenAuctionCloses`, expects `one(sniperListener).sniperLost()` after `sniper.auctionClosed()` (p. 124). The failure (`expected exactly 1 time, never invoked`) is resolved by a trivial implementation, then `Main` implements `SniperListener` and the UI update migrates into `sniperLost()` (pp. 124-125).

The passing end-to-end test still passes, the failing one fails at the same place: "so we haven't made things worse" (p. 125). That is the net's function: allow a responsibility to move without changing observable behavior.

### Plea for early reworking

"Focus, Focus, Focus" (p. 125) answers the objection of unnecessary gilding: the class's complexity served to bring out a concept. `sniperLost()` is judged clearer than `auctionClosed()`, because the name better matches what the method does. And the book accepts the economic position: "There are teams that overdo their design effort, but our experience is that most teams spend too little time clarifying the code and pay for it in maintenance overhead" (p. 125). Developers should not hesitate to create new types (p. 126). `Main` still does too much, but the team does not yet know how to split it: it goes further and will see where the code leads.

### Notification or dependency

To send a bid, whom should the Sniper talk to? Extending `SniperListener` is judged wrong: this relationship concerns tracking what happens to the Sniper, not making external commitments. The book mobilizes its typology: in the terms of "Object Peer Stereotypes" (p. 52), `SniperListener` is a NOTIFICATION, not a DEPENDENCY (p. 126).

Hence a new collaborator, `Auction`, embodying another domain: `Auction` handles financial transactions, accepts bids for market items; `SniperListener` returns feedback to the application on the Sniper's current state. `Auction` is a dependency — a Sniper cannot work without it — while the listener is not (p. 126). The distinction is not cosmetic: it determines who must be provided at construction and who can be optional or multiple.

### The bid test, and the asymmetry of expectations

The test `bidsHigherAndReportsBiddingWhenNewPriceArrives` sets price 1001 and increment 25, and expects two things: `one(auction).bid(price + increment)` and `atLeast(1).of(sniperListener).sniperBidding()` (p. 127). The failure lists both unmet expectations.

The reasoning on cardinalities is the real content: it does not matter that the listener is notified several times, it is a simple status, hence `atLeast(1)`; on the other hand a bid must leave exactly once, hence `one()`. "The test says that the listener is a more forgiving collaborator, in terms of how it's called, than the Auction" (p. 127). The `atLeast(1)` is applied retroactively to the other test, for consistency.

Two method notes accompany this test. On expected values: literals or computation? Computation is more readable but risks reimplementing the target code, and sometimes it is too complicated to reproduce; here it is trivial, so it is written in the test (p. 127). On JMock: the order of expectation declarations need not match the order of calls, unless order matters, in which case a sequence clause is needed (p. 128). The implementation adds `void bid(int amount)` to `Auction` and does `auction.bid(price + increment)` then `sniperListener.sniperBidding()`.

### Dependency loop and NULL IMPLEMENTATION

Reintegrating everything reveals a construction problem: to create the chat you need a translator, the translator needs a Sniper, the Sniper needs an `Auction`, and the `Auction` needs the chat to send a bid. A loop (p. 129).

Two moves untangle it. First, keep the code compiling: `sniperBidding()` is implemented on `Main`, and an empty anonymous `Auction` is passed to the Sniper — "to avoid having code that doesn't compile for too long" (p. 128). Second, a discovery in Smack's API: `ChatManager` does not require a `MessageListener` to create a chat, despite what the signatures of `createChat()` suggest. In the book's terms, the listener is a notification, so you can pass `null` then add the listener later (p. 129).

The book draws a remark on APIs: the possibility was visible only because Smack's source code was available; the API does not say so, the authors probably wanted to impose the right behavior, and the alternative — creation methods without a listener — would have bloated the API. "There isn't an obvious best approach here, except to note that including well-structured source code with the distribution makes libraries much easier to work with" (p. 129).

The final structure of `joinAuction()` creates the chat without a listener, retains it in `notToBeGCd`, builds an anonymous `Auction` that sends `BID_COMMAND_FORMAT` while swallowing the XMPP exception with `printStackTrace()`, adds the translator wrapping the Sniper, then sends the Join (p. 130).

The vocabulary gains a useful distinction: NULL IMPLEMENTATION resembles NULL OBJECT [Woolf98] — both respond to a protocol by doing nothing — but the intention differs. The null object is generally one implementation among others, introduced to reduce caller complexity; the null implementation is a temporary empty implementation, introduced to allow moving forward while deferring effort, intended to be replaced (p. 130).

### Two green tests, and one more debt

The end-to-end test passes: the Sniper can lose without bidding, and lose after bidding (p. 130). An item on the list is checked off. But the code includes catching and printing `XMPPException`, which the book calls "very bad practice": it accepts having done so to see the tests pass and obtain a structure, relying on the fact that end-to-end tests will fail anyway if sending fails. A task is added so as not to forget it (Figure 13.3, `[content missing]`).

### Cleanup 1: XMPPAuction

"Tidying Up the Implementation" (p. 131) starts from a finding: `joinAuction()` crosses several domains — managing chats, sending bids, creating snipers. And bid commands leave from two different levels, at the top and from the `Auction`. Since sending commands to an auction is the `Auction` object's business, `join()` is added to the interface, the anonymous implementation is extended, then extracted into a temporary nested class. The name comes from the distinctive trait: this implementation relies on messaging infrastructure, hence `XMPPAuction` (p. 131).

Immediate effect on readability: `auction.join()` expresses intent better than sending a string into a chat (p. 132). The class is promoted to top level. `joinAuction()` is still judged unclear, and the team wants to get the XMPP detail out of `Main` without being ready yet: "Another point to keep in mind" (p. 132).

### Cleanup 2: SniperStateDisplayer

The second annoyance is that `Main` implements `SniperListener`: starting the application and responding to events are two responsibilities (p. 133). The behavior is extracted into a nested class, `SniperStateDisplayer`, described as the bridge between two domains: it translates Sniper events into a representation displayable by Swing, which includes thread handling. It exposes `sniperBidding()`, `sniperLost()`, `sniperWinning()`, and factors `showStatus()` with `invokeLater()` (pp. 133-134).

`Main` is then reduced to the point of no longer participating in the running application: "It has one job which is to create the various components and introduce them to each other" (p. 134). `MainWindow` is marked as external on the diagram, to represent the Swing framework (Figure 13.5, `[content missing]`). It is the most accomplished form of the dependency principle: the core knows only interfaces, the plumbing is on the periphery.

### Cleanup 3: AuctionEvent

Remains the promise made in chapter 12: return to the translator (p. 135). First pass: constants, static imports, helper methods to reduce noise. Then the finding that much code manipulates a map of name/value pairs procedurally. Extraction of an inner class `AuctionEvent` encapsulating unpacking, with `type()`, `currentPrice()`, `increment()`, and a factory `from(String)`.

The book justifies confidence in this reworking: the class is protected by its unit tests (p. 135). And it identifies the nature of the extracted object: it is a value in the sense of the VALUE OBJECTS chapter — immutable, with no interesting difference between two instances of the same content (p. 136). The reworking separates two concerns: the upper level handles events and listeners, the inner object handles string parsing.

Associated general rule, "Encapsulate Collections" (p. 136): wrap common types, especially collections, in their own classes even when generics avoid casts, because the aim is to speak the language of the problem, not of Java constructs. The first version of `processMessage()` carries incidental noise (search, parsing); the second expresses itself in auction events. Rule of thumb: limit the passing of generic types, and see in a generic collection "a form of duplication" and a sign that a domain concept deserves to be extracted.

### Two construction-site disciplines

"Defer Decisions" (p. 136) returns to the technique already used twice: introduce a null implementation of a method or type to get past the next step. The null `Auction` made it possible to plug in a relationship discovered by a unit test without getting dragged into messaging problems, and thus to think about dependencies between objects without the pressure of a broken compilation.

"Keep the Code Compiling" (p. 136) gives the practical reason: as long as the code does not compile, you do not know where the boundaries of change are, since the compiler cannot say; you also cannot commit, which the team likes to do often; and the more open code there is, the more you keep in mind, which slows you down. Hence the conclusion: "One of the great discoveries of test-driven development is just how fine-grained our development steps can be" (p. 136).

### Emergent design

The chapter's closing, "Emergent Design" (p. 137), describes the alternation: add features, then reflect and clean up. Cleanup is presented as indispensable, lest you end up in unmaintainable disorder. The book gives itself the right to defer a reworking when it is not clear, with confidence to do it when ready, while keeping the code as clean as possible, in small increments, with techniques such as the null implementation to minimize breakage time.

The overall diagram shows a layer built around the core to protect it from its external dependencies. And the claimed method is to follow what the code says rather than impose preconceptions: "Sometimes, when we do this, we find that the domain takes us in the most surprising directions" (p. 137).

## The sequence of decisions, in one table

| Step | Test written first | Observed failure | Minimal addition |
|---|---|---|---|
| Walk. skeleton | `sniperJoinsAuctionUntilAuctionCloses` | no "Auction Sniper Main" window (p. 96) | `MainWindow`, `Main.main()` |
| Skeleton | same test | no status label (p. 97) | named `JLabel`, `Joining` |
| Skeleton | same test | no Join received (p. 98) | XMPP connection, chat, empty message |
| Skeleton | same test | status remains `Joining` (p. 100) | listener displaying `Lost` |
| Bid | `sniperMakesAHigherBidButLoses` | 409 conflict, then `Lost` instead of `Bidding` (pp. 110-111) | disconnect on close, then status |
| Unit | `notifiesAuctionClosedWhenCloseMessageReceived` | `auctionClosed()` never called (p. 116) | `AuctionMessageTranslator` + listener in constructor |
| Unit | `notifiesBidDetailsWhenCurrentPriceMessageReceived` | `auctionClosed()` wrongly called (p. 119) | key/value parsing + dispatch |
| Unit | `reportsLostWhenAuctionCloses` | `sniperLost()` never called (p. 124) | `AuctionSniper` + `SniperListener` |
| Unit | `bidsHigherAndReportsBiddingWhenNewPriceArrives` | neither `bid(1026)` nor `sniperBidding()` (p. 127) | `Auction.bid()`, `sniperBidding()` |

## What the book asserts without proving

- **That the slicing into increments is the right one.** The list of seven slices is presented as a provisional plan (p. 81); no data shows that another order would have failed, and the book concedes that it does not know whether this is the order actually followed.
- **That the cost of early reworking is nil or negligible.** "It didn't take any longer and our progress was much more predictable" (p. 95) and "most teams spend too little time clarifying the code" (p. 125) are experience claims, without measurement or sample. The book moreover acknowledges that some teams over-design.
- **That emergent design is superior to planned design.** Chapter 13 claims to "follow what the code says" (p. 137), but the team is explicitly influenced by its experience of similar codebases; the result is therefore not proof that the method produces this design, only that it accompanied it.
- **That fragile end-to-end tests remain useful.** The book admits timing-related failures and teams that require several consecutive failures before reporting (p. 87), without establishing an acceptable reliability threshold.
- **That bottom-up coverage is sufficient.** The argument on the swallowed `XMPPException` rests on "end-to-end tests will fail anyway" (p. 130), which assumes the error path is always observable by that test — not demonstrated.
- **That message order is guaranteed by XMPP.** It is posited as an expectation (p. 105), never verified in the example.
- **That the fake server's fidelity is acceptable.** The book itself writes the risk into the plan and plans a test against the real server (p. 88): the model's validity is therefore not established when the code is written.
- **That hunting configuration details is endless but manageable.** "At some level we can't" (p. 112) is an honest concession, but the proposed strategy — exercise early and often — is not quantified.
- **That duplicating message constants is a safe compromise here.** The argument ("messages are simple") is explicitly presented as a situated judgment, which others could rightly contradict (p. 109).

## What an agent can conclude, and what it cannot

**What it can conclude, with the text:**

1. A project can legitimately refuse to write a unit test first: the first artifact is an end-to-end acceptance test that forces the structure (pp. 83-84). "Not yet" is an argued answer, not a workaround.
2. A WALKING SKELETON is judged by its ability to cross all real layers — interface, logic, transport, deployment — not by its functional richness (pp. 83, 102). Message content can remain empty at this stage.
3. An object's testability is decided when its dependencies are chosen: refusing to pass a `MainWindow` to a translator is a design decision, not a testing preference (p. 113).
4. Mock cardinalities are a means of expressing the contract: `one()` for an external commitment, `atLeast(1)` for a status notification (p. 127).
5. A NULL IMPLEMENTATION is a dated and accepted progress tool, distinct from a NULL OBJECT, and intended to disappear (p. 130).
6. The claimed cycle is: failing test → rough addition → green test → reworking protected by tests, alternating with adding features (pp. 121, 135, 137).
7. A test failure can point to something other than what you think: the 409 conflict (p. 110) comes from an infrastructure compromise (application in a thread), not from the tested feature.

**What it cannot conclude:**

1. That this sequence is optimal, or that another split would have failed: the book provides no measured counterexample.
2. That the resulting design is the only possible one: `AuctionSniper`, `Auction`, `SniperListener`, and `AuctionMessageTranslator` are situated choices, and the book insists that they stem from the code and the team's experience (p. 137).
3. That the numbers cited (one-second timeout, five-second message wait, 100 ms polling) are recommended values: they are local settings justified by runtime convenience (pp. 91, 94).
4. That an end-to-end test replaces unit tests, or vice versa: the book shows both levels coexisting, with different roles and fragilities (p. 87).
5. That the technique works identically on a real distributed system: the architecture is explicitly declared unrealistic, and reliability and security are out of scope (p. 81).
6. That an agent could skip iteration zero and obtain the same information: the book asserts that this is where questions about the application and tooling are revealed (p. 83), without offering a shortcut.
7. That the recorded debt (error handling, translator clarification, swallowed exception) is actually repaid in these chapters: it is named and deferred (pp. 120, 130), the verification belongs to the rest of the book.
