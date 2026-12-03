"""Key checker for final-relearn-2025-26-s2.html (relearn page for the official 2025-26 S2 attempt).

Recomputes every key (official paper and the fresh retry variants) from scratch, asserts the JSON
embedded in the page matches, checks progress keys are unique and every pop-up image exists.

Run:  python3 final-relearn-2025-26-s2-check.py
"""
import json, math, re, sys
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAGE = HERE / "final-relearn-2025-26-s2.html"
K = {}


def simplex_max(A, b, c):
    """Max c.x, Ax <= b, x >= 0, b >= 0.  Returns (x, w, z, basis, Binv) with exact fractions.
    Entering: most negative bottom entry; leaving: min ratio over rows with a POSITIVE entry."""
    m, n = len(A), len(A[0])
    T = [[F(v) for v in A[i]] + [F(int(i == k)) for k in range(m)] + [F(b[i])] for i in range(m)]
    bottom = [F(-v) for v in c] + [F(0)] * m + [F(0)]
    basis = [n + i for i in range(m)]
    while True:
        j = min(range(n + m), key=lambda k: bottom[k])
        if bottom[j] >= 0:
            break
        rows = [i for i in range(m) if T[i][j] > 0]          # skip entries <= 0
        r = min(rows, key=lambda i: T[i][-1] / T[i][j])
        p = T[r][j]
        T[r] = [v / p for v in T[r]]
        for i in range(m):
            if i != r and T[i][j] != 0:
                f = T[i][j]; T[i] = [a - f * bb for a, bb in zip(T[i], T[r])]
        f = bottom[j]; bottom = [a - f * bb for a, bb in zip(bottom, T[r])]
        basis[r] = j
    x = [F(0)] * (n + m)
    for i, bv in enumerate(basis):
        x[bv] = T[i][-1]
    Binv = [row[n:n + m] for row in T]
    return x[:n], bottom[n:n + m], bottom[-1], basis, Binv


# ---------- R1  Q4 queues ----------
def mmm(lam, mu, m):
    r = F(lam, mu); rho = r / m
    p0 = 1 / (sum(r ** k / math.factorial(k) for k in range(m)) + r ** m / (math.factorial(m) * (1 - rho)))
    Q = rho * r ** m * p0 / (math.factorial(m) * (1 - rho) ** 2)
    L = Q + r
    return p0, L, Q, L / lam, Q / lam


def mm1(lam, mu):
    rho = F(lam, mu)
    return 1 - rho, rho / (1 - rho), rho ** 2 / (1 - rho), F(1, mu - lam), rho / (mu - lam)


p0, L, Q, W, D = mmm(50, 20, 3)                      # official: 3 lanes, 3 min each
assert p0 == F(4, 89) and round(float(L), 4) == 6.0112 and round(float(Q), 4) == 3.5112
assert round(float(W * 60), 2) == 7.21 and round(float(D * 60), 2) == 4.21
_, L1, Q1, W1, D1 = mm1(50, 60)                      # official: team, 1 min
assert (L1, Q1, W1 * 60, D1 * 60) == (5, F(25, 6), 6, 5)
assert L1 < L and W1 < W and Q1 > Q and D1 > D
K["r1_off_w3"] = round(float(W * 60), 4)
p0, L, Q, W, D = mmm(40, 24, 2)                      # retry: 2 officers, 2.5 min each
assert p0 == F(1, 11) and Q == F(125, 33) and L == F(60, 11)
_, L1, Q1, W1, D1 = mm1(40, 48)                      # retry: team, 1.25 min
assert W1 * 60 == F(15, 2) and D1 * 60 == F(25, 4) and L1 < L and W1 < W and Q1 > Q and D1 > D
K["r1_p0"] = round(float(p0), 4); K["r1_q2"] = round(float(Q), 4)
K["r1_w2"] = round(float(W * 60), 4); K["r1_w1"] = round(float(W1 * 60), 4)
K["r1_d1"] = round(float(D1 * 60), 4); K["r1_pick"] = "Option 2 (team)"

# ---------- R2  Q2 dual + cost range ----------
x, w, g, basis, Binv = simplex_max([[2, 1], [6, 3], [1, 4]], [4, 6, 3], [30, 20])   # official dual
assert x == [F(5, 7), F(4, 7)] and g == F(230, 7) and w == [0, F(100, 21), F(10, 7)]
assert basis == [2, 0, 1]                                                           # rows s1, w1, w2
assert Binv == [[1, F(-1, 3), 0], [0, F(4, 21), F(-1, 7)], [0, F(-1, 21), F(2, 7)]]
# new RHS = Binv (4+d, 6+d, 3+d) >= 0: each row is const + slope*d
rows = [(sum(r[k] * v for k, v in enumerate([4, 6, 3])), sum(r)) for r in Binv]
assert rows == [(2, F(2, 3)), (F(15, 21), F(1, 21)), (F(12, 21), F(5, 21))]
lo = max(-c0 / s for c0, s in rows if s > 0)
assert lo == F(-12, 5) and all(s > 0 for _, s in rows)                               # no upper limit
K["r2_off"] = float(lo)
x, w, g, basis, Binv = simplex_max([[1, 3], [1, 1], [2, 1]], [6, 4, 5], [8, 9])      # retry dual
assert x == [F(9, 5), F(7, 5)] and g == 27 and w == [2, 0, 3]                         # primal x* = (2,0,3)
assert 6 * 2 + 4 * 0 + 5 * 3 == 27
rows = [(sum(r[k] * v for k, v in enumerate([6, 4, 5])), sum(r)) for r in Binv]
lo = max(-c0 / s for c0, s in rows if s > 0)
assert lo == -2 and all(s > 0 for _, s in rows)
K["r2_dual"] = "max 8w1 + 9w2; w1 + 3w2 <= 6, w1 + w2 <= 4, 2w1 + w2 <= 5"
K["r2_w1"] = 1.8; K["r2_w2"] = 1.4; K["r2_g"] = 27.0; K["r2_dlo"] = -2.0
assert x == [F(K["r2_w1"]).limit_denominator(), F(K["r2_w2"]).limit_denominator()]


# ---------- R3  Q3 DTMC ----------
def tpm(lam):
    a = math.exp(-lam)
    return [[1 - a - lam * a, lam * a, a], [1 - a, a, 0], [1 - a - lam * a, lam * a, a]]


def steady(P):
    import itertools
    # solve y = yP, sum y = 1 by power iteration (chain is regular)
    y = [1 / 3] * 3
    for _ in range(2000):
        y = [sum(y[i] * P[i][j] for i in range(3)) for j in range(3)]
    return y


def step(v, P, n):
    for _ in range(n):
        v = [sum(v[i] * P[i][j] for i in range(3)) for j in range(3)]
    return v


a = math.exp(-0.5)
P = tpm(0.5)
y = steady(P)
closed = [2 * (1 - a) ** 2 / (2 - a), a / (2 - a), 2 * a * (1 - a) / (2 - a)]
assert all(abs(u - v) < 1e-12 for u, v in zip(y, closed))
v1 = step([0, 1, 0], P, 1); v2 = step([0, 1, 0], P, 2); v3 = step([0, 1, 0], P, 3)
assert round(v3[2], 3) == 0.311
K["r3_off_pi0"] = round(y[0], 4); K["r3_off_c"] = round(v3[2], 4)
OFF3 = [v1, v2, v3]
LAM = 0.4                                              # retry: lambda = 0.4 per month
a1 = math.exp(-LAM)
P1 = tpm(LAM)
y1 = steady(P1)
u = 1 / (1 + LAM * a1 / (1 - a1))                       # u = pi0 + pi2
assert all(abs(p - q) < 1e-12 for p, q in zip(y1, [u * (1 - a1), u * LAM * a1 / (1 - a1), u * a1]))
R3S = [step([0, 1, 0], P1, n) for n in (1, 2, 3)]
K["r3_pi0"] = round(y1[0], 4); K["r3_pi1"] = round(y1[1], 4); K["r3_3s"] = round(R3S[2][1], 4)

# ---------- R4  Q5 decision tree + utility ----------
office = 0.4 * (16 - 8) + 0.6 * (21 - 8)
night = 0.5 * (14 - 6) + 0.5 * (19 - 6)
no_p = 0.3 * (17 - 9) + 0.7 * (22 - 9)
with_p0 = 0.35 * (24 - 9) + 0.65 * (28 - 9)           # before the fee y
assert (round(office, 4), round(night, 4), round(no_p, 4), round(with_p0, 4)) == (11, 10.5, 11.5, 17.6)
K["r4_off_y"] = round(with_p0 - max(office, night, no_p), 4)
assert K["r4_off_y"] == 6.1
K["r4_off_beta"] = round(8400 - (2 * math.sqrt(6600) - math.sqrt(8400)) ** 2, 1)
assert K["r4_off_beta"] == 3383.2
siteP = 0.5 * (12 - 5) + 0.5 * (16 - 5)
siteQ = 0.4 * (11 - 4) + 0.6 * (14 - 4)
r_no = 0.5 * (14 - 6) + 0.5 * (18 - 6)
r_with0 = 0.4 * (18 - 6) + 0.6 * (22 - 6)             # before fee
assert (round(siteP, 4), round(siteQ, 4), round(r_no, 4), round(r_with0, 4)) == (9, 8.8, 10, 14.4)
K["r4_ev"] = round(r_with0 - 3, 4)                     # fee 3
K["r4_y"] = round(r_with0 - max(siteP, siteQ, r_no), 4)
assert K["r4_ev"] == 11.4 and K["r4_y"] == 4.4 and round(r_with0 - max(siteP, siteQ), 4) == 5.4
K["r4_alt"] = "Site R without partner"
eu1 = 0.1 * math.sqrt(2100) + 0.9 * math.sqrt(4100)
beta = 3600 - (2 * math.sqrt(2100) - 60) ** 2
eu2 = 0.1 * (0.5 * 60 + 0.5 * math.sqrt(3600 - beta)) + 0.9 * math.sqrt(4100)
assert abs(eu1 - eu2) < 1e-9
K["r4_beta"] = round(beta, 1)

# ---------- R5  Q1 graphical + ratio test ----------
# official: max 100x1 + 110x2, 60x1 + 50x2 <= 600, x1 - x2 <= 2
ix = (F(70, 11), F(48, 11))
assert 60 * ix[0] + 50 * ix[1] == 600 and ix[0] - ix[1] == 2
corners = {(0, 0): 0, (2, 0): 200, ix: 100 * ix[0] + 110 * ix[1], (0, 12): 1320}
assert max(corners.values()) == 1320 and corners[ix] == F(12280, 11)
x, w, z, basis, _ = simplex_max([[60, 50], [1, -1]], [600, 2], [100, 110])
assert x == [0, 12] and z == 1320
K["r5_off_x1"] = round(float(ix[0]), 4); K["r5_off_zi"] = round(float(corners[ix]), 4)
# retry: max 5x1 + 4x2, 3x1 + 2x2 <= 18, -x1 + x2 <= 2
x, w, z, basis, _ = simplex_max([[3, 2], [-1, 1]], [18, 2], [5, 4])
assert x == [F(14, 5), F(24, 5)] and z == F(166, 5)
K["r5_row"] = "Row 1: ratio 18/3 = 6"
K["r5_a22"] = round(5 / 3, 4)                           # x2 entry of row 2 after first pivot
K["r5_x1"] = 2.8; K["r5_z"] = 33.2
cr = {(0, 0): 0, (6, 0): 30, (F(14, 5), F(24, 5)): F(166, 5), (0, 2): 8}
assert max(cr.values()) == F(166, 5)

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
    assert f'<option>{K[key]}</option>' in html.replace('&lt;', '<').replace('&gt;', '>'), key
missing = []
for stem, pages in re.findall(r'data-pages="([^":]+):([\d,]+)"', html):
    for p in pages.split(','):
        f = HERE / 'final-pages' / f'{stem}-p{int(p):03d}.jpg'
        if not f.exists():
            missing.append(f.name)
for href in set(re.findall(r'href="(\.\./\.\./resources/[^"#]+)', html)):
    if not (HERE / href).exists():
        missing.append(href)
if bad or missing:
    print("MISMATCH", {k: (K.get(k), page.get(k)) for k in bad}, "MISSING", missing)
    sys.exit(1)
print(f"ok: {len(K)} keys match; {len(fields)} checks; citations present")
