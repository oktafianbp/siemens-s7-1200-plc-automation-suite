import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "simulation"))

from plc_scan_verifier import MilkFillingInputs, S7MilkFillingPLC, scale_analog_int  # noqa: E402


class SiemensPLCSuiteTests(unittest.TestCase):
    def test_conveyor_and_filling_solenoid_mutual_exclusion(self):
        plc = S7MilkFillingPLC()
        out = plc.scan(MilkFillingInputs(start_pb=True, stop_nc=True, bottle_sensor=False), dt_ms=100)
        self.assertTrue(out.q0_0_conveyor)
        self.assertFalse(out.q0_1_fill_valve)

        # Bottle detected -> conveyor stops immediately, fill valve opens for 5.0 s
        out = plc.scan(MilkFillingInputs(stop_nc=True, bottle_sensor=True, tank_temp_c=60.0, tank_level_l=42.0), dt_ms=1000)
        self.assertFalse(out.q0_0_conveyor)
        self.assertTrue(out.q0_1_fill_valve)
        self.assertTrue(out.q0_4_heater)
        self.assertTrue(out.q0_6_refill_valve)
        self.assertTrue(out.q0_5_alarm)

        # Complete remaining 4.0 s dwell -> fill closes, conveyor resumes
        out = plc.scan(MilkFillingInputs(stop_nc=True, bottle_sensor=True), dt_ms=4000)
        self.assertTrue(out.q0_0_conveyor)
        self.assertFalse(out.q0_1_fill_valve)

    def test_hardwired_estop_drops_all_actuators(self):
        plc = S7MilkFillingPLC()
        plc.scan(MilkFillingInputs(start_pb=True, stop_nc=True, bottle_sensor=True), dt_ms=500)
        out = plc.scan(MilkFillingInputs(stop_nc=False, bottle_sensor=True, tank_temp_c=40.0, tank_level_l=10.0), dt_ms=100)
        self.assertFalse(out.q0_0_conveyor)
        self.assertFalse(out.q0_1_fill_valve)
        self.assertFalse(out.q0_4_heater)
        self.assertFalse(out.q0_6_refill_valve)
        self.assertTrue(out.q0_5_alarm)

    def test_siemens_analog_scaling_bounds(self):
        self.assertAlmostEqual(scale_analog_int(0, 0.0, 100.0), 0.0)
        self.assertAlmostEqual(scale_analog_int(13824, 0.0, 100.0), 50.0)
        self.assertAlmostEqual(scale_analog_int(30000, 0.0, 200.0), 200.0)


if __name__ == "__main__":
    unittest.main()
