"""Deterministic scan-cycle verifier mirroring S7-1200 FB_MilkFillingLine and FC_AnalogScaling."""

from dataclasses import dataclass


def scale_analog_int(raw_counts: int, scale_min: float, scale_max: float) -> float:
    """Mirror Siemens S7-1200 NORM_X / SCALE_X for 0..27648 raw ADC counts."""
    clamped = max(0, min(27648, int(raw_counts)))
    return scale_min + (clamped / 27648.0) * (scale_max - scale_min)


@dataclass
class MilkFillingInputs:
    start_pb: bool = False
    stop_nc: bool = True
    bottle_sensor: bool = False
    tank_temp_c: float = 65.0
    tank_level_l: float = 100.0


@dataclass
class MilkFillingOutputs:
    q0_0_conveyor: bool = False
    q0_1_fill_valve: bool = False
    q0_4_heater: bool = False
    q0_5_alarm: bool = False
    q0_6_refill_valve: bool = False


class S7MilkFillingPLC:
    """Scan-cycle simulator enforcing 5 s dwell and mutual exclusion."""

    FILL_DWELL_MS = 5000

    def __init__(self) -> None:
        self.run_latch = False
        self.dwell_active = False
        self.dwell_elapsed_ms = 0
        self.prev_bottle = False

    def scan(self, inp: MilkFillingInputs, dt_ms: int = 100) -> MilkFillingOutputs:
        out = MilkFillingOutputs()
        if not inp.stop_nc:
            self.run_latch = False
            self.dwell_active = False
            self.dwell_elapsed_ms = 0
            self.prev_bottle = inp.bottle_sensor
            out.q0_5_alarm = True
            return out

        if inp.start_pb:
            self.run_latch = True

        if self.run_latch and inp.bottle_sensor and not self.prev_bottle and not self.dwell_active:
            self.dwell_active = True
            self.dwell_elapsed_ms = 0
        self.prev_bottle = inp.bottle_sensor

        if self.run_latch and self.dwell_active:
            self.dwell_elapsed_ms += dt_ms
            if self.dwell_elapsed_ms >= self.FILL_DWELL_MS:
                self.dwell_active = False
                self.dwell_elapsed_ms = 0

        out.q0_0_conveyor = self.run_latch and not self.dwell_active
        out.q0_1_fill_valve = self.run_latch and self.dwell_active and not out.q0_0_conveyor
        out.q0_4_heater = self.run_latch and (inp.tank_temp_c < 63.0)
        out.q0_6_refill_valve = self.run_latch and (inp.tank_level_l < 50.0)
        out.q0_5_alarm = self.run_latch and (inp.tank_level_l < 50.0)
        return out
