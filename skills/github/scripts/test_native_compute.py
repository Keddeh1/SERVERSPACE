import unittest, math
from server import resolve_mathematical_workload
class NativeComputeTests(unittest.TestCase):
    def test_resolution(self):
        r=resolve_mathematical_workload("IT IS RAINY AND CLOUDY TODAY")
        self.assertEqual(len(r["grid_seq"]),5)
        self.assertTrue(set(r["grid_seq"]) <= {-3,-2,1,2,3})
        self.assertTrue(math.isfinite(r["crossing"]))
        self.assertAlmostEqual(r["shadow"],-r["crossing"])
        self.assertAlmostEqual(r["drift"],abs(r["crossing"]-0.297))
        self.assertEqual(r["state"],"LOCKED" if r["drift"]<0.05 else "FRAGMENTED")
    def test_empty(self):
        self.assertEqual(resolve_mathematical_workload("")["grid_seq"],[])
    def test_repeat(self):
        self.assertEqual(resolve_mathematical_workload("RAINY TODAY"),resolve_mathematical_workload("RAINY TODAY"))
