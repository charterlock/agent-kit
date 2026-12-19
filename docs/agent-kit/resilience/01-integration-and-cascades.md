# Integration points and cascading failures

This file covers antipatterns 4.1 to 4.4 (p. 44-80): `Integration Points`, `Chain Reactions`, `Cascading Failures`, `Users`.

## 4.1 `Integration Points`

> Integration points are the number-one killer of systems. (p. 46)

Every inbound or outbound flow is a risk: socket, process, pipe, remote call, **and even a database call**. Anything can block (p. 46).

### Two speeds of failure

| Failure | Effect |
|---|---|
| **fast** — connection refused | exception in a few milliseconds; the code often handles it |
| **slow** — ACK lost, queue saturated | the thread stays blocked **for minutes**, or even indefinitely (p. 49-50) |

"A slow response is a lot worse than no response" (p. 50): a blocked thread no longer processes anything, and if all threads block, the server is down in practice.

### The abstraction trap

A "connection" is an abstraction: only packets travel. When the failure does not obey the protocol, diagnosis must drop down a level — packet capture, traces, listen backlog (p. 48-51).

### The firewall case

Firewalls drop idle connections; TCP does not notify the endpoints. Result: a connection pool keeps dead sockets and blocks on first use after a period of inactivity (p. 53-58).

### What to remember

- every integration point will eventually fail, in one way or another (p. 59);
- failures often arrive as a protocol violation, slowness, or a block, not as a clean error (p. 59);
- diagnosis sometimes requires breaking the abstraction (p. 59).

## 4.2 `Chain Reactions`

A chain reaction arises when the death of one server shifts its load onto the others, which become more likely to fall in turn (p. 61-62).

The most frequent cause: **a memory leak**. The leaking server slows down, falls, and accelerates the leak in the survivors (p. 62).

The remedy is structural: do not let a node absorb another's load without limit, and monitor leaks.

## 4.3 `Cascading Failures`

> A cascading failure occurs when cracks jump from one system or layer to another, usually because of insufficiently paranoid integration points. (p. 66)

Two mechanisms:

- **exhausted resource pool**: outbound calls do not return, the threads holding the connections block, all the others wait for a connection (p. 66);
- **the overly aggressive caller**: it retries on an error it believes to be transient and hammers a system already in trouble, until it consumes all its CPU in calls and logs (p. 67).

Defenses: `Timeouts` and `Circuit Breaker` (p. 67). A healthy resource pool **always bounds a thread's waiting time** (p. 66).

## 4.4 `Users`

Users are not a direct risk; they are the factor that triggers cracks elsewhere (p. 68).

### Three pressures

| Pressure | Effect |
|---|---|
| **traffic** | each user consumes memory, notably through their session (p. 68-69) |
| **expensive users** | a purchase journey touches several integration points; more conversion = more downstream load (p. 71-72) |
| **unwanted users** | misconfigured proxies, site scrapers, denial-of-service attacks (p. 72-75) |

### Sessions

A session survives the last request for the entire expiration delay. Any object put in it occupies memory that could serve another (p. 69).

The book recommends **keeping as little as possible in session**: no paginated search results, for example. And if a costly object must stay there, wrap it in a weak (*soft*) reference that the garbage collector can free under pressure (p. 70-71).

### Attacks of self-denial

A repeated deep request **without a session cookie** creates a session on every call. A few hundred thousand requests suffice to saturate memory, then database locks (p. 73-74).

### Expensive users: what to do

There is no simple defense, and they must not be dismissed: they are often the ones who pay. The answer is to **test aggressively**: double or triple the proportion of the most expensive transactions in load tests (p. 72).

### What to remember

- minimize session memory (p. 79);
- users do unpredictable things: the variety of tests matters more than their nominal scenario (p. 80).
