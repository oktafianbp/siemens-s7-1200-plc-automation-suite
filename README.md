# Siemens SIMATIC S7-1200 PLC Industrial Automation Suite

Industrial programmable logic controller (PLC) engineering suite authored in **Siemens TIA Portal** using **Ladder Logic (LAD)** and **Function Block Diagram (FBD)**. The flagship architecture implements an automated high-speed bottle-filling and conveyor packaging line alongside 10 modular discrete industrial control blocks.

## Engineering Scope

Modern discrete manufacturing plants require deterministic cycle sequencing, hardware emergency-stop interlocks, and repeatable fault-recovery logic. This repository consolidates reusable IEC 61131-3 compliant control modules built and verified on the **Siemens SIMATIC S7-1200** platform.

## Flagship Control Architecture: Automated Bottle-Filling Line

| Subsystem | Control Logic Implementation | Industrial Safety & Interlocks |
| :--- | :--- | :--- |
| **Conveyor Drive & Indexing** | Start/Stop latch with photoelectric bottle presence detection (`I0.x`) | Hardwired E-Stop NC interlock, overload trip halt |
| **Volumetric Filling Valve** | Timed/sensor-gated solenoid actuation (`TON` timer + level feedback) | Anti-overflow timeout guard and dry-run lockout |
| **Capping & Batch Counter** | `CTU` production batch counter with auto-reset and pallet-full signaling | Jam detection watchdog halting upstream feed |
| **Operator Mode Selection** | Auto / Manual jog separation with indicator lamp state machine | Safe-state initialization on power-up or fault clear |

## 10 Modular Control Library Blocks

1. Direct-On-Line (DOL) motor starter with thermal overload latch.
2. Star-Delta (`Y-Delta`) reduced-voltage 3-phase motor starter with transition delay interlock.
3. Forward-Reverse motor control with electrical and software mutual-exclusion interlocks.
4. Sequential multi-motor startup/shutdown cascade (`TON` / `TOF` staged timing).
5. Automatic liquid tank level controller (dual float switch hysteresis + dry-run pump guard).
6. Conveyor sorting gate with proximity/optical reject diverter timing.
7. Traffic and industrial yard intersection sequencer with pedestrian override.
8. Batch mixing and heating sequence controller with temperature-hold timer.
9. Parking/loading-bay vehicle counter (`CTUD` up/down capacity gate).
10. Multi-zone alarm annunciator (ISA-18.1 style: first-out flash, acknowledge, reset).

## Repository Layout

```text
siemens-s7-1200-plc-automation-suite/
├── assets/         # TIA Portal LAD/FBD logic diagrams and simulation captures
├── .gitignore      # Standard repository hygiene exclusions
├── LICENSE         # MIT License
└── README.md       # Technical documentation
```

## Tools & Standards

- **Platform:** Siemens SIMATIC S7-1200 (`CPU 1214C` / `1215C` series)
- **Engineering Environment:** Siemens TIA Portal (LAD, FBD, PLCSIM)
- **Standards Referenced:** IEC 61131-3 (PLC Programming Languages), IEC 60947 (Low-Voltage Switchgear & Controlgear)

## Author & Portfolio

- **Author:** Oktafian Bayu Prakosa, S.T. (Electrical & Industrial Automation Engineer)
- **Interactive Portfolio:** https://bit.ly/oktafianbp-portfolio
- **LinkedIn:** https://www.linkedin.com/in/oktafianbp/
- **GitHub:** https://github.com/oktafianbp
