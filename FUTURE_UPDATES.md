# Future Updates

> we are not guessing the finish line. we keep the updates visible, check them off when the work is real, and leave the unfinished parts named.

## Current release surface

- [x] Create the public `MindWave Project Map` repository.
- [x] Apply MindWave branding to the public foundation.
- [x] Formalize the core distinction: **Map = facts**.
- [x] Formalize the core distinction: **Journey = test / steer**.
- [x] Define **Trace = evidence**.
- [x] Define **Finding = issue / mismatch**.
- [x] Add the Map schema.
- [x] Add the Journey schema.
- [x] Add a generic example Map.
- [x] Add a real MindWaveMine Map.
- [x] Add real MindWaveMine Journeys.
- [x] Add the first headless Journey runner.
- [x] Generate and commit the first MindWaveMine Trace.
- [x] Add the branded landing-page generation prompt.
- [x] Add dependency-free Map and Journey validation.
- [x] Add formal Trace and Finding schema files.
- [x] Map Project Map against itself with high-level and tunnel-vision Journeys.
- [x] Record self-assessment observations and implementation boundaries.
- [x] Add linked `links.json` and `source-reference.md` to inspection packages.
- [x] Add a self-assessment Variable Matrix with Map-node, Journey-step, and source references.
- [x] Load the self-assessment Variable Matrix into the generic viewer and filter it by selected Map node.
- [x] Show linked source-file context for selected self-assessment variables.
- [x] Highlight selected Journey steps, related Variable Matrix rows, and generated pseudocode in the self viewer.

## Next build — make the model stronger

- [x] Validate every Map against `spec/map.schema.json` (vendored dependency-free validator).
- [x] Validate every Journey against `spec/journey.schema.json`.
- [x] Add clear validation errors with file path, record, and reason (collect-all-errors, never crashes).
- [x] Add a test command that runs validation and Journeys together.
- [x] Add a formal Trace schema (with run provenance: runId/timestamp/toolVersion/mapSha256/journeysSha256).
- [x] Add a formal Finding schema (rule-based taxonomy: category/severity/confidence).
- [x] Separate expected denials from unexpected failures in the output (expectations are opt-in; mismatches become findings with denial reasons).
- [x] Add Journey result summaries that a person can read quickly.
- [x] Add exit codes for CI use.

## MindWaveMine live adapter

- [ ] Inspect the actual frontend routes and navigation behavior.
- [ ] Inspect the FastAPI endpoint surface.
- [ ] Define the adapter boundary without copying MindWaveMine into this repo.
- [ ] Add a live health-check Journey against the running API.
- [ ] Add a live workspace-status Journey.
- [ ] Add a live concept-fabrication Journey in safe dry-run mode.
- [ ] Add a live ingestion Journey using a disposable fixture.
- [ ] Add a live reports Journey.
- [ ] Add a live handoff Journey without changing production data.
- [ ] Record live Traces separately from declarative Traces.
- [ ] Mark every live result with target URL, commit, and run time.

## Visualizer

The detailed visualizer route lives under `### Phase 5 — Generic graph visualizer` below. This summary stays aligned with the verified state:

- [x] Build a generic graph view from any Map file.
- [x] Render nodes and edges from Map data rather than hardcoded project names.
- [x] Show role-specific reachable paths.
- [x] Show allowed paths and denied paths with different visual states.
- [x] Load a Journey into the visualizer.
- [ ] Play a Journey step by step.
- [x] Show the Trace as a route through the Map.
- [x] Show Findings beside the affected node or edge.
- [ ] Add the MindWaveMine Map as the first built-in visualizer scene.
- [ ] Add a replaceable user Map upload or file-loading path.
- [ ] Add the 3D maze skin after the graph view is stable.

## CLI and developer use

- [ ] Add `project-map validate`.
- [ ] Add `project-map journey run`.
- [ ] Add `project-map trace inspect`.
- [ ] Add `project-map findings list`.
- [ ] Add `project-map map inspect`.
- [ ] Add a generated starter Map command.
- [ ] Add a generated starter Journey command.
- [ ] Document how to map a new project.
- [ ] Document how to write a Journey.
- [ ] Document how to write an adapter.

## Open-source launch surface

- [ ] Add contribution guidelines.
- [ ] Add a code of conduct.
- [ ] Add issue templates for Maps, Journeys, adapters, and visualizer findings.
- [ ] Add a changelog.
- [x] Add CI for schema validation and Journey execution (.github/workflows/validate.yml).
- [ ] Add a public demo command that works from a fresh clone.
- [ ] Add the landing page.
- [ ] Replace placeholder repository and documentation links.
- [ ] Publish the first tagged release.
- [ ] Write the first release notes in the project voice.

## Design rules to keep visible

- [ ] Keep the Map separate from the Journey.
- [ ] Keep the Journey separate from the Trace.
- [ ] Keep the Trace separate from the Finding.
- [ ] Do not let a visual skin become the source of truth.
- [ ] Do not copy private project code into the public core.
- [ ] Do not call a fixture a live integration.
- [ ] Do not call a passing Journey proof that the whole project is correct.
- [ ] Record what the test proves and what it does not prove.

## Check-off rule

Only mark an item `[x]` after the artifact exists and the result has been exercised or independently verified. If the work is drafted but not run, leave it unchecked and name the blocker below.

## Current blockers / decisions

- Live adapter target and safe execution mode still need to be defined.
- Visualizer implementation is partial; playback and live product modes remain open.
- The landing page is specified but not built.
- Session is paused after a verified handoff.

## Full route — from Map to Pac-Man Time Travel

This is the complete path from the current public foundation to the full change-impact system. The route stays ordered: facts first, then traversal, then evidence, then visual steering, then before/after simulation.

### Phase 1 — Make the contracts executable

- [x] Validate every Map against `spec/map.schema.json` (vendored dependency-free validator).
- [x] Validate every Journey against `spec/journey.schema.json`.
- [x] Add clear validation errors with file path, record, and reason (collect-all-errors, never crashes).
- [x] Add a formal `spec/trace.schema.json` (with run provenance + coverage).
- [x] Add a formal `spec/finding.schema.json` (with rule-based taxonomy).
- [ ] Add stable IDs to Map nodes, edges, roles, capabilities, Journeys, Traces, and Findings.
- [x] Add Map version and content-hash metadata to every Trace (mapSha256/journeysSha256/runId/timestamp/toolVersion).
- [ ] Add Journey version metadata to every Trace.
- [ ] Define the difference between `expected_denial`, `unexpected_denial`, `broken_edge`, `missing_capability`, and `security_regression`.
- [x] Add deterministic run IDs and timestamps so Traces can be compared.
- [x] Add a single test command for validation plus Journey execution (`unittest discover` + CI).
- [x] Add exit codes for CI use (0 pass / 1 findings / 2 invalid).

### Phase 2 — Build the headless engine

- [ ] Separate Map loading from Journey execution.
- [ ] Separate permission evaluation from traversal.
- [ ] Add a graph traversal service that supports directed and undirected edges.
- [ ] Add role switching as an explicit Journey step.
- [ ] Add state changes as explicit Journey steps.
- [x] Add assertions for node reachability (`assert_unreachable` steps).
- [ ] Add assertions for capability access.
- [ ] Add assertions for expected state.
- [ ] Add checkpoints that survive replay.
- [ ] Emit portable Trace JSON.
- [ ] Derive Findings from failed assertions and unexpected transitions.
- [ ] Add stable result summaries for people.
- [ ] Add replayable deterministic runs.

### Phase 3 — CLI and project onboarding

- [ ] Add `project-map validate`.
- [ ] Add `project-map map inspect`.
- [ ] Add `project-map journey run`.
- [ ] Add `project-map trace inspect`.
- [ ] Add `project-map findings list`.
- [ ] Add `project-map map stats`.
- [ ] Add a generated starter Map command.
- [ ] Add a generated starter Journey command.
- [ ] Add a project mapping guide.
- [ ] Add a Journey authoring guide.
- [ ] Add an adapter authoring guide.
- [ ] Add a fresh-clone demo command.
- [ ] Make the built-in MindWaveMine example run with one command.

### Phase 4 — MindWaveMine live adapter

- [ ] Inspect the actual frontend routes and navigation behavior.
- [ ] Inspect the FastAPI endpoint surface.
- [ ] Define the adapter boundary without copying project code into the core.
- [ ] Add a target configuration with URL, commit, and environment label.
- [ ] Add a live health-check Journey against the running API.
- [ ] Add a live workspace-status Journey.
- [ ] Add a live dashboard Journey.
- [ ] Add a live reports Journey.
- [ ] Add a reviewer read-only Journey.
- [ ] Add a concept-fabrication Journey in safe dry-run mode.
- [ ] Add an ingestion Journey using a disposable fixture.
- [ ] Add a handoff Journey without changing production data.
- [ ] Record live Traces separately from declarative Traces.
- [ ] Mark every live result with target URL, commit, run time, and safety mode.
- [ ] Add a live-vs-declared comparison report.

- [ ] Add click-linked selection context across Map, Variable Matrix, room/product view, pseudocode, source, Trace, and Findings.
- [ ] Make a clicked Variable Matrix row move the center viewport to the related room or product screen.
- [ ] Highlight related Map paths and pseudocode/source ranges on selection.
- [ ] Add room mode, product mode, code mode, Journey mode, and time-travel mode.
- [x] Add the linked inspection package export for users.
- [ ] Keep source references tied to a commit or snapshot.

### Phase 5 — Generic graph visualizer

- [x] Build a graph view from any Map file.
- [x] Render nodes and edges from Map data rather than hardcoded project names.
- [x] Show node type, state, and metadata.
- [x] Show role-specific reachable paths.
- [x] Show allowed paths and denied paths with different visual states.
- [x] Load a Journey into the visualizer.
- [ ] Play a Journey step by step.
- [x] Show the Trace as a route through the Map.
- [x] Show Findings beside the affected node or edge.
- [ ] Filter by role, node type, edge type, and Finding kind.
- [ ] Add keyboard navigation and accessible text output.
- [ ] Add the MindWaveMine Map as the first built-in visualizer scene.
- [ ] Add replaceable user Map loading.
- [ ] Add downloadable SVG and JSON output.

### Phase 6 — Pac-Man skin

- [ ] Define the Pac-Man avatar as a role-bound Journey actor.
- [ ] Map nodes to cells.
- [ ] Map edges to traversable paths.
- [ ] Map capabilities to pellets.
- [ ] Map denied capabilities to visible grey pellets.
- [ ] Map permission boundaries to walls or gates.
- [ ] Map Findings to visible warnings.
- [ ] Add turn-based movement.
- [ ] Add role switching.
- [ ] Add allowed and denied movement feedback.
- [ ] Add action execution from the HUD.
- [ ] Add audit events for every move, denial, action, and checkpoint.
- [ ] Add Journey playback inside the maze.
- [ ] Add Trace replay inside the maze.
- [ ] Keep the Map as the source of truth beneath the skin.

### Phase 7 — Ghost mode

- [ ] Support multiple actors on the same Map.
- [ ] Assign each actor a role and Journey.
- [ ] Render simultaneous paths.
- [ ] Detect shared-node collisions.
- [ ] Detect shared-capability collisions.
- [ ] Detect role overlap and bottlenecks.
- [ ] Detect pages reachable by nobody.
- [ ] Detect actions available to nobody.
- [ ] Produce multi-role Trace output.
- [ ] Produce findings for conflicts, bottlenecks, and orphaned surfaces.
- [ ] Add synchronized playback.
- [ ] Add comparison by role.

### Phase 8 — Map health and audit intelligence

- [ ] Calculate orphan rate.
- [ ] Calculate dead-end rate.
- [ ] Calculate permission denial rate.
- [ ] Calculate forbidden attempt rate.
- [ ] Calculate dead capability rate.
- [ ] Calculate onboarding drop-off concentration.
- [ ] Calculate bridge rate between Map versions.
- [ ] Calculate growth rate between Map versions.
- [ ] Classify orphan patterns as scattered, clustered, or layered.
- [ ] Generate a human-readable audit report.
- [ ] Export JSON findings.
- [ ] Export a visual report.
- [ ] Keep every metric linked to its source Trace.

### Phase 9 — Change proposals

- [ ] Define a declarative change proposal format.
- [ ] Support `addNode`.
- [ ] Support `removeNode`.
- [ ] Support `renameNode`.
- [ ] Support `addEdge`.
- [ ] Support `removeEdge`.
- [ ] Support `addPermission`.
- [ ] Support `removePermission`.
- [ ] Support `addCapability`.
- [ ] Support `removeCapability`.
- [ ] Validate proposals before applying them.
- [ ] Reject partial application when one mutation is invalid.
- [ ] Keep the original Map unchanged while staging.
- [ ] Record proposal author, reason, and source Finding.

### Phase 10 — Pac-Man time travel: before and after

- [ ] Snapshot the current Map as state A.
- [ ] Apply a change proposal to an in-memory Map clone as state B.
- [ ] Run the same Journeys against state A.
- [ ] Run the same Journeys against state B.
- [ ] Compare reachable surfaces by role.
- [ ] Compare allowed capabilities by role.
- [ ] Compare edges and node relationships.
- [ ] Compare Trace events.
- [ ] Compare Findings.
- [ ] Identify newly reachable nodes.
- [ ] Identify newly unreachable nodes.
- [ ] Identify permissions gained.
- [ ] Identify permissions lost.
- [ ] Identify Findings resolved.
- [ ] Identify Findings introduced.
- [ ] Identify new dead ends and orphan zones.
- [ ] Render the before/after route in the visualizer.
- [ ] Add a time slider or state selector for A and B.
- [ ] Add a delta overlay showing what changed.
- [ ] Classify every delta as improvement, regression, or neutral.
- [ ] Hard-block critical security regressions.
- [ ] Soft-block notable regressions for human review.
- [ ] Allow clean improvements to proceed to approval.

### Phase 11 — Puppeteer mode: steer before changing reality

- [ ] Add a proposed-change workspace.
- [ ] Let an operator stage multiple alternative proposals.
- [ ] Run all candidate proposals against the same baseline.
- [ ] Rank proposals by Findings resolved and regressions introduced.
- [ ] Show the blast radius before merge.
- [ ] Generate a change-impact report.
- [ ] Require explicit human approval before promotion.
- [ ] Apply only approved changes to the canonical Map.
- [ ] Re-run the complete Journey suite after promotion.
- [ ] Store the before Map, proposal, after Map, Traces, and decision together.
- [ ] Add rollback to the previous Map version.
- [ ] Keep a full decision ledger.

### Phase 12 — Open-source launch maturity

- [ ] Add contribution guidelines.
- [ ] Add a code of conduct.
- [ ] Add issue templates for Maps, Journeys, adapters, visualizer findings, and change proposals.
- [ ] Add a changelog.
- [x] Add CI for schemas, runner tests, examples, and viewer conformance.
- [ ] Add security reporting guidance.
- [ ] Add reproducible demo instructions.
- [ ] Add a live public demo using the MindWaveMine Map.
- [ ] Build the landing page.
- [ ] Replace placeholder repository and documentation links.
- [ ] Publish the first tagged release.
- [ ] Write release notes in the project voice.
- [ ] Document the full Pac-Man time-travel workflow.

## Full completion condition

The full route is not complete because the maze looks good. It is complete when a user can:

1. declare a Map of real project facts;
2. define a Journey as a test or steering path;
3. run it and receive a Trace;
4. inspect Findings tied to that Trace;
5. propose a change without touching the canonical Map;
6. run Pac-Man through the before state;
7. run Pac-Man through the proposed after state;
8. see the exact delta;
9. detect security regressions before merge;
10. approve, promote, or reject the change;
11. replay the entire decision later.

That is **Pac-Man time travel**: the project can see what a change does before the change becomes reality.

## Update log

- 2026-11-06 — Expanded the ledger from the immediate backlog to the full Map → Journey → Trace → Findings → Pac-Man time-travel route.
- 2026-11-07 — Paused after verified linked source/pseudocode inspection and created `HANDOFF.md`.
- 2026-11-06 — Created the public update ledger after the first real MindWaveMine Map, Journeys, runner, and Trace landed.

## Remediation landing (2026-11-20)

- [x] Unified validation gate: runner and builder refuse un-validated documents.
- [x] Overwrite guard: outputs can never clobber inputs; atomic writes everywhere.
- [x] Trace provenance: runId, timestamp, toolVersion, Map/Journey SHA-256 in every Trace and Finding.
- [x] Rule-based Finding taxonomy (category/severity/confidence; hardcoded severity removed).
- [x] Exact `links.json` from structured trace nodes; Map-derived flowchart and pseudocode.
- [x] Variable Matrix verified reference-by-reference; stale lines regenerate as findings.
- [x] 23-case adversarial acceptance suite + 300-seed property fuzz + overwrite-guard tests + viewer conformance tests.
- [x] GitHub Actions CI validating every push (fixtures, doctor, runs, packages, suite, findings-vs-baseline gate).
- [x] `map_doctor.py` structural health checks.
- [x] Entry nodes and per-role start sets enforced.
- [x] `edge.requires` enforced against `roleCapabilities` — capabilities are real.
- [x] Coverage metrics: what the Journeys did and did not test (`coverage.json`).
- [x] Map-level action vocabulary (invariant 5) proven by the non-CRUD brewery fixture.
- [x] `assert_unreachable` proofs of absence.
- [x] Adapter contract (`adapters/`) with Map-comparison and invariant-2 byte-pin.
- [x] Data-driven matrix Journeys (expansion is Journeys-only).
- [x] Differential traces (`tools/diff_traces.py`).
- [x] Conditional edges (`when.state`) with trace-resident state.
- [x] Viewer reads runner-derived `links.json`/`findings.json` in package mode (invariant 4 conformance test).

## Round-3 adversarial check (2026-11-21) — done

- [x] Viewer escapes every dynamic HTML field (journey titles, trace details, findings messages, variables cards); index-based click handlers.
- [x] Viewer package mode reads the package's own map/journeys/trace first (../examples is the fallback); mode banner.
- [x] Builder schema-gates --variables (structured INVALID, exit 2) and never tracebacks.
- [x] map_doctor never crashes (malformed variables, minimal/list maps via --no-validate).
- [x] Runner refuses --trace pointing at a directory (TRACE REFUSED, exit 2).
- [x] Coverage uses structured event action/actual fields (whitespace vocabulary actions counted correctly).
- [x] Validator warns on 'expect' for step types that never enforce it.
- [x] CI findings-gate is per-fixture (brewery's intentional missing_edge advisory is the baseline).

## Round 4 — founder critique + adoption (2026-11-21) — done

- [x] Findings gate compares by IDENTITY (kind/category/severity/confidence/status/message/mapId/journeyId/step), not count — a swapped critical finding now fails CI; resolved findings never block (`tools/findings_gate.py`, identity baseline, 10 pins).
- [x] Observe / Test / Simulate / Steer defined as explicit operating modes with honest status (TERMINOLOGY.md).
- [x] README Quick start: clone → validate → package → viewer → suite, plus a reading order for new developers.
- [x] CONTRIBUTING.md (ground rules, identity-gate policy, fixture recipe, "what the project is not yet").
- [x] CHANGELOG.md; repository tagged **v0.1.0**.
- [ ] Live adapter (Test/Steer against a real running system) — still THE functional gap; unchanged this round.
- [ ] Viewer playback, map upload, keyboard navigation, 3D maze, room/product viewport — still open, roadmap.
- [ ] Source scanner to auto-generate Variable Matrix relationships — open, becomes urgent as projects grow.
