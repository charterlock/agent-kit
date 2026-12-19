# Running example, part two — chapters 14-19

This second part of the example covers six chapters going from a tiny feature (knowing whether you have won) to a three-component architecture, then to failure handling. The thread is not a sequence of patterns: it is a sequence of **decisions made visible by a failing test**, each leading to a reworking of responsibilities. The authors put it this way: "nothing shakes out a design like trying to implement it" (p. 160). This digest follows the book's order and focuses on what each test reveals, not on the final code.

**Pagination note.** The file's range (pages 139-225) covers chapters 14 to 19. Chapter 14, "The Sniper Wins the Auction", occupies printed pages 139-148 (PDF 164-173) and is covered below. The rule `printed = PDF − 25` is verified on all six chapters. Figures are absent from extraction, only their captions remain: `[content missing]` for images, and some listings are degraded by OCR. References to figures below therefore rely on the text and captions, never on the drawing.

**State on entry.** The Sniper knows how to bid: at each price from another bidder, it offers `price + increment`. The interface is a simple status `JLabel`. A single auction is followed, the item is passed as a command-line argument, no network failure or malformed message is handled. Chapters 14 to 19 add in turn: winning, a table, multiple items, separating `Main`, the stop price, then failure.

---

## 1. Chapter 14 — Winning the auction (p. 139-148)

### 1.1 The test describing victory

The new end-to-end test, `sniperWinsAnAuctionByBiddingHigher()`, takes up the losing scenario and changes the ending: the bidder receives a price of 1000 with an increment of 98, bids 1098, then receives a price of 1098 of which it is itself the author, then the auction closes. The test expects "Winning" then "Won" (p. 139-140).

The first failure is a high-level diagnosis, readable without reading the code: the label says "Bidding" where the test expects "Winning" (p. 140). It is the first methodological lesson: **the end-to-end test does not say where the defect is, it says the system does not yet tell the right story**. Localization comes next, by walking back up the event flow.

### 1.2 Who knows who bid?

The design question is explicitly posed: where to decide that the Sniper is winning? One option is set aside from the start: passing the bidder identifier all the way to the Sniper, which would introduce into the domain a knowledge of the XMPP identification format that the previous chapters worked to isolate. The answer retained is narrower: "did this price come from me?" (p. 140). It is a **binary choice**, not an identity.

Hence `PriceSource`, an enum `FromSniper` / `FromOtherBidder`, nested in `AuctionEventListener`. The book calls it a VALUE TYPE: code describing the domain rather than a boolean to reinterpret on each read (p. 141). The attribution decision belongs to the message translator, which compares the bidder identifier to the Sniper's.

The translator's unit test is split in two: a message from another bidder, a message from the Sniper itself. The first failure is instructive because jMock points to the faulty parameter: "parameter 2 did not match: <FromSniper>, because was <FromOtherBidder>" (p. 142). The fix is localized in `AuctionEvent.isFrom()`, and the book notes that the translator's earlier splitting ("Tidying Up the Translator", p. 135) made the addition almost free: two additional methods, a readable solution.

### 1.3 The Sniper acquires a state

The unit test `reportsIsWinningWhenCurrentPriceComesFromSniper()` needs neither price nor increment: "they're just details to get us to the interesting behavior" (p. 143). The Sniper simply must notify `sniperWinning()` when the price comes from it.

Once this notification is wired, the end-to-end test progresses and fails on "Won" expected, "Lost" obtained (p. 144). To decide between won and lost at closure, the Sniper must remember its state. Two tests precede the implementation: lose if the auction closes immediately, lose if it closes while the Sniper is bidding. They pass with the existing code; they are written to **not break** behavior when adding the transition.

This is where jMock's `States` appears. The test does not inspect a private field: it records the state when the Sniper notifies its neighbors (`sniperBidding()` then `sniperLost()`), and the assertion bears on the state at the moment of the significant call. The book claims the benefit: a "logical" representation of state, independent of the implementation, which will later allow radical changes without touching the tests (p. 146). The sidebar on *allowances* fixes the distinction: an expectation must occur, an allowance may occur; allowances serve setup, expectations carry the assertion (p. 146).

The implementation adds a boolean `isWinning`. The authors accept the apparent inconsistency with `PriceSource`: they tried an enum, found it too complicated for a private field of a small class, and the code reads well (p. 148). It is a useful admission: **stylistic consistency comes after local readability**, provided the scope remains small.

### 1.4 What the chapter establishes

- An end-to-end test describes the feature; unit tests localize the decision.
- A VALUE TYPE replaces a boolean or a string as soon as a domain concept is at stake.
- Internal state is tested through its **notifications**, not through introspection.
- Transitions not yet implemented are left untested (bidding → winning → bidding), which is an accepted gap, not complete coverage.

---

## 2. Chapter 15 — Towards a real interface (p. 149-173)

### 2.1 Replacing the label with a table, in one small step

The next need (displaying prices, then multiple items) makes the label insufficient. The decision is to move to a `JTable` associated with a `TableModel`: the table queries the model, the model notifies the table. The class is named `SnipersTableModel` "because we want it to support multiple Snipers" (p. 149) — the name anticipates a capability the code does not yet have.

The first step is deliberately tiny: replace the label with a table with **a single cell**. The high-level test changes target (a table driver instead of a label driver), fails because there is no `JTable`, then passes with a minimal model: one column, one row, one status text. Result: just as ugly, plus a default column header "A" (p. 151).

It is the practice the chapter will call "keyhole surgery" (p. 172): one feature at a time, across all layers, without ripping the application apart. The book justifies the choice by the cost of a big reworking: once started, you cannot stop, you cannot integrate without creating a branch, and merging with the team becomes harder.

### 2.2 Displaying prices: the test pulls the structure

The end-to-end test is enriched, not duplicated: it now checks a complete row — item identifier, last price, last bid, status (p. 152). The driver looks for a table row whose cells carry these values. The failure is precise: the row has only one cell, and "component 0 text was 'Bidding'" (p. 153).

The progression goes from the event toward the display. `AuctionMessageTranslator` does not need to change. `AuctionSniper` must transmit its state: rather than adding the same arguments to the four `SniperListener` methods, the authors introduce a VALUE TYPE, `SniperState` (later renamed), grouping identifier, last price, and last bid. It is the "bundling up" described on p. 59. The fields are `public final`: immutability is obvious, accessors are not yet justified, the ambition is to replace them later with action methods (p. 154). `equals()`, `hashCode()`, and `toString()` are generated by reflection, which is accepted as premature but immediately useful for tests.

Side decision: the item identifier is passed to the `AuctionSniper` constructor. It is available, and the Sniper must not depend on the `Auction` object to retrieve it, since that object might have its own form of identifier (p. 155).

The first unit test touched is the Sniper's, `bidsHigherAndReportsBiddingWhenNewPriceArrives()`, which now expects `sniperBidding(new SniperState(...))`. Then comes a table model test, `setsSniperValuesInColumns`, which introduces an accepted exception to the "Only Mock Types That You Own" rule: it mocks `TableModelListener`, because Swing's `TableModel` design lends itself to it (p. 157). The tests check the number of columns, the notification of a row change, and the values per column. Since `TableModelEvent` has no `equals()`, a matcher compares properties reflectively (`samePropertyValuesAs`). The `Column` enum replaces integer indexes, "more meaningful than just using integers" (p. 156).

The implementation uses a `switch` on `Column`, with a `default` throwing an exception to satisfy the compiler. The authors note they do not like the `switch`, "as it's not object-oriented" (p. 158), and keep an eye on it. An empty `SniperState` (`STARTING_UP`) allows showing something before connection.

The end-to-end test then progresses one notch and fails on the last price: "component 1 text was '1000'" instead of 1098, while the status column already correctly displays "Winning" (p. 159). **An end-to-end test progressing through successive failures gives a progress map**: each correct column is partial proof, each wrong column is the next task.

### 2.3 Simplifying events: detecting duplication through boredom

The program must now handle Winning, Lost, and Won like Bidding. The book describes the boredom: too much repetitive work to get each case through the layers. Then comes the diagnosis: if you continue, the Sniper's state will be transmitted by **two mechanisms** — the choice of listener method and the state object. "That's one mechanism too many" (p. 159).

The decision is to bring everything back to a single notification, `sniperStateChanged(SniperSnapshot)`, carrying both prices and status. To make the names right, the old `SniperState` becomes `SniperSnapshot` — "a description of the Sniper's relationship with the auction at this moment in time" (p. 159) — and the freed name `SniperState` becomes the enum JOINING, BIDDING, WINNING, LOST, WON. The column `SNIPER_STATUS` becomes `SNIPER_STATE`.

The "20/20 Hindsight" sidebar (p. 160) is important for the book's thesis: the authors do not present these renamings as errors avoidable by more initial design. They assert that "nothing shakes out a design like trying to implement it", that few developers know how to design right on the first try, and that their mechanism is to go early into critical areas, take small steps, and rely on tests to protect changes.

Consequence for tests: since the method no longer distinguishes events, you must look at the object. A matcher `aSniperThatIs(BIDDING)` extracts the `state` field via `FeatureMatcher` (p. 161). The book presents these small methods as **extensions of jMock's expression language**: "creating new nouns in jMock's expectation language" (p. 162).

### 2.4 Filling in numbers, then converting Won and Lost

The test `reportsIsWinningWhenCurrentPriceComesFromSniper()` is rewritten to call `currentPrice()` twice: once to trigger the bid, once to signal that the price comes from the Sniper. The Sniper keeps its last `SniperSnapshot` and evolves it through dedicated methods: `joining()`, `bidding(price, bid)`, `winning(price)`. `winning()` keeps the last bid, which explains why the winning snapshot carries 135 twice in the test (p. 162).

The book speaks of a "nearly a state machine" (p. 163): transitions are expressed by named constructors, which offers a clean mechanism to change state and package field reading/writing, but illegal transitions are not forbidden.

Converting Won and Lost simplifies further: the `isWinning` field disappears, the decision moves into `SniperSnapshot.closed()`, which queries `state.whenAuctionClosed()`. The enum implements this method per constant: JOINING and BIDDING give LOST, WINNING gives WON; the LOST and WON constants inherit the default implementation, which throws a `Defect` ("Auction is already closed"). The authors would prefer a field, but the Java compiler does not allow a constant to reference another defined later (p. 165).

The "Not Too Small to Test" sidebar (p. 165) is one of the chapter's clearest method points. `SniperState` seemed too simple to deserve a test, since it is exercised through `AuctionSniper`. The test written anyway revealed that closing an already closed auction was not handled. The fix is a defect exception, not business behavior. Two things are said there: **apparent simplicity is not an exemption from testing**, and programming errors must be distinguished from environment failures. The book acknowledges it would be better to make the case impossible, without seeing how.

### 2.5 Cleaning up what simplification made useless

Three cleanups follow, all mechanical and all guided by what has just been unified.

1. **The table model**: `setStatusText()` disappears, status strings migrate from `MainWindow` to `SnipersTableModel`, with a helper `textFor(SniperState)` (p. 166).
2. **The object column**: the `switch` is replaced by an abstract method `valueIn(SniperSnapshot)` implemented by each `Column` constant. `getValueAt()` becomes one line. A unit test of `Column` is written, "it may seem unnecessary now, but it will protect us when we make changes" (p. 167).
3. **The event path**: `MainWindow` only relays, which no longer warrants a method. `SnipersTableModel` implements `SniperListener`. `SniperStateDisplayer` becomes a DECORATOR renamed `SwingThreadSniperListener`, whose only remaining role is to push updates onto the Swing thread. `Main` wires the Sniper directly to the table model.

The book notes that `SniperStateDisplayer` "still serves a useful purpose" (p. 168): threading is not a domain translation, it is a technical constraint, and the DECORATOR isolates it. Figure 15.4 shows the table model as listener of the Sniper.

### 2.6 Column titles

The last visible detail is the "A" header. The end-to-end test is enriched via `driver.hasColumnTitles()` and also checks the window title. The failure is explicit: "component 0 text was 'A'" (p. 169). The implementation adds a `name` field to each `Column` constant and `getColumnName()` in the model. The unit test loops over all enum values (p. 170).

The book stops there on aesthetics: borders, alignment, `CellRenderer`, `TableColumnModel` are left to the reader, since they add nothing to the process (p. 171).

### 2.7 Chapter observations

- **Single responsibility**: `SnipersTableModel` represents the auction state in the interface, and nothing else. It could have decided to bid "because that would be simpler", but the bidding policy would then be untraceable and coupled to the interface (p. 171).
- **Keyhole surgery**: thin slices of behavior across the whole system, rather than a global replacement (p. 172).
- **Programmer hypersensitivity**: spotting the boredom of copy-paste as a design signal, while knowing how to defer when the code is not yet understood (p. 172). The book warns: there is no reproducible technique, it takes judgment.
- **Celebrate changing your mind**: quote Keynes — "When the facts change, I change my mind. What do you do, sir?" (p. 172) — and treat renaming as proof of understanding, not weakness.
- **It is not the only solution**: `AuctionSniper` may not need to know whether it has won; only the interface cares. The authors say so explicitly and do not do it, for lack of knowing whether it is the right choice (p. 173).

---

## 3. Chapter 16 — Bidding on multiple items (p. 175-189)

### 3.1 The test, and the false-positive trap

The test `sniperBidsForMultipleItems()` starts two auction servers, `item-54321` and `item-65432`, and makes the application bid on both. A second XMPP user, `auction-item-65432`, must also be declared on the test server side (p. 176).

A method detail worth retaining: display checks are **grouped** at the end, instead of being placed just after the corresponding trigger. The reason is a false positive encountered in an earlier version: each check caught the most recent change, the one just provoked. Grouping assertions guarantees they are true **at the same time** (p. 176). It is a lesson on asynchronous tests: a passing assertion may prove only the freshness of a state, not its persistence.

### 3.2 Adapting the tooling

`ApplicationRunner` goes from one to several servers (`FakeAuctionServer...`), rebuilds the command line (host, identifier, password, then the items), and checks one "Joining" row per item (p. 177). The test then fails on a cryptic message: `Expected: is not null / got: null` in `SingleMessageListener.receivesAMessage()`.

The book pauses to improve the diagnostic: merge the two assertions into `assertThat(message, hasProperty("body", messageMatcher))`, which produces "Expected: hasProperty("body", "SOLVersion: 1.1; Command: JOIN;") / got: null" (p. 178). The pretext is the repeated occurrence of the message; the lesson is general: **a test whose failure does not say what is missing costs time on every run**. A variant via `FeatureMatcher` would be better typed; it is not retained.

### 3.3 Separating connection from auction

`Main` is restructured: the XMPP connection is created once, then a loop walks arguments from index 3 and calls `joinAuction(connection, itemId)`. `notToBeGCd` goes from a value to a collection. The book comments: "This is ugly, but it does show us a separation between the code for the single connection and multiple auctions" (p. 179). The ugliness is accepted provisionally, with a note that it will be cleaned up; it is exactly the kind of compromise chapter 17 will address.

The test then fails on the display: a single row is expected for `item-65432`, but row 0 contains `item-54321`, so one of the items is ignored (p. 179). The book notes along the way that the arrival order of the two auctions is undetermined, which makes the test timing-dependent: it may fail looking for either one.

### 3.4 Extending the table model

`SnipersTableModel` receives `addSniper(SniperSnapshot)`. Since the call comes from the `Main` loop, outside the Swing thread, it is wrapped in `SwingUtilities.invokeAndWait()` (p. 180). The model itself remains single-threaded, which allows direct unit tests.

The added tests outline the model's rules:

| Test | What it fixes |
|---|---|
| `notifiesListenersWhenAddingASniper` | an insertion notifies an insertion-type event, the row appears and contains the snapshot |
| `setsSniperValuesInColumns` (adapted) | insertion is tolerated infrastructure (`allowing`), only the update of row 0 is asserted |
| `holdsSnipersInAdditionOrder` | rows keep the order of addition |
| `updatesCorrectRowForSniper` | an update targets the right row |
| `throwsDefectIfNoExistingSniperForAnUpdate` | an update without a matching row is a programming error |

Two design decisions appear there. First, `SniperSnapshot.isForSameItemAs()` decides identity itself, instead of the model extracting and comparing identifiers: better distribution of responsibilities and protection against "feature envy" (p. 181). Second, the absence of a matching row throws a `Defect`, not a business exception. The model replaces its single field with a collection and fires `fireTableRowsInserted`.

The book emphasizes that indexing in a logical grid is an area where TDD pays particularly: "Getting indexing right can be tricky" (p. 182), and tests clarify boundaries before verifying the implementation.

### 3.5 Adding items from the interface

The design simplifies: a text field and a button in a top bar, instead of a dialog. The end-to-end test does not have to change meaning; it is `ApplicationRunner` that changes implementation: `startSniper()` starts the application, then `startBiddingFor(itemId)` fills the field and clicks. The driver fails for lack of a named `JTextField` (p. 184).

`makeControls()` builds the bar, and the test then fails on the row missing from the table (p. 185). It is the "design moment": the button and field are in `MainWindow`, the connection and chat are in `Main`; an intermediary is needed. The authors use CRC cards to visualize roles and conclude that `MainWindow` must not manage "connection" or "chat": it delegates external actions to a collaborator. `UserRequestListener.joinAuction(String itemId)` is born (p. 185).

### 3.6 An intermediate test level

A simple unit test is impossible because of the Swing thread: nothing guarantees the code has finished executing when assertions pass. The book therefore introduces an integration test, in the sense "how our code works with a third-party library", with WindowLicker, and a `ValueMatcherProbe` that waits for a value (p. 186). The probe is retried until satisfied or expired.

The empty implementation makes the test fail on "Received nothing" (p. 187). `MainWindow` uses `Announcer` to manage its listeners and an `ActionListener` that extracts the field text and announces it. The method point is clear: `MainWindow` **translates** an internal Swing event (`ActionListener`) into a domain event (`UserRequestListener`); it does not know what the implementation will do.

The "Micro-Hubris" anecdote (p. 187) is worth citing: the first version returned the field's **name** (`item-id`) instead of its **text** (`item id`). That is precisely the bug that is hard to untangle in an end-to-end test, and the justification for the integration test.

### 3.7 Rewiring `Main`, and stopping

`Main` implements the listener by inlining the former `joinAuction()`. The `safelyAddItemToModel()` wrapper disappears: the listener is called on the Swing thread. The book notes that this is "not obvious from the code as it stands" and will need revisiting (p. 188). The end-to-end tests pass, "slightly stunned".

### 3.8 Chapter observations

- **The payback of reworking**: converting the test to multiple items was easy, the bulk of the work consisting in untangling existing code (p. 189).
- **A single place of compromise**: all classes have a focused responsibility, except `Main`, where compromises are stacked.
- **Honesty about tests**: the effort of writing enough tests forced consideration of edge cases that would have been left aside.
- **TDD Confidential**: the book admits omitting attempts. The signal that got them back on track: when tests became hard to write, "the setup and our assertions kept drifting apart" (p. 189). It is a very concrete design criterion: **a test whose setup and assertion diverge signals a misplaced responsibility**.
- **"Ship It?"**: no. "We don't believe that 'working' is the same thing as 'finished'" (p. 189). The `Main` code cannot be tested other than end-to-end, and gives no unit feedback on its internal quality.

---

## 4. Chapter 17 — Teasing apart `Main` (p. 191-203)

### 4.1 The role of `Main`

The book offers an image: for any non-trivial program, the top-level class is a "matchmaker" that finds components and introduces them to each other, then steps aside (p. 191). `Main` does that, but also implements components: too many responsibilities. The clue given is simple and transferable: **look at the imports**. `Main` imports three foreign packages (`java.awt.event`, `javax.swing`, `org.jivesoftware.smack`) plus the application package, and there is a package cycle between the top level and the UI. Java tolerates it; that is not a reason to rejoice.

### 4.2 Extracting the chat

`joinAuction()` interleaves two domain levels: the auction and the messaging. The object that locks the code to Smack is `Chat`, referenced three times (to avoid garbage collection, to build `XMPPAuction`, to attach the listener). It cannot be moved as long as `XMPPAuction`, `Chat`, and `AuctionSniper` form a dependency loop.

The solution is an `Announcer<AuctionEventListener>`: the translator announces events to an announcer, and the Sniper is added as listener afterward. This gives the Sniper the role of **notification** in the sense of object stereotypes (p. 52), not of constructed dependency. The book acknowledges that the code first looks worse, then invites you to "squint": the last three lines read in terms of auctions and snipers (p. 193).

Then the whole chat — creation, identifier format, announcer — is pushed into `XMPPAuction`, which takes the connection and the item identifier. The `Auction` interface gains listener management. Only the `notToBeGCd` "wart" remains.

### 4.3 Testing the integration of `XMPPAuction`

An integration test checks that `XMPPAuction` can create a chat, attach to a server, join, and receive closure. It uses `FakeAuctionServer` and a `CountDownLatch` to wait for the event, with an `AuctionEventListener` whose only `auctionClosed()` has an effect (p. 194). The test reuses the existing end-to-end infrastructure rather than inventing one for this single case.

`XMPPAuction` and `AuctionMessageTranslator` migrate into an `auctionsniper.xmpp` package, with their tests. A doubt is recorded: the constructor does real work (creating a chat), whereas the authors prefer constructors that only assign fields. They convince themselves it is "veneer" code, a bridge to an external library, testable only in integration because Smack imposes its own complicated constructors (p. 195).

### 4.4 Extracting the connection: `AuctionHouse`

The next type encapsulates the connection and creates `Auction`s per item. The name is sought for a long time, in the domain language: it will be `AuctionHouse`, with `Auction auctionFor(String itemId)` (p. 196). `XMPPAuctionHouse.connect(...)` carries the connection and the auction identifier format; `Main` has only one XMPP import left.

The integration test is retrofitted to go through the factory and renamed `XMPPAuctionHouseTest`; message constants go into `XMPPAuction`, connection identifier constants into `XMPPAuctionHouse`. The book sees a confirmation: the scope of the constants shrinks (p. 197).

### 4.5 Extracting the table model: `SniperLauncher`, `SniperCollector`, `SniperPortfolio`

The anonymous implementation of `UserRequestListener` becomes a class, `SniperLauncher`, to make its dependencies visible; `notToBeGCd` becomes local to the class. But its use of the table model is clumsy: it is given an initial snapshot, it is attached to the Sniper **and** to the auction, and the initial snapshot is created twice (here and in the Sniper constructor). The launcher is therefore reduced to its function: create an `AuctionSniper`, attach it to the auction, then entrust acceptance of the Sniper to a separate role, `SniperCollector`, implemented by the table model (p. 198).

The test `addsNewSniperToCollectorAndThenJoinsAuction()` checks the **order**: attach the listener to the auction, add the Sniper to the collector, then only `join()`. It uses jMock's `States` to express that the first two actions take place before joining, and a matcher `sniperForItem(itemId)` to identify the Sniper (p. 198). It is a case where the test bears on a sequence, not a result: the contract is "do not join before being ready to receive".

Consequence: the Sniper's listener goes from dependency to notification, so it can be added after construction. `SnipersTableModel` implements `SniperListener` and `SniperCollector`; `addSniper()` keeps a reference (the model-local `notToBeGCd`), adds the initial snapshot, and wires a `SwingThreadSniperListener`. The book notes as a favorable sign that this Swing DECORATOR now sits in the Swing part, not in the generic launcher.

The table model still combines two roles: keeping the sniper register and displaying it. A `SniperPortfolio` is extracted to hold the list; it implements `SniperCollector` and notifies `PortfolioListener`s. `MainWindow` creates the model and registers it as a portfolio listener. `Main` reduces to two moves: build the window with the portfolio, and register `new SniperLauncher(auctionHouse, portfolio)` as user-request listener (p. 200). The portfolio holding the snipers, `notToBeGCd` disappears.

### 4.6 Chapter observations

- **Incremental architecture**: the resulting structure matches PORTS AND ADAPTERS. The core (`AuctionSniper`) depends on bridging code (`SnipersTableModel`) that drives technical code (`JTable`); the domain ignores infrastructure. `Main` is the exception, the entry point that ties everything together (p. 201).
- **The design was not laid down upfront**: it arrived "almost automatically by just following the code and taking care to keep it clean" (p. 201). It is a claim from experience, not a proof.
- **Three-point contact**: move only one point at a time, as in climbing, to stay within a few minutes of working code (p. 202). The metaphor is nice; it does not quantify anything.
- **Dynamic as much as static structure**: Steve got stuck extracting the portfolio, wondering whether `sniperAdded()` was called on the Swing thread, before remembering the event comes from a button click. Lesson: refactoring is a design activity, and sometimes you must draw an interaction diagram, not only class diagrams (p. 203).
- **The `notToBeGCd` compromise**: the retained solution depends on a side effect (the portfolio keeps the reference). The authors accept it: "We're relying on a side effect of the application to fix an issue in the XMPP code" (p. 203). The alternative — having `XMPPAuctionHouse` hold the `XMPPAuction`s with a lifecycle listener — is described but not decided: "There is no obvious choice here".

---

## 5. Chapter 18 — The details: the stop price (p. 205-213)

### 5.1 A "losing" state

The application is not deployable as it stands: nothing bounds bidding, which could cost very much. The "stop price" is the upper limit. Its introduction creates a new state: a Sniper can lose **before** closure. It could be marked LOST immediately, but users want to know the final price after withdrawing; the LOSING state is therefore distinct (p. 205). Once out at its stop price, the Sniper can no longer win: it waits for closure while accepting higher prices from others.

The state diagram of figure 9.3 is amended (figure 18.1), and the book insists: transition diagrams translate directly into tests, which makes it possible to show that all possibilities are covered (p. 212).

### 5.2 The end-to-end test

`sniperLosesAnAuctionWhenThePriceIsTooHigh()` sets a stop at 1100: price 1000 + 98, bid at 1098; then a price 1197 + 10 from a third party, the Sniper must display "Losing" with a last price of 1197 and a last bid of 1098; then 1207 + 10, still "Losing"; on closure, "Lost" with 1207 and 1098 (p. 206). The test therefore checks **two distinct things**: stop bidding, and keep tracking the price without changing the last bid.

Two methods are added to the tooling. `startBiddingWithStopPrice()` fills a second field and clicks; existing tests without a stop use `Integer.MAX_VALUE` as "no stop" (p. 207). `hasShownSniperIsLosing()` reuses the row check with the new state.

The failure is first the missing field: "contained 0 JTextField (with name 'stop price')" (p. 207). Once the field is added (a `JFormattedTextField` constrained to integers, plus labels), the failure becomes business-related: the diagnostic points to a cell of the expected row in Losing state (`component 1 text was "1197"`) — the Sniper kept bidding instead of withdrawing (p. 208). **The end-to-end test successively distinguishes an interface defect and a policy defect**, which is exactly the claimed slice-by-slice progression.

### 5.3 Circulating the stop: introducing `Item`

The obvious option is to add a `stopPrice` argument to `joinAuction()` and to the whole chain. The authors take another route, to make a design point: the interface builds a **description of the user's policy** — "bid on this item" become "bid up to this amount on this item" (p. 208). This structure deserves a type.

`Item` is introduced as a VALUE TYPE with immutable public fields (`identifier`, `stopPrice`), with `equals`, `hashCode`, `toString`. It is an example of "budding off" (p. 59): a provisional type naming a concept and offering a hook for following features (p. 209). `UserRequestListener.joinAuction(Item)` replaces the `String` signature.

The `MainWindow` integration test is adapted, and the book points out a revealing language change: the `buttonProbe` variable becomes `itemProbe`, because it no longer describes the interface structure but a collaboration between `MainWindow` and its neighbors (p. 209). `MainWindow` extracts `itemId()` and `stopPrice()` from the form and announces an `Item`.

`Item` then travels through `SniperLauncher`, `AuctionHouse`, and `AuctionSniper`; compilation errors guide propagation. The book notes the benefit: the code now shows where bidding decisions are made, without following a call chain to find which strings matter (p. 210).

### 5.4 Holding the Sniper

Unit tests cover the transitions of figure 18.1:

- do not bid and switch to LOSING if the next price exceeds the stop;
- same if the **first** price exceeds the stop;
- LOST on closure if in LOSING;
- stay LOSING once the stop is reached;
- do not bid and switch to LOSING if the price after a win exceeds the stop.

The first test shows the assertion mechanics: `allowingSniperBidding()` puts the Sniper in the "bidding" state (infrastructure), then the expectation bears on the LOSING snapshot. The book insists on this distinction between setup and assertion: "the only way for the tests to remain meaningful" (p. 210).

The implementation adds a condition: `item.allowsBid(bid)` where `bid = price + increment`, otherwise `snapshot.losing(price)`. `losing()` keeps `lastBid`, which explains why the last bid remains 1098 while the price rises to 1207. `allowsBid()` is `bid <= stopPrice` (p. 211).

### 5.5 Chapter observations

- **Incremental interface**: the answer to "should we have anticipated?" is "it depends, but you have more flexibility than you might think" (p. 212). For a simple application, a more thorough initial interface design would be reasonable; the example mainly wants to show that you can respond to change if tests and code remain supple.
- **Other modeling techniques remain useful**: TDD does not replace state diagrams; it relies on them. The diagram serves as a coverage support, not an end in itself (p. 212).
- **Domain types are worth more than strings**: quote from Perlis — "The string is a stark data structure and everywhere it is passed there is much duplication of process" (p. 213). The authors regret not having created `Item` earlier, probably when extracting `UserRequestListener`. They would then have indexed the table by an `Item`, not an identifier, which would have opened the possibility of several policies for the same item (p. 213).

---

## 6. Chapter 19 — Handling failure (p. 215-226)

### 6.1 An explicit policy

The product assumes the auction service can fail or send malformed messages. The policy is stated before any code: an incomprehensible message marks **that** auction as Failed, ignores subsequent updates, and is never recovered. Since the service is an aggregator, the failure of one auction does not compromise the others (p. 215). In practice: reset price and bid to zero, display "Failed", and log the event.

The footnote is honest: a site that regularly garbles its messages would not survive, and no serious bidder would accept leaving their bid hanging; "perhaps you can let us get away with this one" (p. 215, n. 1). It is an accepted simplification choice.

### 6.2 The test, and the art of proving nothing happens

The test `sniperReportsInvalidAuctionMessageAndStopsRespondingToEvents()` engages two auctions, makes it bid on the first, sends an invalid message, checks the Failed display, then sends a valid price on the first and checks that nothing changes. So that the last check does not pass on a stale state, a helper `waitForAnotherAuctionEvent()` provokes an event **on the second auction** and waits for it to propagate (p. 216).

It is the chapter's subtlest method point: **testing an absence requires a synchronization point**. Without the witness event, the final assertion could pass because the system has not yet processed the price, not because it ignored it. The book refers to chapter 27 for asynchrony.

### 6.3 Detecting

The test first fails on a row showing 500 instead of 0, and the error reveals there are two rows (the second for the other auction): "in row 0: component 1 text was '500' / in row 1: component 0 text was 'item-65432'" (p. 217). The diagnostic localizes both the symptom (price not reset to zero) and the context (multi-row table).

Detection belongs to the translator. Smack **swallows** exceptions thrown by `MessageHandler`s: the handler must therefore catch everything. A test with a message "a bad message" throws an `ArrayIndexOutOfBoundsException`; the fix extracts the body of `processMessage()` into `translate()` and wraps it in a `try/catch (Exception)`. The book justifies the coarseness of the catch: "we either parse the message or we don't" (p. 218).

A second failure mode is handled: a well-formed but incomplete message. `get(name)` throws a `MissingValueException` when a field is missing; tests cover the absence of event type or price. A new method `auctionFailed()` is added to `AuctionEventListener`, which breaks the Sniper's compilation and forces a temporary empty implementation.

### 6.4 Displaying

`AuctionSniper.auctionFailed()` moves the snapshot to `failed()`, which resets price and bid to zero and sets state FAILED. Unit tests check the transition from each state (at least "bidding"), with two helpers: `ignoringAuction()` to let calls through without asserting them, and `expectSniperToFailWhenItIs(state)` to describe the expected result, including the prior state (p. 218). Display works, but the end-to-end test still fails: the Sniper keeps receiving events.

### 6.5 Disconnecting

Disconnection consists in removing the translator from the chat's set of `MessageListener`s. The operation is safe while processing a message, because `Chat` stores its listeners in a "copy on write" collection (p. 219).

One option is set aside: doing it in `processMessage()`, which receives the chat as argument. Two doubts disqualify it. It would force mocking a concrete class (`Chat`), hence defining a relationship with an implementation rather than a role. And it would give the translator a second responsibility: deciding what to do on failure.

The retained option adds a disconnection listener alongside the translator, via the existing announcement infrastructure: `chatDisconnectorFor(translator)` returns an `AuctionEventListener` whose only `auctionFailed()` does something (remove the listener), the other methods being empty. The book concedes it is more complicated and longer than the alternative, but emphasizes single responsibility: system behavior comes from assembling simple objects. It quotes Gertrude Stein — "There is no there there" (p. 220) — to describe the sensation that behavior is always elsewhere, and accepts the discomfort.

### 6.6 Logging

The end-to-end test contained a `reportsInvalidMessage()` left pending. Completing it requires reading a log file. `AuctionLogDriver` reads the file with Commons IO and checks that it contains the message; `clearLog()` deletes the file and **resets the `LogManager`**, which the book calls cheating, since you are not supposed to share the address space with the application (p. 221). The test proves only one thing: the pieces fit and something reaches the log. The authors announce: a more precise content test will come.

On the production side, a role is invented: `XMPPFailureReporter.cannotTranslateMessage(auctionId, failedMessage, exception)`. The translator receives it via constructor and calls it **before** notifying listeners (p. 222). The single-responsibility principle forbids the translator from deciding how to report.

`LoggingXMPPFailureReporter` formats the message and calls `Logger.severe()`. Its test mocks the `Logger` class via `ClassImposteriser`, with an `@AfterClass` that resets logging (p. 223). The book justifies at length this breach of its own rule: what is tested is value rendering and severity level; the class is a thin shim over logging; the Java API is stable; introducing an additional indirection would be overkill. It specifies the limits: never for an internal class (an interface would be written), and if the reporter grew, a separate formatter would be extracted (p. 224).

Finally, `XMPPAuctionHouse` builds the reporter, a `FileHandler`, and a `SimpleFormatter`, and passes them to each `XMPPAuction`, hence to each translator. The log file name migrates there from the test driver, and an `XMPPAuctionException` groups package failures. The end-to-end test passes entirely (p. 225).

### 6.7 Chapter observations

- **"Inverse Salami"**: add the feature in thin but coherent slices — tests, just-enough code, restructuring, delivery — and let the compiler guide propagation in a statically typed language (p. 225-226).
- **Small methods to express intent**: `translatorFor()` avoids repeating a class name, `chatDisconnectorFor()` names a behavior that would otherwise be an opaque anonymous block. The goal is to make each level readable until you have to write a Java construct (p. 226).
- **Logging is also a feature**: define it in the terms of those who consume it, not in those of the current implementation. The book considers ad hoc logging a mixing of levels and a scattering of infrastructure (p. 226).

---

## 7. The common thread: what each test forces you to decide

The six chapters repeat the same loop, with different objects. The following table summarizes it; it is the reader's reconstruction, not a table from the book.

| Failing test | What it reveals | Splitting decision |
|---|---|---|
| label "Winning" expected | the Sniper does not distinguish the price's origin | VALUE TYPE `PriceSource`, decision in the translator |
| "Won" expected, "Lost" obtained | the Sniper has no memory | internal state, tested by notifications (`States`) |
| table absent | the interface no longer fits in a label | `SnipersTableModel` + state VALUE TYPE |
| wrong columns | state does not travel to the model | single snapshot, single listener |
| two rows expected, one only | the model is single-row | collection, identity by `isForSameItemAs` |
| input field absent | adding an item is outside the UI | `UserRequestListener`, Swing integration test |
| loss not displayed | no stop policy | `Item`, LOSING state, `allowsBid` |
| price not reset to zero | failure is not a domain state | FAILED, `auctionFailed()` |
| events still received | failure has no technical consequence | disconnection by dedicated listener |
| log file absent | failure is not actionable | role `XMPPFailureReporter` |

Three regularities deserve to be named, because they constitute this part's central lesson.

**1. The test chooses the level of the split.** An end-to-end test that fails late does not say where to cut; it says a seam is missing. Unit tests fix an object's contract and make responsibility visible. Between the two, the integration test (`MainWindowTest`, `XMPPAuctionTest`, `SniperLauncherTest`) covers areas where a unit test would be wrong because of threading or a library. The book does not rank these levels into a pyramid; it uses them according to what they can prove.

**2. Difficulty in writing the test is a design signal.** The most explicit case is chapter 16's admission: when "setup and assertions kept drifting apart", it was because behavior was attributed to the wrong object (p. 189). Similarly, the impossibility of testing `MainWindow` without waiting for the Swing thread produced an integration test, then a role (`UserRequestListener`) that made the collaboration testable.

**3. A right name is a design decision.** `SniperState` → `SniperSnapshot` + `SniperState`, `buttonProbe` → `itemProbe`, `SniperStateDisplayer` → `SwingThreadSniperListener`, and the anonymous implementation of `UserRequestListener` → `SniperLauncher`, then `SniperCollector` and `SniperPortfolio`. Each rename accompanies a separation of responsibilities; the book refuses to treat renaming as an admission of failure (p. 172).

---

## What the book asserts without proving

This section does not challenge the approach; it distinguishes what is **argued through the example** from what is **asserted by authority of experience**.

1. **The cost of incremental reworking.** "In 'elapsed time,' this refactoring didn't take much longer than the time you spent reading it" (p. 202). No measurement, no comparison with a more complete initial design, no count of back-and-forth. The claim is plausible and consistent with the example, but it is not supported.

2. **The absence of a serious alternative.** The book guards itself: "Examples in books […] tend to read as if there was an inevitability about the solution" (p. 173), and it cites a variant not retained (an `AuctionSniper` that would not know whether it won). The "20/20 Hindsight" (p. 160) and "TDD Confidential" (p. 189) sidebars show that the published chronology is reconstructed and pruned of dead ends. The final structure is therefore not demonstrated necessary; it is demonstrated **reachable** through these steps.

3. **Catching all exceptions.** The book draws a clear distinction between environment failure and programming error, and has a `Defect` for the second (p. 165). Then it catches `Exception` in the translator on the grounds that "we either parse the message or we don't" (p. 218). Yet a `NullPointerException` due to an internal bug would then be converted into a "Failed auction" and the auction silently abandoned, with no test distinguishing the two cases. The policy is consistent with the robustness objective, but it contradicts the convention set three chapters earlier; the book does not discuss this conflict.

4. **The robustness of `ordinal()` mapping.** `STATUS_TEXT` is an array indexed by the ordinal of `SniperState` (p. 166). Reordering the enum, or inserting a value in the middle, silently shifts all labels. The test `setsUpColumnHeadings` checks the column → name mapping, not state → text. The book presents the enum as progress over integers, but indexing by ordinal reintroduces the fragility it sought to avoid; this point is not raised.

5. **Item identity.** `isForSameItemAs()` compares identifiers (p. 181), whereas chapter 18 regrets not indexing the table by an `Item` and mentions "trying multiple policies in a single auction" (p. 213). In other words, the retained identity is provisional, and two auctions on the same item are not distinguishable in the table. The book suggests this without addressing it.

6. **The `notToBeGCd` fix.** It relies on the portfolio keeping the snipers; the book acknowledges that if that is no longer the case, "we will get transient failures that are hard to track down" (p. 203). It is a fix by side effect, accepted, and the alternative (lifecycle in the XMPP layer) is left open without a selection criterion.

7. **The proof provided by the log.** The end-to-end test checks that an entry contains the message (p. 221). It proves neither the complete format, nor severity, nor rotation, nor durability. The reporter's unit test mocks `Logger`, so it checks the call, not the write. The book admits it; the chain "logging requirement → proof" remains unclosed.

8. **The "only mock what you own" rule has declared exceptions, but no criterion.** The book breaks it twice: for `TableModelListener` (p. 157), on the grounds that Swing's design lends itself to it, then for `Logger` (p. 223-224), on the grounds that it is a thin, stable shim. Each justification is local and convincing; none says when the exception stops being acceptable. A reader cannot deduce a rule from it, only observe two judgments.

9. **The Swing thread.** The book removes `safelyAddItemToModel()` relying on the fact that `UserRequestListener` is called on the Swing thread, while writing that this is "not obvious from the code" (p. 188). Steve's block in chapter 17 shows that this reasoning is fragile. No test checks the thread invariant; it is maintained by convention and review.

10. **The stop and increment granularity.** `allowsBid(bid)` rejects any proposal above the stop, where `bid = price + increment` (p. 211). The book does not discuss the case where a legal bid **below** the stop would exist while `price + increment` exceeds it. It may not be a defect (the increment may be an imposed minimum), but it is not analyzed.

11. **"Working" is not "finished".** The claim (p. 189) is a professional judgment, not an operational rule: no threshold is given for deciding when the `Main` debt must be paid, other than "soon", with no other criterion.

12. **The scope of the metaphors.** "Keyhole surgery", "three-point contact", "inverse salami" are useful images; they say nothing falsifiable about the risk of a given reworking.

---

## What an agent can conclude, and what it cannot

### What can reasonably be concluded

An agent reading these chapters can draw **conditional working rules**, each supported by a precise episode:

- **Descend from the end-to-end test toward the decision point.** The high-level test describes the expected behavior and serves as a compass; the unit test is written where the decision is made (translator, Sniper, table model). The order "accept → localize → unit → walk back up" is followed repeatedly, from chapter 14 to chapter 19.
- **Use empty implementations to keep compilation.** `sniperWinning()`, `auctionFailed()`, `addUserRequestListener()`, `addSniper()`: the empty step is temporary scaffolding, not an end.
- **Treat boredom and repetition as signals.** The duplication of two transmission mechanisms (method + object) was detected because the remaining cases were tedious to write; it is a criterion accessible without rare intuition.
- **Separate setup from assertion.** jMock's `allowing`s, dedicated matchers, named helpers: the test must say what it proves, and only that.
- **Test state through notifications.** Behavior depending on state can be checked without exposing the implementation; the book gives the recipe (`States`) and claims its robustness to change.
- **Create an intermediate test level when the unit test is impossible or misleading.** Swing threading, concrete libraries, files: the integration test is justified by what it **can** observe, not by a preference.
- **Make failures visible and testable.** A test failing with `got: null` is a recurring cost; `hasProperty("body", …)` is a tooling improvement, not a cosmetic detail.
- **Prove an absence with a synchronization point.** `waitForAnotherAuctionEvent()` is the concrete answer to the problem "how do you know nothing happened".
- **Give cross-cutting concerns a role.** logging (`XMPPFailureReporter`), thread (`SwingThreadSniperListener`), connection (`AuctionHouse`): each technical concern is isolated behind a named type.
- **Recognize an emergent architecture without decreeing it.** The result is described as PORTS AND ADAPTERS, but it is reached by successive extractions, not posited a priori.
- **Accept renaming.** Renames are correlated with responsibility discoveries; freezing them too early costs more than doing them.

An agent can also conclude, more cautiously, that **a test's quality is judged by its ability to localize a defect and to remain true after reworking**: the failure messages cited (parameter 2, component 1, row 0) are treated as first-class artifacts.

### What cannot be concluded

- **That this design is the right one, or the only one.** The book itself presents it as one solution among others (p. 173) and points out unexplored variants. An agent cannot deduce from this that `SniperPortfolio`, `SniperCollector`, and `SniperLauncher` must be reproduced in another context.
- **That the process is economical in general.** No measurement of time, defects, or maintenance cost. The example is small, single-team, and the published order is reconstructed.
- **That the tests shown are sufficient.** Several cases are left aside: the bidding ↔ winning transitions and back (p. 148), rendering details such as borders and alignment (p. 171), a more precise test of log content (p. 221). No coverage is quantified.
- **That the failure policy is acceptable in production.** The book says so itself: no recovery, no retry, no notification to the user beyond one line. The footnote doubts it.
- **That `catch (Exception)` is good practice.** It is a local decision tied to Smack swallowing exceptions; it is not transposable without checking the host library's behavior.
- **That the final code is readable in this digest.** Listings are not reproduced; elements such as the complete `Auction` interface, the exact WindowLicker API, or the final structure of `Main` are known only in fragments. Any detailed reconstruction would be an invention.
- **That the chapter order is the actual order of work.** "We don't write up everything that went into the development" (p. 189); dead ends and intermediate attempts are omitted.
- **That an agent can alone decide the relevant test level.** The book gives examples of choices, not a decision tree. The implicit rule — "the least costly test that proves the behavior" — is never formulated or tested.
- **That threading is mastered.** The invariant "listener called on the Swing thread" is neither tested nor materialized by a type; it is maintained by convention, and the book itself shows that one of the authors got it wrong.
