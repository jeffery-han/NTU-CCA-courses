"""Key checker for final-gap-drill.html (topics the 2025-26 S2 paper did not test).

Recomputes every key from scratch, asserts the JSON embedded in the page matches, checks progress
keys are unique, select answers exist as options, and every pop-up image exists.

Run:  python3 final-gap-drill-check.py
"""
import itertools, json, math, re, sys
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAGE = HERE / "final-gap-drill.html"
K = {}
r4 = lambda v: round(float(v), 4)


def solve(M, v):
    """Exact Gaussian elimination."""
    n = len(v); A = [[F(x) for x in row] + [F(y)] for row, y in zip(M, v)]
    for c in range(n):
        p = next(r for r in range(c, n) if A[r][c] != 0); A[c], A[p] = A[p], A[c]
        A[c] = [x / A[c][c] for x in A[c]]
        for r in range(n):
            if r != c and A[r][c] != 0:
                f = A[r][c]; A[r] = [a - f * b for a, b in zip(A[r], A[c])]
    return [A[r][-1] for r in range(n)]


def lp_max(A, b, c, extra=()):
    """Max c.x over Ax <= b, x >= 0 (2 or 3 vars) by vertex enumeration, exact."""
    n = len(c)
    rows = [(list(map(F, a)), F(bb)) for a, bb in zip(A, b)] + list(extra)
    rows += [([F(-int(i == j)) for j in range(n)], F(0)) for i in range(n)]
    best = None
    for combo in itertools.combinations(rows, n):
        try:
            x = solve([r[0] for r in combo], [r[1] for r in combo])
        except StopIteration:
            continue
        if all(sum(a * xi for a, xi in zip(r[0], x)) <= r[1] for r in rows):
            z = sum(ci * xi for ci, xi in zip(c, x))
            if best is None or z > best[0]:
                best = (z, x)
    return best


# ---------- G1 Lagrange, two equality constraints ----------
# min x1^2 + x2^2 + x3^2  s.t.  x1 + x2 + x3 = 6,  x1 - x2 + x3 = 10
# L = f + l1 h1 + l2 h2  =>  2x + l1 a1 + l2 a2 = 0
a1, a2 = [1, 1, 1], [1, -1, 1]
def lag(b1, b2):
    # unknowns x1 x2 x3 l1 l2
    M = [[2, 0, 0, 1, 1], [0, 2, 0, 1, -1], [0, 0, 2, 1, 1], a1 + [0, 0], a2 + [0, 0]]
    return solve(M, [0, 0, 0, b1, b2])
x1, x2, x3, l1, l2 = lag(6, 10)
assert (x1, x2, x3, l1, l2) == (4, -2, 4, -2, -6)
f0 = x1 ** 2 + x2 ** 2 + x3 ** 2; assert f0 == 36
df = -l2 * F(-1, 2)                                   # alpha2: 10 -> 9.5
y = lag(6, F(19, 2)); f1 = sum(v ** 2 for v in y[:3])
assert df == -3 and abs(float(f1 - f0) - (-3)) < 0.2
K["g1_x1"] = 4.0; K["g1_l2"] = -6.0; K["g1_f"] = 36.0; K["g1_df"] = -3.0

# ---------- G2 primal simplex + labour cut ----------
z, x = lp_max([[1, 1, 2], [2, 1, 1]], [8, 10], [3, 2, 4])
assert z == 20 and x == [4, 0, 2]
S = [[F(2, 3), F(-1, 3)], [F(-1, 3), F(2, 3)]]          # rows x3, x1; columns s1, s2
CB = [4, 3]
yv = [sum(CB[i] * S[i][k] for i in range(2)) for k in range(2)]
assert yv == [F(5, 3), F(2, 3)]
assert solve([[2, 1], [1, 2]], [8, 10]) == [2, 4]      # A_B = columns of x3, x1 -> (x3, x1)
# b1 = 8 + d: x3 = 2 + 2d/3 >= 0, x1 = 4 - d/3 >= 0
dlo = F(-3)
assert 2 + F(2, 3) * dlo == 0
z_cut = lp_max([[1, 1, 2], [2, 1, 1]], [5, 10], [3, 2, 4])[0]
assert z_cut == 15 == z + yv[0] * dlo
K["g2_z"] = 20.0; K["g2_y1"] = r4(yv[0]); K["g2_cut"] = 3.0; K["g2_zcut"] = 15.0

# ---------- G3 production-inventory transportation ----------
cap, dem = [40, 50, 30], [30, 50, 40]
C = [[10 + (2 * (j - i) if j >= i else 5 * (i - j)) for j in range(3)] for i in range(3)]
assert C == [[10, 12, 14], [15, 10, 12], [20, 15, 10]]
plan = {(0, 0): 30, (0, 1): 10, (1, 1): 40, (1, 2): 10, (2, 2): 30}
assert [sum(v for (i, j), v in plan.items() if i == r) for r in range(3)] == cap
assert [sum(v for (i, j), v in plan.items() if j == q) for q in range(3)] == dem
u = [0, None, None]; v = [None] * 3
for _ in range(5):
    for (i, j) in plan:
        if u[i] is not None and v[j] is None: v[j] = C[i][j] - u[i]
        if v[j] is not None and u[i] is None: u[i] = C[i][j] - v[j]
assert u == [0, -2, -4] and v == [10, 12, 14]
red = {(i, j): C[i][j] - u[i] - v[j] for i in range(3) for j in range(3) if (i, j) not in plan}
assert min(red.values()) == 0 and red[(0, 2)] == 0      # optimal, alternative optimum
cost = sum(C[i][j] * q for (i, j), q in plan.items()); assert cost == 1240
K["g3_c31"] = 20.0; K["g3_u3"] = -4.0; K["g3_r13"] = 0.0; K["g3_cost"] = 1240.0

# ---------- G4 CTMC rate balance ----------
Q = [[-4, 4, 0], [2, -3, 1], [3, 0, -3]]
assert all(sum(r) == 0 for r in Q)
pi = solve([[Q[0][0], Q[1][0], Q[2][0]], [Q[0][1], Q[1][1], Q[2][1]], [1, 1, 1]], [0, 0, 1])
assert pi == [F(9, 25), F(12, 25), F(4, 25)]
K["g4_q11"] = -3.0; K["g4_pi0"] = 0.36; K["g4_pi2"] = 0.16; K["g4_R"] = r4(3 * pi[1]); K["g4_T1"] = 20.0
assert K["g4_R"] == 1.44

# ---------- G5 decision under uncertainty ----------
pay = {"A1": [50, 30, 10], "A2": [80, 20, -10], "A3": [40, 35, 25]}
maximin = max(pay, key=lambda a: min(pay[a])); maximax = max(pay, key=lambda a: max(pay[a]))
lap = max(pay, key=lambda a: sum(pay[a]))
best = [max(p[j] for p in pay.values()) for j in range(3)]
reg = {a: max(best[j] - p[j] for j in range(3)) for a, p in pay.items()}
mmr = min(reg, key=reg.get)
assert (maximin, maximax, lap, mmr, reg["A1"]) == ("A3", "A2", "A3", "A1", 30)
H = lambda a, c: c * max(pay[a]) + (1 - c) * min(pay[a])
switch = F(7, 15)
assert H("A2", switch) == H("A3", switch)
for c in [F(k, 100) for k in range(101)]:
    w = max(pay, key=lambda a: H(a, c))
    assert w != "A1" or H("A1", c) == max(H(a, c) for a in pay)
    if c < switch: assert w == "A3"
    if c > switch: assert w == "A2"
K["g5_lap"] = "A3"; K["g5_mmr"] = "A1"; K["g5_reg1"] = 30.0; K["g5_c"] = r4(switch)

# ---------- G6 DTMC general m, sojourn ----------
lam = 1.5; e = math.exp(-lam)                             # m = 4 watches, Poisson(1.5) weekly demand
pD = lambda k: e * lam ** k / math.factorial(k)
p40 = 1 - sum(pD(k) for k in range(4))
p01 = pD(3)                                            # state 0 restocks to 4: 4 -> 1 needs D = 3
ET = 1 / (1 - pD(0))                                   # any state 1..4 stays put only if D = 0
K["g6_p40"] = r4(p40); K["g6_p01"] = r4(p01); K["g6_ET"] = r4(ET)
assert (K["g6_p40"], K["g6_p01"], K["g6_ET"]) == (0.0656, 0.1255, 1.2872)

# ---------- G7 queue variants ----------
lam, mu, m = 24, 10, 3
r = F(lam, mu); rho = r / m
p0 = 1 / (sum(r ** k / math.factorial(k) for k in range(m)) + r ** m / (math.factorial(m) * (1 - rho)))
Qm = rho * r ** m * p0 / (math.factorial(m) * (1 - rho) ** 2)
Wm = Qm / lam + F(1, mu)
Wsep = F(1, mu - F(lam, m))
Wfast = F(1, m * mu - lam)
assert Wfast < Wm < Wsep and Wsep * 60 == 30 and Wfast * 60 == 10
N, rho1 = 3, F(lam, m * mu)
piN = rho1 ** N * (1 - rho1) / (1 - rho1 ** (N + 1))
K["g7_wsep"] = 30.0; K["g7_p0"] = r4(p0); K["g7_wm"] = r4(Wm * 60); K["g7_block"] = r4(piN)
assert K["g7_p0"] == 0.0562 and K["g7_wm"] == 12.4719 and K["g7_block"] == 0.1734

# ---------- G8 branch and bound ----------
A, b, c = [[2, 2], [3, 1]], [9, 9], [3, 2]
bound = lambda lo=(0, 0), hi=(None, None): lp_max(
    A, b, c, extra=[([F(1 if i == k else 0) for k in range(2)], F(h)) for i, h in enumerate(hi) if h is not None]
    + [([F(-1 if i == k else 0) for k in range(2)], F(-l)) for i, l in enumerate(lo) if l])
root = bound(); assert root == (F(45, 4), [F(9, 4), F(9, 4)])
n_r = bound(lo=(3, 0)); assert n_r == (9, [3, 0])                      # integer: incumbent 9
n_l = bound(hi=(2, None)); assert n_l == (11, [2, F(5, 2)])            # branch on x2
n_ll = bound(hi=(2, 2)); assert n_ll == (10, [2, 2])                   # integer: incumbent 10
n_lr = bound(lo=(0, 3), hi=(2, None)); assert n_lr == (F(21, 2), [F(3, 2), 3])
n_lrl = bound(lo=(0, 3), hi=(1, None)); assert n_lrl == (10, [1, F(7, 2)])  # bound 10 <= 10: fathom
assert bound(lo=(2, 3), hi=(2, None)) is None                           # infeasible
best_int = max((3 * x + 2 * y, (x, y)) for x in range(5) for y in range(5) if 2 * x + 2 * y <= 9 and 3 * x + y <= 9)
assert best_int[0] == 10
K["g8_root"] = 11.25; K["g8_n2"] = 10.5; K["g8_act"] = "fathom: bound"; K["g8_z"] = 10.0

# ---------- G9 KKT verification ----------
# min (x1-3)^2 + (x2-2)^2  s.t.  g = x1 + x2 - 4 <= 0
grad = lambda x: [2 * (x[0] - 3), 2 * (x[1] - 2)]
xs = [F(5, 2), F(3, 2)]
mu_ = -grad(xs)[0]
assert grad(xs)[0] + mu_ == 0 and grad(xs)[1] + mu_ == 0 and mu_ >= 0 and xs[0] + xs[1] == 4
fstar = (xs[0] - 3) ** 2 + (xs[1] - 2) ** 2; assert fstar == F(1, 2)
g2 = grad([2, 2]); assert g2[0] != g2[1]                                 # (2,2): no mu with grad f = -mu (1,1)
K["g9_mu"] = 1.0; K["g9_f"] = 0.5; K["g9_22"] = "No"; K["g9_df"] = r4(-mu_ * F(1, 5))
assert K["g9_df"] == -0.2

# ---------- G10 AHP ----------
M = [[1, 6, 2], [F(1, 6), 1, F(1, 4)], [F(1, 2), 4, 1]]
col = [sum(M[i][j] for i in range(3)) for j in range(3)]
w = [sum(M[i][j] / col[j] for j in range(3)) / 3 for i in range(3)]
Aw = [sum(M[i][j] * w[j] for j in range(3)) for i in range(3)]
lmax = sum(Aw[i] / w[i] for i in range(3)) / 3
CI = (lmax - 3) / 2; CR = CI / F(58, 100)
K["g10_w1"] = r4(w[0]); K["g10_w3"] = r4(w[2]); K["g10_lmax"] = r4(lmax); K["g10_cr"] = r4(CR)
assert CR < F(1, 10)
G10 = dict(col=col, w=w, Aw=Aw)

if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "--print":
    print(json.dumps(K)); print({k: [float(x) for x in v] for k, v in G10.items()})
    print("G7", float(p0), float(Qm), float(Wm * 60), float(piN)); sys.exit()

# ---------- compare with the page ----------
html = PAGE.read_text()
page = json.loads(re.search(r'<script type="application/json" id="keys">(.*?)</script>', html, re.S).group(1))
bad = [k for k in set(K) | set(page) if k not in K or k not in page or
       (isinstance(K[k], str) and K[k] != page[k]) or
       (not isinstance(K[k], str) and abs(float(K[k]) - float(page[k])) > 1e-4)]
fields = re.findall(r'data-key="([^"]+)"', html)
assert len(fields) == len(set(fields)), "duplicate data-key"
assert set(fields) == set(page), (set(fields) ^ set(page))
for key in [k for k, v in K.items() if isinstance(v, str)]:
    assert f'<option>{K[key]}</option>' in html, key
missing = []
for stem, pages in re.findall(r'data-pages="([^":]+):([\d,]+)"', html):
    for p in pages.split(','):
        if not (HERE / 'final-pages' / f'{stem}-p{int(p):03d}.jpg').exists():
            missing.append(f'{stem}-p{int(p):03d}.jpg')
for href in set(re.findall(r'href="(\.\./\.\./resources/[^"#]+)', html)):
    if not (HERE / href).exists():
        missing.append(href)
if bad or missing:
    print("MISMATCH", {k: (K.get(k), page.get(k)) for k in bad}, "MISSING", missing); sys.exit(1)
print(f"ok: {len(K)} keys match; {len(fields)} checks; citations present")
