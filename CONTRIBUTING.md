# Contributing

Thanks for looking at MindWave Project Map. The core is deliberately small and
strictly disciplined; this file tells you the rules that discipline runs on.

## Ground rules (non-negotiable)

1. **stdlib-only runtime.** No third-party imports in `tools/`, `adapters/`, or
   `viewer/` support code. Dev-only extras may go in a `requirements-dev.txt`
   discussion, never in the runtime.
2. **Never crash.** Malformed input must produce a structured error
   (`INVALID:` / `REFUSED:` prefix, non-zero exit) — never a traceback. This is
   pinned by the adversarial suite; a traceback in CI output is a bug.
3. **The five invariants hold on every PR** (see README). The suite pins each
   one; if your change touches one, the pin test tells you.
4. **Every behavioral fix lands with a regression test.** The repo's history is
   three adversarial audit rounds; each confirmed defect has a named pin test
   (`Round3Cases`, `test_h1_*`, …). Follow that pattern.
5. **Honest status in docs.** Shipped means shipped; open means open. Roadmap
   prose does not belong in tool output or in "what this proves" sections.

## Dev setup

Python >= 3.9. No install step:

```bash
python3 -m unittest discover -s tests -v
```

The suite covers: the 23-case audit acceptance set, three adversarial
round-regression sets, a 300-seed property fuzz ("validator accepts implies
runner never crashes"), overwrite guards, viewer conformance, and the findings
identity gate.

## CI: the findings identity gate

`.github/workflows/validate.yml` builds an inspection package for every
fixture and compares its `findings.json` against
`tests/baseline/findings-identity.txt` **by identity** — kind, category,
severity, confidence, status, message, mapId, journeyId, step — not by count.
Volatile fields (runId, content hashes, timestamps) are excluded.

- A **new** identity fails CI even if the total count is unchanged (the old
  count gate could hide a swapped critical finding).
- A **resolved** identity never blocks; the gate prints it as a notice.

If you consciously accept a new finding (for example an intentional advisory
like the brewery's `missing_edge`), regenerate that fixture's baseline and
explain the acceptance in the PR:

```bash
python3 tools/build_inspection_package.py \
  --map examples/brewery.map.json \
  --journeys examples/brewery.journeys.json \
  --output build/brewery-inspection
python3 tools/findings_gate.py --fixture brewery --package build/brewery-inspection --update
```

## Adding a fixture

1. `examples/<name>.map.json` + `<name>.journeys.json` (+ optional
   `<name>.variables.json`).
2. Wire it into `.github/workflows/validate.yml`: validate, doctor, run,
   package, and a `findings_gate.py --fixture <name>` line.
3. Generate the fixture's baseline with `--update` (see above).
4. Add it to the README fixture list.

## What the project is not (yet)

A live browser/API adapter does not exist; the default adapter consults the
Map itself, so adapter agreement is true by construction. Journey playback,
map upload, keyboard navigation, and the room/product viewport in the viewer
are open work (see `FUTURE_UPDATES.md` and the Operating modes table in
`formalization/TERMINOLOGY.md`). Claims that the tool tests a real running
application would be false today — help us make them true instead.
