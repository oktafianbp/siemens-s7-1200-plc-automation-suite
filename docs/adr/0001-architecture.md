# ADR 0001: Fail-Safe NC Emergency Stop Priority and Scan-Verified SCL Mirrors

* **Status:** Accepted (2026-12-06)
* **Owner:** Oktafian Bayu Prakosa, S.T.

## Context & Decision

Wire E-Stop on normally-closed I0.1 forcing immediate drop of all actuator coils, and pair TIA Portal LAD/FBD blocks with vendor-neutral IEC 61131-3 SCL mirrors and Python scan tests.

## Consequences

Safety interlock invariants can be regression-tested automatically in CI without needing physical PLC hardware attached.
