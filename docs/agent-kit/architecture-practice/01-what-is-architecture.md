# What an architecture is

Chapter 1 (p. 1-22).

## Definition

> The software architecture of a system is the set of structures needed to reason about the system. (p. 2)

The book sets aside definitions based on "important" or "early" decisions: many early decisions are not architectural, and some architectural decisions come late (p. 2). A **structure** is verifiable; a "major" decision is not.

### Five implications

| Implication | Consequence |
|---|---|
| an architecture is a set of structures | no single structure is "the architecture" (p. 2) |
| it is an abstraction | it deliberately omits internal details; only public interfaces count (p. 3) |
| architecture is design, but not all design is architecture | many decisions remain with developers (p. 3) |
| every system has an architecture | but it is not necessarily **known**: hence the importance of documentation (p. 3) |
| not all architectures are good | the definition is indifferent to quality; hence evaluation (p. 4) |

The behavior of elements is part of the architecture **to the extent that it helps reason** about the system (p. 4).

## The three categories of structures

> Architectural structures can be divided into three major categories. (p. 7)

| Category | Elements | Question it answers |
|---|---|---|
| **Component-and-connector (C&C)** | components (services, clients, servers, filters) and connectors (calls, pipes, messages) | how the system executes: major components, shared stores, replication, concurrency (p. 7) |
| **Module** | modules (classes, packages, layers) | how the code is divided: implementation units, work assignment (p. 7-8) |
| **Allocation** | software elements and environment elements | where the software executes and who develops it (p. 17) |

**C&C structures are the most visible, but the other two must not be forgotten** (p. 7). A HLD that shows only a deployment view, or only a decomposition, is incomplete.

### Useful structures and related qualities

| Structure | Type | Qualities |
|---|---|---|
| decomposition | module | modifiability |
| uses | module | subsets, extensibility |
| layers | module | portability, modifiability |
| classes | module | modifiability, extensibility |
| data model | module | modifiability, performance |
| services | C&C | interoperability, availability, modifiability |
| concurrency | C&C | performance |
| deployment | allocation | performance, security, energy, availability, deployability |
| work assignment | allocation | development efficiency |

From Table 1.1, p. 17.

## A good architecture

The criterion is not elegance: it is the ability to **satisfy the requirements that matter** and to **support change** (p. 19-21). An architecture that makes a likely change costly is bad, even if it is consistent.

## Software architecture, system architecture, enterprise architecture

| Level | Scope |
|---|---|
| **system** | hardware, software and humans; maps functions onto processors and networks (p. 4) |
| **software** | the structure of the software and its interactions (p. 5) |
| **enterprise** | processes, information flows, personnel, organizational units (p. 5) |

Software lives **within** a system and an enterprise that impose constraints on it. A HLD that ignores these constraints is incomplete (p. 5).

## What this chapter requires of a HLD

1. **Name the structures**, not merely draw boxes (p. 2).
2. **Cover at least one structure from each category** when relevant: decomposition, C&C, deployment (p. 7-17).
3. **State which question each structure answers**: a view without a question is decoration (p. 17).
4. **Accept the abstraction**: do not document the internal details of elements (p. 3).
