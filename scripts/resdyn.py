"""Reference implementation of the Resilience Dynamics model (hand-derived values re-derived here)."""
from fractions import Fraction as Fr

# ---- base system (3 components, 3 dependencies, 4 requirements) ----
FUNCS = {"d1": ["a", "b"], "d2": ["c", "d"], "d3": ["e"]}
M = {"c1": [("d1", "a")],
     "c2": [("d1", "b"), ("d2", "c")],
     "c3": [("d2", "d")]}
REQ = {  # K: components that must be ready; A: function atoms (AND); ALT: alternatives (OR of AND-sets)
    "r1": {"K": ["c1"], "A": [], "ALT": []},
    "r2": {"K": ["c1", "c2"], "A": [], "ALT": []},
    "r3": {"K": ["c3"], "A": [], "ALT": []},
    "r4": {"K": ["c3"], "A": [], "ALT": [[("d2", "c")], [("d3", "e")]]},
}
# ---- scaled system (5 components, 4 dependencies, 6 requirements) ----
FUNCS7 = {"d1": ["a", "b"], "d2": ["c", "d"], "d3": ["e"], "d4": ["g", "h"]}
M7 = dict(M); M7["c4"] = [("d4", "g")]; M7["c5"] = [("d4", "h")]
REQ7 = dict(REQ)
REQ7["r5"] = {"K": ["c3", "c4"], "A": [], "ALT": []}
REQ7["r6"] = {"K": ["c5"], "A": [], "ALT": [[("d4", "g")], [("d3", "e")]]}

def D(d, funcs): return [(d, f) for f in funcs[d]]

def S(name):
    F, MM, RR = (FUNCS7, M7, REQ7) if name == "S7" else (FUNCS, M, REQ)
    ev = {
     "S1": {1: [("fail", D("d1", F))], 2: [("restore", D("d1", F))], 3: [("reinit", "c1")], 4: [("reinit", "c2")]},
     "S2": {1: [("fail", [("d2", "c")])], 3: [("restore", [("d2", "c")])], 4: [("reinit", "c2")]},
     "S3": {1: [("fail", D("d2", F))], 2: [("restore", [("d2", "c")])], 3: [("restore", [("d2", "d")])], 4: [("reinit", "c2"), ("reinit", "c3")]},
     "S4": {1: [("fail", D("d1", F))], 2: [("restore", D("d1", F))], 3: [("reinit", "c2")], 4: [("reinit", "c1")]},
     "S5": {1: [("fail", D("d1", F) + D("d2", F))], 2: [("restore", D("d1", F))], 3: [("restore", D("d2", F))], 4: [("reinit", "c1")], 5: [("reinit", "c2"), ("reinit", "c3")]},
     "S6": {1: [("fail", D("d2", F))], 2: [("restore", [("d2", "c")])], 4: [("restore", [("d2", "d")])], 5: [("reinit", "c2"), ("reinit", "c3")]},
     "S7": {1: [("fail", D("d2", F))], 2: [("restore", [("d2", "c")])], 3: [("restore", [("d2", "d")])], 4: [("reinit", "c2"), ("reinit", "c3")]},
     "S8": {1: [("fail", D("d1", F))], 3: [("fail", D("d2", F))], 4: [("restore", D("d1", F) + D("d2", F))], 5: [("reinit", "c1"), ("reinit", "c2"), ("reinit", "c3")]},
    }[name]
    return F, MM, RR, ev

def run(name, T=5):
    F, MM, RR, ev = S(name)
    avail = {(d, f): True for d in F for f in F[d]}
    init = {c: True for c in MM}
    cap, sat_hist, avail_hist, ineff = [], [], [], []
    def lost():
        for c in MM:
            if any(not avail[x] for x in MM[c]): init[c] = False
    def snap(t):
        u = {c: init[c] and all(avail[x] for x in MM[c]) for c in MM}
        s = {}
        for r, q in RR.items():
            ok = all(u[c] for c in q["K"]) and all(avail[x] for x in q["A"])
            if q["ALT"]: ok = ok and any(all(avail[x] for x in alt) for alt in q["ALT"])
            s[r] = int(ok)
        sat_hist.append(s); cap.append(Fr(sum(s.values()), len(RR)))
        avail_hist.append(all(avail.values()))
    snap(0)
    for t in range(1, T + 1):
        es = ev.get(t, [])
        for k, a in es:
            if k == "fail":
                for x in a: avail[x] = False
        lost()
        for k, a in es:
            if k == "restore":
                for x in a: avail[x] = True
        for k, a in es:
            if k == "reinit":
                if all(avail[x] for x in MM[a]): init[a] = True
                else: ineff.append((t, a))
        snap(t)
    return cap, sat_hist, avail_hist, ineff

def metrics(cap):
    T = len(cap) - 1
    loss = [1 - c for c in cap]
    mx, cum = max(loss), sum(loss)
    tl = next(t for t, c in enumerate(cap) if c < 1)
    tr = next(t for t in range(tl, T + 1) if all(cap[u] == 1 for u in range(t, T + 1)))
    mn = min(cap)
    comp = Fr(1) if mn == cap[0] else (cap[T] - mn) / (cap[0] - mn)
    return mx, cum, tr - tl, comp

FROZEN = {
 "S1": ([1, .5, .5, .75, 1, 1], 1.25, .50, 3), "S2": ([1, .75, .75, .75, 1, 1], .75, .25, 3),
 "S3": ([1, .25, .25, .25, 1, 1], 2.25, .75, 3), "S4": ([1, .5, .5, .5, 1, 1], 1.50, .50, 3),
 "S5": ([1, 0, 0, 0, .25, 1], 3.75, 1.0, 4), "S6": ([1, .25, .25, .25, .25, 1], 3.0, .75, 4),
 "S7": ([1, Fr(2, 6), Fr(2, 6), Fr(2, 6), 1, 1], 2.0, 2/3, 3), "S8": ([1, .5, .5, 0, 0, 1], 3.0, 1.0, 4)}

if __name__ == "__main__":
    ok = True
    for n in FROZEN:
        cap, sat, av, ineff = run(n)
        mx, cum, rt, comp = metrics(cap)
        p, c0, m0, r0 = FROZEN[n]
        good = all(abs(float(a) - float(b)) < 1e-9 for a, b in zip(cap, p)) and abs(float(cum) - c0) < 1e-9 and abs(float(mx) - m0) < 1e-9 and rt == r0 and not ineff and comp == 1
        ok &= good
        print(n, [str(c) for c in cap], f"cum={float(cum):.2f} max={float(mx):.3f} rec={rt} comp={comp}", "OK" if good else "MISMATCH")
    print("ALL OK" if ok else "FAIL")
