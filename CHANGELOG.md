# Changelog

## 0.1.0 — 2026-11-21

First tagged release. The declarative core, remediated and adversarially audited.

**Model and tools**

- Map / Journey / Trace / Finding / Variable Matrix formats with schemas in `spec/`.
- `validate_project_map.py` — schema + semantic gate, collect-all-errors, never crashes.
- `run_journeys.py` — provenance-stamped Traces, coverage, absence proofs, matrix probes, conditional edges.
- `build_inspection_package.py` — one portable 9-file package; viewer works standalone in package mode.
- `map_doctor.py`, `diff_traces.py`, `verify_variables.py`, `findings_gate.py`.

**Hardening history**

- Audit remediation phases 0–8 landed (overwrite guards, finding taxonomy, exact
  links, verified Variable Matrix, entry nodes, `edge.requires`, coverage,
  vocabulary override, adapter contract).
- Three adversarial audit rounds — 23, 9, and 7 confirmed defects — all fixed and
  pinned by named tests (viewer XSS, package-mode portability, crash-hardening,
  structured coverage parsing, no-op `expect` warnings).
- CI compares findings **by identity** (kind/category/severity/...), not by count:
  a swapped critical finding can no longer hide behind an unchanged total.

**Known gaps (documented, not hidden)**

- No live adapter: the default adapter consults the Map, so testing a real
  running application is the biggest open gap (adapter contract is the plug point).
- Viewer: room/product viewport is a placeholder; journey playback, map upload,
  keyboard navigation, and the 3D maze are open.
- Simulate and Steer operating modes are partial / open (see TERMINOLOGY.md).
