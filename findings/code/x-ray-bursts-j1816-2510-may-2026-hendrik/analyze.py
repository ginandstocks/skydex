"""Burst search in the NuSTAR photon lists of 4XMM J181622.9-251032."""
import os
import numpy as np
here = os.path.dirname(os.path.abspath(__file__))
L = lambda k: {m: np.loadtxt(os.path.join(here, f"{k}_fpm{m.lower()}.txt"), ndmin=2) for m in "AB"}
S, F = L("source"), L("field")
al = np.sort(np.concatenate([x[:, 0] for x in S.values()]))
n = np.searchsorted(al, al + 20) - np.arange(len(al))
start = []
for i in np.argsort(-n):
    if all(abs(al[i] - u) > 120 for u in start):
        start.append(al[i])
    if len(start) == 4:
        break
print("Photons in the strongest 20 second windows:", " ".join(str(int(np.sum((al >= u) & (al < u + 20)))) for u in start), "(the fourth is the noise level)")
start = np.sort(start[:3])
print("Burst starts in seconds:", " ".join("%.0f" % u for u in start), "- spacing in hours:", " ".join("%.2f" % x for x in np.diff(start) / 3600))
def count(t, u, a, b):
    return int(np.sum((t > u + a) & (t < u + b)))
for k, u in enumerate(start, 1):
    print(f"Burst {k}, first 26 seconds: FPMA {count(S['A'][:, 0], u, -1, 25)}, FPMB {count(S['B'][:, 0], u, -1, 25)} photons")
def expect(d, cut=lambda x: x[:, 0]):
    q = sum(count(cut(x), u, -600, -20) for x in d.values() for u in start)
    live = 5 * sum(len(np.unique(np.concatenate([cut(x)[(cut(x) > u - 600) & (cut(x) < u - 20)] for x in F.values()]) // 5)) for u in start)
    return q * 78 / live
for lab, d in (("Source", S), ("Rest of the field", F)):
    print(f"{lab}: {sum(count(x[:, 0], u, -1, 25) for x in d.values() for u in start)} photons in all three bursts, {expect(d):.0f} expected from the quiet time before")
