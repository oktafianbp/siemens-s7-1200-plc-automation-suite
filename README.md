<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/header-light.svg">
  <img alt="Siemens SIMATIC S7-1200 PLC Automation and Control Suite" src="assets/header-light.svg" width="880">
</picture>

# Siemens SIMATIC S7-1200 PLC Industrial Automation Suite

[![PLC Safety Interlock Verification CI](https://github.com/oktafianbp/siemens-s7-1200-plc-automation-suite/actions/workflows/ci.yml/badge.svg)](https://github.com/oktafianbp/siemens-s7-1200-plc-automation-suite/actions/workflows/ci.yml)
[![Interactive PLC Simulator](https://img.shields.io/badge/Interactive_PLC_Stepper-oktafianbp.github.io-0B5D4E)](https://oktafianbp.github.io/plc-studio/)

**IEC 61131-3 Structured Control Language (SCL) Mirrors, LAD/FBD Control Library & Scan-Cycle Safety Verifier**
Author: **Oktafian Bayu Prakosa, S.T.** ([Case Study (/projects/s7-1200-plc-suite/)](https://oktafianbp.github.io/projects/s7-1200-plc-suite/) · [PLC & Modbus Studio (/plc-studio/)](https://oktafianbp.github.io/plc-studio/) · [Lab 06 WASM](https://oktafianbp.github.io/labs/06-plc-s7-1200-scan-interlock/wasm/) · [TIA Portal Video Demo](https://youtu.be/XCzKxR5flfQ) · [Retrospective ADRs](docs/adr/) · [LinkedIn](https://linkedin.com/in/oktafianbp))

![Siemens S7-1200 Bottle-Filling Sequence and Safety Interlocks](docs/milk_filling_timing_diagram.svg)

---

## 1. Executive Overview

This automation suite documents 10 modular PLC control applications authored in **Siemens TIA Portal** (Ladder Logic `LAD`, Function Block Diagram `FBD`, and IEC 61131-3 Structured Control Language `SCL`) targeting **Siemens SIMATIC S7-1200 (`CPU 1214 DC/DC/DC`)**, complemented by practical exposure to **Beckhoff TwinCAT 3 (`TwinSAFE`, `Scope View`)**.

Because full Siemens S7-1200 SCL compilation requires a licensed TIA Portal installation unavailable on public Linux CI runners, this repository publishes human-readable `.scl` mirrors (`plc_scl/`), exported TIA Portal I/O tag tables (`tags/s7_1200_io_tag_table.csv`), 48 TIA Portal network captures (`assets/`), and a deterministic Python scan-cycle simulator + CI verification suite.

---

## 2. Evidence-Tier Verification Matrix

| Verification Scope | Evidence Tier | Verified Outcome & Boundary |
| :--- | :---: | :--- |
| **TIA Portal LAD/FBD Sequence Execution** | **Bench / Recorded Demo** | Bottle-filling sequence, E-Stop NC drop (`I0.1 = 0`), `5.0 s` dwell, and thermal control demonstrated in TIA Portal S7-PLCSIM ([YouTube recording](https://youtu.be/XCzKxR5flfQ)) |
| **10,000-Scan Interlock Property Fuzzer** | **Simulation / Automated CI** | **`0` safety violations** (`%Q0.0 AND %Q0.1` mutual exclusion + E-Stop override) across `10,000` simulated scan cycles in **Python FSM fuzzer** (`simulation/plc_scan_verifier.py`, separate from licensed Siemens S7-PLCSIM) |
| **Analog Normalization (`0..27648`)** | **Automated CI** | `FC_AnalogScaling.scl` clamping and scaling verified in `tests/test_plc_interlocks.py` |
| **SCL Source & I/O CSV Contract Check** | **Automated CI** | CI validates `.scl` block syntax markers, `tags/s7_1200_io_tag_table.csv` schema integrity, and Python scan-cycle assertions |

---

## 3. Arc42 / C4 Architecture & Flagship Bottle-Filling I/O Table

```mermaid
flowchart TD
  PB["I0.0 Start / I0.1 E-Stop NC"] --> SEQ["FB_MilkFillingLine<br/>SCL / LAD Sequence"]
  SEN["I0.2 Photoelectric + Temp/Level Analog"] --> SEQ
  SEQ -->|"I0.1 = 1 &amp; Interlock Clear"| ACT["Q0.0 Conveyor / Q0.1 Fill / Q0.4 Heat"]
  SEQ -->|"E-Stop Drop or Low Level"| ALM["Q0.5 Alarm Latch"]
```

| Subsystem | S7-1200 Address & Sequence Logic | Safety Interlock |
| :--- | :--- | :--- |
| **Start / Hardwired Stop** | `I0.0` Start PB, `I0.1` Stop / E-Stop NC | Immediate fail-safe drop of all `Q` actuator outputs on `I0.1 = 0` (`Q0.5` Alarm latches) |
| **Conveyor Indexing** | Photoelectric `I0.2` halts `Q0.0` Conveyor (`5.0 s` dwell) | Rising-edge latch prevents double-fill without bottle movement |
| **Volumetric Filling Valve** | Solenoid `Q0.1` opens during dwell timer `TON = 5.0 s` | Hard mutual exclusion: `Q0.1` cannot energize while `Q0.0` is active |
| **Thermal Control** | Tank heater `Q0.4` activates below `63.0 C` | `FC_AnalogScaling.scl` clamps and normalizes `0..27648` raw counts |
| **Tank Level & Refill** | Refill valve `Q0.6` and Alarm `Q0.5` trigger below `50.0 L` | Prevents dry-run cavitation or empty-fill cycles |

### 10 Modular Control Library Blocks (`assets/` + `plc_scl/`)

1. Direct-On-Line (DOL) & latching motor control
2. Star-Delta (`Y-Delta`) starter logic with transition delay
3. Forward-Reverse motor mutual-exclusion interlock
4. 3-Lane traffic light (v1 cascaded `TON` timers)
5. 3-Lane traffic light (v2 master timer comparator)
6. Basketball shot/score counter (`30 s` round + bonus extension)
7. Flow-meter volumetric dosing (`5 L` target, `1 L` tolerance band)
8. Up/Down (`CTUD`) 5-bay parking capacity gate
9. Batch-of-5 automated conveyor + pneumatic pusher packer
10. Analog scaling (`INT`/`REAL`/`DINT` via `FC_AnalogScaling.scl`) & multi-network FBD lamp control

---

## 4. Retrospective Architecture Decision Records (MADR v4.0)

* [ADR-0001 (Retrospective)](docs/adr/0001-architecture.md): Fail-safe NC E-Stop priority (`I0.1`) and auditable IEC 61131-3 SCL mirrors.
* [ADR-0002 (Retrospective)](docs/adr/0002-conveyor-valve-mutual-exclusion.md): Conveyor (`%Q0.0`) and Fill Valve (`%Q0.1`) mutual exclusion verified via TIA Portal S7-PLCSIM demo + Python 10,000-scan simulation fuzzer.
* [ADR-0003 (Retrospective)](docs/adr/0003-scl-mirror-and-wasm-verification.md): Vendor-neutral SCL mirrors and browser Pyodide WASM execution for license-free code review.

---

## 5. Known Limitations & Rev B Roadmap

1. **Licensed TIA Portal Compilation Boundary:** GitHub Actions Ubuntu runners cannot execute proprietary Siemens TIA Portal compilers or S7-PLCSIM. CI validates the SCL source syntax contract, `tags/s7_1200_io_tag_table.csv` consistency, and the Python scan-cycle fuzzer (explicitly labeled **Simulation**).
2. **Hardware Safety Relay Requirement:** Software NC E-Stop logic (`%I0.1`) complements, but never replaces, a hardwired Category 3/4 safety relay cutting actuator power directly in physical panels (Rev B documents safety-relay wiring alongside the S7-1200 I/O schedule).

---

## 6. Documentation Map (Diataxis) & Local Verification

### Tutorial (Quickstart)

1. Run interlock and analog-scaling verification locally:
   ```bash
   python -m unittest discover -s tests -v
   ```
2. Launch [Colab Lab 06](https://colab.research.google.com/github/oktafianbp/siemens-s7-1200-plc-automation-suite/blob/main/notebooks/06_iec61131_plc_scan_cycle_and_safety_interlocks.ipynb) or [Browser WASM Lab 06](https://oktafianbp.github.io/labs/06-plc-s7-1200-scan-interlock/wasm/) to step through simulated OB1 scan cycles.

### How-To Guides

* Import `plc_scl/FB_MilkFillingLine.scl` and `plc_scl/FC_AnalogScaling.scl` into TIA Portal as External Source Files and bind tags from `tags/s7_1200_io_tag_table.csv`.
* Review `simulation/plc_scan_verifier.py` to inspect how OB1 scan-cycle safety invariants are mirrored in Python.

### Reference

* [`plc_scl/FB_MilkFillingLine.scl`](plc_scl/FB_MilkFillingLine.scl) · [`plc_scl/FC_AnalogScaling.scl`](plc_scl/FC_AnalogScaling.scl) · [`tags/s7_1200_io_tag_table.csv`](tags/s7_1200_io_tag_table.csv) · [`docs/plc_timing_trace.json`](docs/plc_timing_trace.json)
* [Case Study (/projects/s7-1200-plc-suite/)](https://oktafianbp.github.io/projects/s7-1200-plc-suite/) · [SECURITY.md](SECURITY.md) · [CHANGELOG.md](CHANGELOG.md) · [GitLab Mirror](https://gitlab.com/oktafianbp)

### Explanation

Pairing vendor-specific TIA Portal captures with readable IEC 61131-3 SCL files and a CI-executed Python scan-cycle fuzzer allows engineering reviewers to verify interlock logic directly while being explicit about where Python simulation ends and licensed TIA Portal compilation begins.

## License

Released under the [MIT License](LICENSE). Copyright (c) 2026 Oktafian Bayu Prakosa, S.T.
