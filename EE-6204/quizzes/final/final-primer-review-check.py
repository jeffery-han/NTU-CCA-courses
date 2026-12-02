"""Independent key checker for final-primer-review.html (EE6204 pre-mock review).

Recomputes every key and worked number from scratch, asserts the JSON embedded in the page
(<script type="application/json" id="keys">) matches, checks progress keys are unique, and checks
that every cited PDF and pop-up page image exists.

Run:  python3 final-primer-review-check.py
"""
import itertools, json, math, re, sys
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAGE = HERE / "final-primer-review.html"
r4 = lambda v: round(float(v), 4)
K = {}

# ---- R1  LP sensitivity: max 5x1 + 2x2 + 4x3 s.t. x1+x2+x3 <= 10, 2x1+x2+3x3 <= 12 ----
A = [[F(1), F(1), F(1)], [F(2), F(1), F(3)]]
b = [F(10), F(12)]
c = [F(5), F(2), F(4)]
Afull = [A[0] + [F(1), F(0)], A[1] + [F(0), F(1)]]
cfull = c + [F(0), F(0)]
best = None
for basis in itertools.combinations(range(5), 2):
    M = [[Afull[r][j] for j in basis] for r in range(2)]
    det = M[0][0] * M[1][1] - M[0][1] * M[1][0]
    if det == 0:
        continue
    S = [[M[1][1] / det, -M[0][1] / det], [-M[1][0] / det, M[0][0] / det]]
    xB = [S[0][0] * b[0] + S[0][1] * b[1], S[1][0] * b[0] + S[1][1] * b[1]]
    if min(xB) < 0:
        continue
    z = sum(cfull[j] * x for j, x in zip(basis, xB))
    if best is None or z > best[0]:
        best = (z, basis, S, xB)
z, basis, S, xB = best
assert basis == (0, 3) and xB == [F(6), F(4)] and z == 30          # X_B = (x1, s1)
assert S == [[F(0), F(1, 2)], [F(1), F(-1, 2)]]
y = [cfull[basis[0]] * S[0][k] + cfull[basis[1]] * S[1][k] for k in range(2)]
assert y == [F(0), F(5, 2)]
assert y[0] * b[0] + y[1] * b[1] == z                               # z* = y^T B
rc = [y[0] * A[0][j] + y[1] * A[1][j] - c[j] for j in range(3)]
assert rc == [F(0), F(1, 2), F(7, 2)]
# b2 -> 12 + d: x1 = 6 + d/2 >= 0, s1 = 4 - d/2 >= 0  =>  -12 <= d <= 8
dmax = min(-xB[i] / S[i][1] for i in range(2) if S[i][1] < 0)
assert dmax == 8
K["r1_y2"] = float(y[1]); K["r1_rc3"] = float(rc[2]); K["r1_dmax"] = float(dmax)
K["r1_zb1"] = float(z + y[0] * 5)                                   # b1 + 5 -> z unchanged

# ---- R2  Transportation: S=[40,30], D=[25,20,25], C=[[4,6,8],[5,3,7]] ----
C = [[4, 6, 8], [5, 3, 7]]
plan = {(0, 0): 25, (0, 1): 15, (1, 1): 5, (1, 2): 25}
assert [sum(v for (i, j), v in plan.items() if i == r) for r in range(2)] == [40, 30]
assert [sum(v for (i, j), v in plan.items() if j == q) for q in range(3)] == [25, 20, 25]
cost0 = sum(C[i][j] * v for (i, j), v in plan.items()); assert cost0 == 380
u = [0, None]; v = [None] * 3
for _ in range(4):
    for (i, j) in plan:
        if u[i] is not None and v[j] is None: v[j] = C[i][j] - u[i]
        if v[j] is not None and u[i] is None: u[i] = C[i][j] - v[j]
assert u == [0, -3] and v == [4, 6, 10]
cbar = {(i, j): C[i][j] - u[i] - v[j] for i in range(2) for j in range(3) if (i, j) not in plan}
assert cbar == {(0, 2): -2, (1, 0): 4}
loop = [((0, 2), +1), ((1, 2), -1), ((1, 1), +1), ((0, 1), -1)]
theta = min(plan[c_] for c_, s in loop if s < 0); assert theta == 15
new = dict(plan); new[(0, 2)] = 0
for c_, s in loop: new[c_] += s * theta
new = {k: x for k, x in new.items() if x}
assert new == {(0, 0): 25, (0, 2): 15, (1, 1): 20, (1, 2): 10}
cost1 = sum(C[i][j] * x for (i, j), x in new.items()); assert cost1 == 350 == cost0 + cbar[(0, 2)] * theta
u2 = [0, None]; v2 = [None] * 3
for _ in range(4):
    for (i, j) in new:
        if u2[i] is not None and v2[j] is None: v2[j] = C[i][j] - u2[i]
        if v2[j] is not None and u2[i] is None: u2[i] = C[i][j] - v2[j]
assert all(C[i][j] - u2[i] - v2[j] >= 0 for i in range(2) for j in range(3))   # optimal now
K["r2_u2"] = float(u[1]); K["r2_c13"] = float(cbar[(0, 2)]); K["r2_theta"] = float(theta); K["r2_cost"] = float(cost1)

# ---- R3  B&B: max 5x1 + 4x2 s.t. x1 + x2 <= 5, 10x1 + 6x2 <= 45 ----
def lp2(extra):
    """Best corner of the 2-variable LP with extra bounds; returns (z, x) or None."""
    lines = [(1, 1, 5), (10, 6, 45), (-1, 0, 0), (0, -1, 0)] + extra       # a1 x1 + a2 x2 <= rhs
    best = None
    for (a, b_, r), (c_, d, s) in itertools.combinations(lines, 2):
        det = F(a * d - b_ * c_)
        if det == 0: continue
        x1 = (F(r) * d - b_ * F(s)) / det; x2 = (a * F(s) - c_ * F(r)) / det
        if all(p * x1 + q * x2 <= t for p, q, t in lines):
            zz = 5 * x1 + 4 * x2
            if best is None or zz > best[0]: best = (zz, (x1, x2))
    return best
n0 = lp2([]); assert n0 == (F(95, 4), (F(15, 4), F(5, 4)))
n1 = lp2([(1, 0, 3)]); assert n1 == (F(23), (F(3), F(2)))                  # x1 <= 3: integer
n2 = lp2([(-1, 0, -4)]); assert n2 == (F(70, 3), (F(4), F(5, 6)))         # x1 >= 4
n2a = lp2([(-1, 0, -4), (0, 1, 0)]); assert n2a == (F(45, 2), (F(9, 2), F(0)))  # 22.5 <= 23
assert lp2([(-1, 0, -4), (0, -1, -1)]) is None                          # infeasible
K["r3_z2"] = r4(n2[0]); K["r3_act"] = "branch again"

# ---- R4  Lagrange 2nd-order: min x1 + x2 s.t. x1^2 + x2^2 = 8 ----
lam = F(1, 4)                       # (1,1) + lam*(2x1, 2x2) = 0 at (-2,-2)
assert 1 + lam * 2 * (-2) == 0
H_L = [[2 * lam, 0], [0, 2 * lam]]   # H_f = 0, H_h = 2I
Y = (1, -1)                          # grad h = (-4,-4): -4y1 - 4y2 = 0
curv = sum(Y[i] * H_L[i][j] * Y[j] for i in range(2) for j in range(2)); assert curv == 1
lam_b = F(-1, 4); curv_b = 2 * lam_b * 2; assert curv_b == -1          # at (2,2): local max
K["r4_lam"] = float(lam); K["r4_curv"] = float(curv); K["r4_pt"] = "local max"

# ---- R5  Inventory DTMC: s=0, S=2, D ~ Poisson(1) ----
pm = lambda k, l=1.0: math.exp(-l) * l ** k / math.factorial(k)
ge = lambda k, l=1.0: 1 - sum(pm(i, l) for i in range(k))
P = [[ge(2), pm(1), pm(0)], [ge(1), pm(0), 0.0], [ge(2), pm(1), pm(0)]]
assert all(abs(sum(r) - 1) < 1e-12 for r in P)
# Y = YP with y0+y1+y2 = 1: solve by power iteration
yv = [1 / 3] * 3
for _ in range(500):
    yv = [sum(yv[i] * P[i][j] for i in range(3)) for j in range(3)]
# closed form: y2 = e^-1 (y0 + y2) ; y1 = e^-1(y0 + y1 + y2) - ... verify by residual
assert max(abs(yv[j] - sum(yv[i] * P[i][j] for i in range(3))) for j in range(3)) < 1e-12
K["r5_p00"] = r4(P[0][0]); K["r5_p10"] = r4(P[1][0]); K["r5_y1"] = r4(yv[1])
K["r5_trap"] = "P(D >= 2)"

# ---- R6  Birth-death: lambda0=4, lambda1=2, mu1=2, mu2=4 ----
pi1_0 = F(4, 2); pi2_0 = pi1_0 * F(2, 4)
pi0 = 1 / (1 + pi1_0 + pi2_0); assert pi0 == F(1, 4)
K["r6_pi1"] = float(pi1_0 * pi0); K["r6_bd"] = "no"

# ---- R7  Resume vs discard: s=3, p=1, f=1, r=3 ----
s_, p_, f_, r_ = 3, 1, 1, 3
def ctmc(Q):
    n = len(Q)
    # solve pi Q = 0, sum = 1 with fractions (replace last equation by normalisation)
    M = [[F(Q[i][j]) for i in range(n)] for j in range(n)]
    M[-1] = [F(1)] * n
    rhs = [F(0)] * (n - 1) + [F(1)]
    for col in range(n):
        piv = next(r for r in range(col, n) if M[r][col] != 0)
        M[col], M[piv] = M[piv], M[col]; rhs[col], rhs[piv] = rhs[piv], rhs[col]
        for r in range(n):
            if r != col and M[r][col] != 0:
                k = M[r][col] / M[col][col]
                M[r] = [a - k * b for a, b in zip(M[r], M[col])]; rhs[r] -= k * rhs[col]
    return [rhs[i] / M[i][i] for i in range(n)]
Qres = [[-s_, s_, 0], [p_, -(p_ + f_), f_], [0, r_, -r_]]
Qdis = [[-s_, s_, 0], [p_, -(p_ + f_), f_], [r_, 0, -r_]]
pr, pd = ctmc(Qres), ctmc(Qdis)
assert pr == [F(1, 5), F(3, 5), F(1, 5)] and pd == [F(1, 3), F(1, 2), F(1, 6)]
K["r7_res"] = float(p_ * pr[1]); K["r7_dis"] = float(p_ * pd[1])

# ---- R8  Queues: lambda = 6; M/M/2 mu=4 each vs M/M/1 mu=8 ----
lmb, m, mu = F(6), 2, F(4)
rho = lmb / (m * mu)
pi0q = 1 / ((m * rho) ** m / (math.factorial(m) * (1 - rho)) + sum((m * rho) ** k / math.factorial(k) for k in range(m)))
assert pi0q == F(1, 7)
Qm = rho * (m * rho) ** m * pi0q / (math.factorial(m) * (1 - rho) ** 2); assert Qm == F(27, 14)
Lm = Qm + lmb / mu; Wm = Lm / lmb; Dm = Wm - 1 / mu
assert (Lm, Wm, Dm) == (F(24, 7), F(4, 7), F(9, 28))
mu1 = F(8)
L1, Q1, W1, D1 = lmb / (mu1 - lmb), lmb ** 2 / (mu1 * (mu1 - lmb)), 1 / (mu1 - lmb), lmb / (mu1 * (mu1 - lmb))
assert (L1, Q1, W1, D1) == (F(3), F(9, 4), F(1, 2), F(3, 8))
K["r8_wm"] = r4(Wm); K["r8_d1"] = r4(D1); K["r8_w"] = "M/M/1, mu = 8"

# ---- R9  AHP: criteria matrix, RI = 0.58; local priorities from 2x2 matrices ----
Aa = [[1, 3, 4], [1 / 3, 1, 3], [1 / 4, 1 / 3, 1]]
n = 3
cs = [sum(Aa[i][j] for i in range(n)) for j in range(n)]
w = [sum(Aa[i][j] / cs[j] for j in range(n)) / n for i in range(n)]
Aw = [sum(Aa[i][j] * w[j] for j in range(n)) for i in range(n)]
lmax = sum(Aw[i] / w[i] for i in range(n)) / n
CI = (lmax - n) / (n - 1); CR = CI / 0.58
assert CR < 0.1
loc = {"C1": 3 / 4, "C2": 1 / 3, "C3": 2 / 3}          # vendor 1 local priorities: a/(a+1), a = 3, 1/2, 2
P1 = w[0] * loc["C1"] + w[1] * loc["C2"] + w[2] * loc["C3"]
K["r9_w1"] = r4(w[0]); K["r9_cr"] = r4(CR); K["r9_loc"] = r4(loc["C2"]); K["r9_p1"] = r4(P1)
AHP = dict(cs=cs, w=w, Aw=Aw, ratios=[Aw[i] / w[i] for i in range(n)], lmax=lmax, CI=CI, CR=CR, P1=P1)

# ---- R10  Decision tree with advisor (the open retry): fav 0.70, unfav 0.10 ----
prep, prize, fee = 30, 150, 5
evwoi = max(0, F(4, 10) * prize - prep)
fav = max(0, F(7, 10) * prize - prep); unf = max(0, F(1, 10) * prize - prep)
assert F(1, 2) * F(7, 10) + F(1, 2) * F(1, 10) == F(4, 10)       # consistent prior
evwsi = F(1, 2) * fav + F(1, 2) * unf
assert (evwoi, fav, unf, evwsi) == (30, 75, 0, F(75, 2))
K["r10_evwsi"] = float(evwsi); K["r10_evsi"] = float(evwsi - evwoi); K["r10_root"] = float(max(0, evwoi, evwsi - fee))

# ---- R11  Utility: u = sqrt(x); 50/50 on $100k or $36k ----
eu = 0.5 * 10 + 0.5 * 6; CE = eu ** 2; EV = 68; RP = EV - CE
assert (eu, CE, RP) == (8.0, 64.0, 4.0)
g = lambda Fee: 0.8 * math.sqrt(100 - Fee) + 0.2 * math.sqrt(36 - Fee) - eu   # upgrade: 0.8 high
lo, hi = 0.0, 36.0
for _ in range(200):
    mid = (lo + hi) / 2
    (lo, hi) = (mid, hi) if g(mid) > 0 else (lo, mid)
K["r11_ce"] = CE; K["r11_rp"] = RP; K["r11_fee"] = round(lo, 2)

for k_, v_ in K.items(): print(f"{k_:12s} {v_}")
print("AHP worked:", {k: ([round(x, 4) for x in v] if isinstance(v, list) else round(v, 4)) for k, v in AHP.items()})

# ---------------- Compare with the page ----------------
html = PAGE.read_text(encoding="utf-8")
page_keys = json.loads(re.search(r'<script type="application/json" id="keys">(.*?)</script>', html, re.S).group(1))
bad = []
for k_, v_ in K.items():
    pv = page_keys.get(k_)
    if isinstance(v_, str):
        if pv != v_: bad.append((k_, v_, pv))
    elif pv is None or abs(pv - v_) > 1e-4: bad.append((k_, v_, pv))
extra = set(page_keys) - set(K)
used = re.findall(r'data-key="([^"]+)"', html)
if len(used) != len(set(used)): bad.append(("duplicate data-key", None, None))
if set(used) != set(K): bad.append(("data-key set != keys", sorted(set(used) ^ set(K)), None))
for opt_key in ("r3_act", "r4_pt", "r5_trap", "r6_bd", "r8_w"):
    if f'<option>{K[opt_key]}</option>' not in html: bad.append(("missing option", opt_key, K[opt_key]))
for ref in set(re.findall(r'href="(\.\./\.\./[^"#]+)', html)):
    if not (HERE / ref).resolve().exists() and "tests/" not in ref: bad.append(("missing pdf", ref, None))
for stem, pages in re.findall(r'data-pages="([^":]+):([\d,]+)"', html):
    for p in pages.split(","):
        img = HERE / "final-pages" / f"{stem}-p{int(p):03d}.jpg"
        if not img.exists(): bad.append(("missing image", str(img.name), None))
    ps = [int(p) for p in pages.split(",")]
    if ps != list(range(ps[0], ps[-1] + 1)): bad.append(("gap in range", stem, pages))

if bad or extra:
    print("FAIL", bad, "extra keys:", extra); sys.exit(1)
print(f"OK: {len(K)} keys match")
