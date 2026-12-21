<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/header-light.svg">
  <img alt="Siemens SIMATIC S7-1200 PLC Automation & Control Suite" src="assets/header-light.svg" width="880">
</picture>

# Siemens SIMATIC S7-1200 PLC Industrial Automation Suite

[![PLC Safety Interlock Verification CI](https://github.com/oktafianbp/siemens-s7-1200-plc-automation-suite/actions/workflows/ci.yml/badge.svg)](https://github.com/oktafianbp/siemens-s7-1200-plc-automation-suite/actions/workflows/ci.yml)
[![Interactive PLC Simulator](https://img.shields.io/badge/Interactive_PLC_Stepper-oktafianbp.github.io-0B5D4E)](https://oktafianbp.github.io/plc-studio/)

Industrial programmable logic controller (PLC) engineering suite authored in **Siemens TIA Portal** using **Ladder Logic (LAD)**, **Function Block Diagram (FBD)**, and **IEC 61131-3 Structured Control Language (SCL)** mirrors. Built and verified on **Siemens SIMATIC S7-1200 (`CPU 1214 DC/DC/DC`)** and complemented by practical competency in **Beckhoff TwinCAT 3 (`TwinSAFE`, `Scope View`)**.

* **Simulation Video Demo:** [Watch TIA Portal S7-PLCSIM Sequence & FBD Recording](https://youtu.be/XCzKxR5flfQ)
* **Interactive Browser Simulator & ADRs:** [Full-Screen PLC & Modbus Studio (/plc-studio/)](https://oktafianbp.github.io/plc-studio/) · [Case Study](https://oktafianbp.github.io/projects/s7-1200-plc-edge-iiot/) · [Zero-Login Lab 06](https://oktafianbp.github.io/labs/06-plc-s7-1200-scan-interlock/) · [MADR ADRs](docs/adr/)

![Siemens S7-1200 Bottle-Filling Sequence & Safety Interlocks](docs/milk_filling_timing_diagram.svg)

---

## 1. Flagship Control Architecture: Automated Bottle-Filling Line

| Subsystem | Address & Sequence Logic | Industrial Safety & Interlocks |
| :--- | :--- | :--- |
| **Start / Hardwired Stop** | `I0.0` Start PB, `I0.1` Stop/E-Stop NC | Immediate fail-safe drop of all `Q` outputs on `I0.1 = 0` (`Q0.5` Alarm latches) |
| **Conveyor Indexing** | Photoelectric `I0.2` halts `Q0.0` Conveyor (`5.0 s` dwell) | Rising-edge latch prevents double-fill without bottle movement |
| **Volumetric Filling Valve** | Solenoid `Q0.1` opens during dwell timer `TON = 5 s` | Hard mutual exclusion: `Q0.1` can never open while `Q0.0` runs |
| **Thermal Control** | Tank heater `Q0.4` activates below `63.0 °C` | `FC_AnalogScaling` clamps and normalizes `0..27648` raw counts |
| **Tank Level & Refill** | Refill valve `Q0.6` & Alarm `Q0.5` trigger below `50.0 L` | Prevents dry-run cavitation or empty-fill cycles |

---

## 2. 10 Modular Control Library Blocks (`assets/` + `plc_scl/`)

1. **Direct-On-Line (DOL) & Latching Motor Control:** Safe-state power-up initialization and overload interlocks.
2. **Star-Delta (`Y-Delta`) Starter Logic:** Reduced-voltage transition delay protecting mains during startup.
3. **Forward-Reverse Motor Interlock:** Mutual-exclusion hardware and software direction guards.
4. **3-Lane Traffic Light (v1 Multi-Timer):** Cascaded `TON` timing control across three phases.
5. **3-Lane Traffic Light (v2 Comparator):** Single master timer driving comparator thresholds.
6. **Basketball Shot/Score Counter (30 s Round):** Bonus time extension triggered above 20 counts.
7. **Flow-Meter Volumetric Dosing:** `5 L` target setpoint with `1 L` tolerance band check.
8. **Up/Down (`CTUD`) 5-Bay Parking Gate:** Bidirectional occupancy capacity gate.
9. **Batch-of-5 Automated Packer:** Conveyor + pneumatic pusher batch counter.
10. **Analog Scaling & Multi-Network Conversion:** `INT` / `REAL` / `DINT` scaling (`FC_AnalogScaling.scl`) and 3-lamp FBD control.

---

## 3. Repository Layout & Verification

```text
siemens-s7-1200-plc-automation-suite/
├── .github/workflows/ci.yml        # Automated CI scan-cycle safety interlock verification
├── assets/                         # 48 TIA Portal LAD/FBD network captures & FBD screens
├── docs/milk_filling_timing_diagram.svg
├── plc_scl/
│   ├── FB_MilkFillingLine.scl      # IEC 61131-3 Structured Text mirror of milk-filling logic
│   └── FC_AnalogScaling.scl        # 0..27648 Siemens analog normalization block
├── simulation/plc_scan_verifier.py # Python scan-cycle model matching FB_MilkFillingLine
├── tags/s7_1200_io_tag_table.csv   # Standard TIA Portal I/O tag export table
├── tests/test_plc_interlocks.py    # E-Stop, mutual-exclusion, heater & analog bounds tests
├── LICENSE
└── README.md
```

Run interlock tests locally:

```bash
python -m unittest discover -s tests -v
```

## Author & Portfolio

* **Oktafian Bayu Prakosa, S.T.** ([Live Interactive Portfolio](https://oktafianbp.github.io/plc-studio/) · [LinkedIn](https://www.linkedin.com/in/oktafianbp/) · [YouTube Demo](https://youtu.be/XCzKxR5flfQ))

---

## Architecture Overview

```mermaid
flowchart TD
  PB["I0.0 Start / I0.1 E-Stop NC"] --> SEQ["FC/FB Control Sequence"]
  SEN["I0.2 Photoelectric + Temp/Level"] --> SEQ
  SEQ -->|"I0.1 = 1 &amp; Valid"| ACT["Q0.0 Conveyor / Q0.1 Fill / Q0.4 Heat"]
  SEQ -->|"E-Stop Drop or Fault"| ALM["Q0.5 Alarm Latch"]
```

## Governance, Decisions & Dual-Forge Mirror

* **Architecture Decision Record:** [ADR 0001](docs/adr/0001-architecture.md)
* **Security & Changelog:** [SECURITY.md](SECURITY.md) | [CHANGELOG.md](CHANGELOG.md)
* **GitLab Dual-Forge Profile:** [gitlab.com/oktafianbp](https://gitlab.com/oktafianbp) (automated push sync via `.github/workflows/mirror-gitlab.yml`)

<!-- DIATAXIS_V7_START -->
---

## 4. Documentation Map (Diataxis)

### Tutorial (Quickstart)

1. Run `python -m unittest discover -s tests -v` to assert conveyor/valve mutual exclusion (`%Q0.0` / `%Q0.1`).
2. Open [Colab 06](https://colab.research.google.com/github/oktafianbp/siemens-s7-1200-plc-automation-suite/blob/main/notebooks/06_iec61131_plc_scan_cycle_and_safety_interlocks.ipynb) or [WASM Lab 06](https://oktafianbp.github.io/labs/06-plc-s7-1200-scan-interlock/wasm/) to step through OB1 scan cycles.
[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/oktafianbp/siemens-s7-1200-plc-automation-suite/blob/main/notebooks/06_iec61131_plc_scan_cycle_and_safety_interlocks.ipynb)

### How-To Guides

- Inspect SCL mirrors in `plc_scl/` to port Star-Delta starter, Analog scaling, and Bottling interlocks to TIA Portal.
- Verify NC E-Stop (`%I0.1`) de-energizes outputs deterministically within one OB1 scan cycle.

### Reference

- [Colab 06 PLC Scan-Cycle Notebook](notebooks/06_iec61131_plc_scan_cycle_and_safety_interlocks.ipynb)
- `docs/plc_timing_trace.json` & TIA Video showcase

### Explanation

Expressing IEC 61131-3 interlocks as testable deterministic state machines alongside Python CI & Colab scan-cycle traces makes TIA Portal logic reviewable even without a PLC license installed.
<!-- DIATAXIS_V7_END -->
