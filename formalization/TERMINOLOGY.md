# Terminology

| Term | Meaning |
|---|---|
| Map | Versioned facts describing a project surface. |
| Node | An addressable thing in a Map. |
| Edge | A declared relationship between nodes. |
| Role | An actor or context used for traversal and permission checks. |
| Capability | An action that may be invoked. |
| Journey | A test or steering path through a Map. |
| Step | One movement, action, assertion, or checkpoint in a Journey. |
| Trace | Evidence emitted by a Journey run. |
| Finding | A diagnosed issue or mismatch derived from a Trace. |
| Skin | A visual, CLI, CI, or integration interface over the model. |
| Drift | A mismatch between the Map and the system it describes. |

## Core sentence

**the map is the facts. the journey is the test / steer.**

## Operating modes

"Journey" carries two meanings (test / steer). The long-term model keeps four
operating modes explicit instead of letting one word absorb them all. Each mode
has a different failure cost: a wrong Observe misleads, a wrong Test blocks, a
wrong Simulate misplans, a wrong Steer mutates.

| Mode | Question it answers | Status (v0.1.0) |
|---|---|---|
| Observe | what does the existing system look like? | shipped: Traces, packages, `map_doctor`, `diff_traces`, coverage |
| Test | does the system behave as declared? | shipped declaratively: Journeys, absence proofs, matrix probes, adapter comparison |
| Simulate | what would a proposed change do? | partial: conditional edges + `diff_traces` compare revisions; before/after change modeling is open |
| Steer | can I explore or guide the system safely? | open: safe dry-run concept Journeys and live steering are roadmap work (Puppeteer mode) |

Today the engine is declarative: it verifies the model's own consistency and
records evidence. Observe and Test are real against a Map; Simulate is partial;
Steer is not implemented. A live adapter (`adapters/base.py`) is the boundary
where Test and Steer start touching a real system.
