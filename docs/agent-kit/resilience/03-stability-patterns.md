# The eight stability patterns

This file covers chapter 5 (p. 110-144). Each pattern answers one or more antipatterns from chapter 4.

> Don't make the mistake of assuming that a system that includes more of these patterns is superior to one with less of them. (p. 110)

## 5.1 `Use Timeouts`

> The timeout is a simple mechanism allowing you to stop waiting for an answer once you think it will not come. (p. 111)

"Hope is not a design method" (p. 111). Networks are fallible, and a client library that hides the socket also hides the way to set a timeout (p. 111).

### Where to set them

- every outbound call: HTTP, database, queue, service (p. 111);
- **every resource pool that blocks a thread** — without a timeout, the thread may never come back (p. 112);
- every concurrent wait: `wait`, `poll`, `offer`, `tryLock` with a delay (p. 112).

### Retry?

An **immediate** retry almost always hits the same problem and lengthens the user's wait (p. 113).

> If you cannot complete an operation because of some timeout, it is better for you to return a result. (p. 113)

The right reflex is to **enqueue and retry later** — the store-and-forward model (p. 113). Latency target for a site: under 250 ms (p. 113).

## 5.2 `Circuit Breaker`

> When there's a difficulty with Integration Points, stop calling it! (p. 117)

Three states (p. 115-116):

| State | Behavior |
|---|---|
| **closed** | calls go through; failures are counted |
| **open** | calls fail immediately, without attempting |
| **half-open** | one trial call goes through; success → closed, failure → open |

Details that matter:

- raise a **distinct exception** when the circuit is open, so that the caller handles it differently (p. 116);
- track failure types separately — a timeout does not have the same threshold as a connection refusal (p. 117);
- decide **with the stakeholders** what degradation is acceptable: accepting an order without checking stock? without checking the card? (p. 117);
- expose the state, log it, track it over time; the **frequency of state transitions** is an early warning indicator (p. 117);
- provide a way to force opening or reset for operations (p. 117).

## 5.3 `Bulkheads`

> The Bulkheads pattern partitions capacity to preserve partial functionality when bad things happen. (p. 122)

Compartmentalizing prevents one failure from sinking the whole ship (p. 119).

| Granularity | Example |
|---|---|
| server farms | servers dedicated to passenger check-in (p. 119) |
| pools per client | a shared service partitioned into two pools (p. 120) |
| CPU | binding a process to a core (p. 122) |
| threads | reserving a pool for administration requests (p. 122) |

### The price

Partitioning costs capacity: each compartment needs its own reserve, whereas a single pool can rely on pooling (p. 121). Virtualization recovers some of that efficiency by reallocating virtual machines (p. 121).

In a service architecture, a shared service is a single point of failure for the whole company: that is where bulkheads matter most (p. 123).

## 5.4 `Steady State`

> For every mechanism that accumulates a resource, some other mechanism must recycle that resource. (p. 124)

A system must be able to run indefinitely without intervention (p. 124). Yet everything that accumulates eventually overflows: log files, database rows, cache entries (p. 124).

### The two classic accumulations

| Resource | Symptom | Treatment |
|---|---|---|
| data | I/O and latency rising under constant load (p. 125) | purge, planned from the first release (p. 125) |
| log files | full file system, cascading write errors (p. 126-127) | size-based rotation, archiving outside production (p. 127) |

Purging is thankless work: integrity constraints, holes in collections, applications that assume continuous data. That is precisely why it gets postponed — and why it eventually blows up (p. 125).

## 5.5 `Fail Fast`

> If the system can determine in advance that it will fail at an operation, it's always better to fail fast. (p. 131)

Failing fast frees the caller, who can go do something else (p. 131).

### How

- check resource availability **at the start** of the transaction: connections, circuit-breaker state, transaction (p. 131);
- validate parameters before reserving anything (p. 133);
- preallocate what may be missing later (p. 132).

The book's example: a rendering engine that produced a black image when a font was missing, sent to print. After the fix, it checks everything when the job arrives and rejects the order before consuming computation (p. 131-132).

### Distinguishing failures

A **system** failure (resource unavailable) is not reported like an **application** failure (invalid parameter). Otherwise, a user who enters bad data three times can trip an upstream circuit breaker (p. 132).

## 5.6 `Handshaking`

> Handshaking between client and server permits demand throttling to serviceable levels. (p. 135)

The server must be able to **refuse work** instead of suffering the entire demand (p. 134).

- HTTP lends itself poorly to handshaking; status 503 is the only approximation (p. 134);
- common solution: a **health probe** that the client queries, at the cost of an extra call (p. 134-135);
- with a load balancer, a saturated server can remove itself from the pool by answering with an error (p. 135).

Handshaking is especially useful when **unbalanced capacities** produce slow responses (p. 135). When the service does not know how to do it, the circuit breaker is the fallback (p. 135).

## 5.7 `Test Harness`

A test harness replaces the remote system, **on the peer side**, to provoke the failures that the integration environment cannot produce (p. 136-137).

> A good test harness should be devious. It should be as nasty and vicious as real-world systems will be. (p. 137)

Failures to simulate (p. 137): connection refused, queue that times out, SYN/ACK with no data, RESET, full window never emptied, open connection with no bytes, lost packets, acknowledgments never received, headers with no body, one byte every thirty seconds, HTML instead of XML, megabytes instead of kilobytes, authentication refused.

### Why not a mock?

A mock only produces what its interface allows. The test harness runs as a **real peer**, on a real network, and can therefore produce the protocol violations that a mock cannot express (p. 138).

## 5.8 `Decoupling Middleware`

A synchronous call forces the caller to wait: "Tightly coupled middleware amplifies shocks to the system" (p. 141). Messaging middleware decouples in space **and** in time, and therefore cannot produce cascading failure (p. 142).

| Model | Coupling | Cost |
|---|---|---|
| method call, RPC, HTTP | same time, same place | logical simplicity; amplifies failures (p. 141-142) |
| message queue, publish/subscribe | decoupled time and space | designing late responses, failure queues, callbacks (p. 142) |

The price is twofold: products are expensive, and changing middleware model requires rethinking the entire design (p. 143). It is an architectural decision, often made at the enterprise level even before the project — "decide at the last responsible moment", but it is almost irreversible (p. 143).

## The book's summary

> Failures are inevitable. Our systems, and those we depend on, will fail in ways large and small. Stability antipatterns amplify transient events. (p. 144)

A system that applies these patterns does not pass its functional tests any better: it goes down less, and above all it goes down **partially** instead of totally.
