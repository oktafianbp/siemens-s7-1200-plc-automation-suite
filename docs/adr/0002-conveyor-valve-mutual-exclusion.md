# ADR-0002: Conveyor (%Q0.0) & Fill Valve (%Q0.1) Mutual Exclusion Interlock

- **Status:** Accepted
- **Date:** 2025-11-20
- **Live Interactive Proof:** [PLC & Modbus Studio (/plc-studio/)](https://oktafianbp.github.io/plc-studio/)

## Context
On the automated bottle-filling machine (Siemens S7-1200 CPU 1214C), energizing the conveyor motor `%Q0.0` while the solenoid fill valve `%Q0.1` is still open spills product and causes sensor mis-indexing.

## Decision
1. Program a hard mutual-exclusion Normally Closed contact (`NOT %Q0.1`) inline with Conveyor coil `%Q0.0` alongside indexing photo-eye `%I0.2`/`%I0.4` dwell timer (`TON = 5.0 s`).
2. Verify all 10 LAD/FBD/SCL modules in TIA Portal S7-PLCSIM and deterministic Python state-machine unit tests (`0` overlap states across `10,000` simulated scan cycles).

## Alternatives Rejected
- Pure open-loop fixed time sleep without mutual-exclusion coil gating (vulnerable to manual mode forcing or slow actuator response).

## Consequences
Zero concurrent energization (`%Q0.0 AND %Q0.1`) possible under software logic execution or I/O transition ordering.
