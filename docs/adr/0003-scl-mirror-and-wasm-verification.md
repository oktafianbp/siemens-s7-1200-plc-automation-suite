# ADR-0003: Shared TIA Portal SCL Mirror & Deterministic Python WASM Verification

- **Status:** Accepted
- **Date:** 2026-12-06
- **Live Interactive Proof:** [PLC WASM Lab 06](https://oktafianbp.github.io/labs/06-plc-s7-1200-scan-interlock/wasm/)

## Context
Recruiters and lead automation engineers reviewing PLC repositories on GitHub often cannot open proprietary `.ap18` / `.zap18` TIA Portal binaries immediately on browser or Linux hosts.

## Decision
1. Export human-auditable IEC 61131-3 Structured Control Language (`plc_scl/`) mirrors alongside Ladder/FBD project blocks.
2. Mirror exact scan-cycle boolean evaluation in automated Python pytest harnesses + an interactive Pyodide WASM notebook and browser Step-by-Step Ladder Debugger (`/plc-studio/`).

## Alternatives Rejected
- Publishing opaque proprietary ZIP archives with no readable logic or executable test proof.

## Consequences
Any reviewer can read the SCL code directly on GitHub or step through PLC scan cycles in any browser within 2 seconds.
