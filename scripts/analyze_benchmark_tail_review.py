"""AISU R30 external DLRMv3 reference arithmetic, no inference benchmark run."""
from pathlib import Path
import json
import math
FIXTURE=Path(__file__).resolve().parents[1]/"research/architecture/benchmark_tail_review.json"
def tail_screen(p99,target):
    if p99 is None or target is None: return "hold_missing_tail"
    return "within_tail_bound_only" if p99<=target else "outside_tail_bound"
if __name__=="__main__":
    d=json.loads(FIXTURE.read_text()); s=d["reported"]; v=d["derived"]; assert all(x is None for x in d["actual"].values())
    assert math.isclose(s["eight"]["qps"]/s["one"]["qps"],v["eight_to_one_speedup"])
    assert math.isclose(s["eight"]["qps"]/s["one"]["qps"]/8,v["eight_to_one_normalized_scaling"])
    assert math.isclose(s["two"]["p99_ms"]/s["one"]["p99_ms"],v["two_to_one_p99_ratio"])
    assert tail_screen(s["eight"]["p99_ms"],s["target_server_p99_ms"])=="outside_tail_bound"
    print("reported normalized scaling",v["eight_to_one_normalized_scaling"],"reported tail",s["eight"]["p99_ms"])
