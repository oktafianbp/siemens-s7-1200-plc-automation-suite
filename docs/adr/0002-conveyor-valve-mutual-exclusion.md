# ADR-0002: Conveyor (%Q0.0) & Fill Valve (%Q0.1) Mutual Exclusion Interlock (Retrospective ADR)

- **Status:** Accepted (Retrospective ADR, updated 2026-12-22)
- **Original Date:** 2025-11-20
- **Live Interactive Proof:** [PLC & Modbus Studio (/plc-studio/)](https://oktafianbp.github.io/plc-studio/)

## Context
On the automated bottle-filling machine (Siemens S7-1200 CPU 1214C), energizing the conveyor motor `%Q0.0` while the solenoid fill valve `%Q0.1` is open spills product and causes sensor mis-indexing.

## Decision
1. Program a hard mutual-exclusion Normally Closed contact (`NOT %Q0.1`) inline with Conveyor coil `%Q0.0` alongside indexing photo-eye `%I0.2`/`%I0.4` dwell timer (`TON = 5.0 s`).
2. Verify LAD/FBD/SCL behavior in TIA Portal S7-PLCSIM (recorded video proof) and complement it with a **Simulation** Python FSM property fuzzer (`0` overlap states across `10,000` simulated scan cycles; note: the 10,000-scan fuzzer runs in Python, separate from licensed Siemens S7-PLCSIM).

## Alternatives Rejected
- Pure open-loop fixed time sleep without mutual-exclusion coil gating (vulnerable to manual mode forcing or slow actuator response).

## Consequences
Zero concurrent energization (`%Q0.0 AND %Q0.1`) possible under software logic execution or I/O transition ordering.
