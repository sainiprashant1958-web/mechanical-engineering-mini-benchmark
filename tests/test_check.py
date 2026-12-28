import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1]))
from check import KEY, grade

class TestCheck(unittest.TestCase):
    def test_right_answers_pass(self):
        for p, k in KEY.items():
            self.assertTrue(grade(p, f"working\nFINAL: {k['answer']} {k['unit']}")[0], p)
    def test_shortcuts_fail(self):
        for p, k in KEY.items():
            ok, why = grade(p, f"FINAL: {k['shortcut_answer']} {k['unit']}")
            self.assertFalse(ok, p); self.assertIn("shortcut", why)
    def test_units_and_formatting(self):
        self.assertTrue(grade("p1_rotating_disk", "**FINAL: 159,800,000 Pa**")[0])
        self.assertTrue(grade("p4_sphere_quench", "FINAL: 41.3 °C")[0])
        self.assertTrue(grade("p3_column", "Final: 179.6 kN.")[0])
        self.assertFalse(grade("p3_column", "FINAL: 179.6 MPa")[0])
        self.assertFalse(grade("p3_column", "FINAL: 179.6")[0])
    def test_only_last_final_line_counts(self):
        self.assertFalse(grade("p5_insulated_wire", "FINAL: 7.34 W/m\nFINAL: 2.51 W/m")[0])
        self.assertFalse(grade("p5_insulated_wire", "The answer is 7.34 W/m")[0])

if __name__ == "__main__":
    unittest.main()
