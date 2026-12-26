#!/usr/bin/env python3
# Quiet level, flare factor and dust temperature from NEOWISE epochs. Standard library only.
import csv, math, os
R = [{k: float(v) for k, v in x.items()} for x in csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "neowise.csv")))]
Q = [x for x in R if x["year"] < 2021.4]; F = [x for x in R if x["year"] > 2021.4]
med = lambda v: sorted(v)[len(v) // 2]
q1, q2 = med([x["w1_mjy"] for x in Q]), med([x["w2_mjy"] for x in Q])
sd = lambda k, m: (sum((x[k] - m) ** 2 for x in Q) / len(Q)) ** .5 / m
print(f"quiet 2014 to early 2021, {len(Q)} epochs: W1 {q1:.2f} mJy, W2 {q2:.2f} mJy, scatter {100 * sd('w1_mjy', q1):.1f}% and {100 * sd('w2_mjy', q2):.1f}%")
Z = 1.0408
B = lambda l, t: l ** -3 / (math.exp(14387.77 / l / t) - 1)
def temp(r):
    a, b = 300.0, 4000.0
    for _ in range(60):
        m = (a + b) / 2
        if B(4.6028 / Z, m) / B(3.3526 / Z, m) > r: a = m
        else: b = m
    return a
for x in F:
    print(f"{x['year']:.2f} W2 factor {x['w2_mjy'] / q2:.1f}, W1 factor {x['w1_mjy'] / q1:.1f}, excess color temperature {temp((x['w2_mjy'] - q2) / (x['w1_mjy'] - q1)):.0f} K")
