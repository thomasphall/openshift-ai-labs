import csv, math, statistics, sys
from collections import defaultdict

groups = defaultdict(list)
with open(sys.argv[1], newline="") as f:
    for row in csv.DictReader(f):
        key = row["mode"].strip(), row["placement"].strip()
        t = float(row["ttft_ms"])
        if not all(key) or not math.isfinite(t) or t < 0:
            raise ValueError("Expected mode, placement and nonnegative milliseconds")
        groups[key].append(t)
if not groups:
    raise ValueError("No observations")
print("mode      replica     n    median ms    p95 ms")
for (mode, where), times in sorted(groups.items()):
    times.sort()
    n = len(times)
    print(f"{mode:9} {where:8} {n:4} {statistics.median(times):12.1f} {times[math.ceil(.95*n)-1]:9.1f}")
