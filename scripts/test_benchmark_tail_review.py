import json
import unittest
from analyze_benchmark_tail_review import FIXTURE,tail_screen
class TestBenchmarkTail(unittest.TestCase):
    def test_reported_source_values(self):
        d=json.loads(FIXTURE.read_text()); r=d["reported"]; v=d["derived"]; self.assertTrue(all(x is None for x in d["actual"].values())); self.assertAlmostEqual(r["eight"]["qps"]/r["one"]["qps"],v["eight_to_one_speedup"]); self.assertAlmostEqual(v["eight_to_one_speedup"]/8,v["eight_to_one_normalized_scaling"]); self.assertGreater(r["two"]["qps"],r["one"]["qps"]); self.assertGreater(r["two"]["p99_ms"],r["one"]["p99_ms"]); self.assertAlmostEqual(r["two"]["p99_ms"]/r["one"]["p99_ms"],v["two_to_one_p99_ratio"])
    def test_mean_is_not_tail(self):
        d=json.loads(FIXTURE.read_text()); r=d["reported"]; self.assertLess(r["eight"]["mean_ms"],r["target_server_p99_ms"]); self.assertEqual(tail_screen(r["eight"]["p99_ms"],r["target_server_p99_ms"]),"outside_tail_bound")
    def test_missing(self): self.assertEqual(tail_screen(None,80),"hold_missing_tail")
