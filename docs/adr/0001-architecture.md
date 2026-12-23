# ADR-0001: Fail-Safe NC Emergency Stop Priority and Scan-Verified SCL Mirrors (Retrospective ADR)

- **Status:** Accepted (Retrospective ADR, updated 2026-12-22)
- **Owner:** Oktafian Bayu Prakosa, S.T.

## Context & Decision

Wire E-Stop on normally-closed `I0.1` forcing immediate drop of all actuator coils, and pair TIA Portal LAD/FBD blocks with vendor-neutral IEC 61131-3 SCL mirrors and deterministic Python scan-cycle tests.

## Consequences

Safety interlock invariants can be regression-tested automatically in CI via Python simulation while full TIA Portal compilation remains validated in licensed Siemens tooling.
