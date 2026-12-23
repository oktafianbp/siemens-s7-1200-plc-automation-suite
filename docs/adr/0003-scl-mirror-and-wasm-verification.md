# ADR-0003: Shared TIA Portal SCL Mirror & Deterministic Python WASM Verification (Retrospective ADR)

- **Status:** Accepted (Retrospective ADR, updated 2026-12-22)
- **Original Date:** 2026-12-06
- **Live Interactive Proof:** [PLC WASM Lab 06](https://oktafianbp.github.io/labs/06-plc-s7-1200-scan-interlock/wasm/)

## Context
Reviewers and automation engineers inspecting PLC repositories on GitHub or Linux CI hosts cannot compile proprietary `.ap18` / `.zap18` TIA Portal project archives without a licensed Siemens TIA Portal installation.

## Decision
1. Export human-auditable IEC 61131-3 Structured Control Language (`plc_scl/`) mirrors alongside Ladder/FBD captures and I/O CSV tag tables (`tags/s7_1200_io_tag_table.csv`).
2. Mirror scan-cycle boolean evaluation in automated Python unittest harnesses + a **Simulation** 10,000-scan Python FSM fuzzer (explicitly distinguished from licensed TIA Portal S7-PLCSIM) and interactive Pyodide WASM Lab 06.

## Alternatives Rejected
- Publishing opaque proprietary ZIP archives with no readable logic or executable test proof.

## Consequences
Any reviewer can inspect SCL logic directly on GitHub and run CI invariant verification without requiring a local TIA Portal license.
