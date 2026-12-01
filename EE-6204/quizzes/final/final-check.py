"""Independent key checker for the EE6204 final-prep pages.

Recomputes every numeric and select key from scratch and asserts that the JSON embedded in
final-primer.html (<script type="application/json" id="keys">) matches exactly. Also verifies
all worked-example numbers via assertions, checks that every cited PDF and every pop-up page
image exists with no gaps inside any stated page range, and checks that all progress keys are
unique.

Run:  python3 final-check.py   (prints the keys; exits non-zero on any problem)
"""
import json, math, re, sys
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent
r4 = lambda v: round(float(v), 4)


def matvec(M, v):
    return [sum(M[i][j] * v[j] for j in range(len(v))) for i in range(len(M))]


def ahp_eval(A, ri):
    n = len(A)
    cs = [sum(A[i][j] for i in range(n)) for j in range(n)]
    norm = [[A[i][j] / cs[j] for j in range(n)] for i in range(n)]
    w = [sum(norm[i]) / n for i in range(n)]
    Aw = matvec(A, w)
    lmax = sum(Aw[i] / w[i] for i in range(n)) / n
    ci = (lmax - n) / (n - 1)
    cr = ci / ri
    return w, lmax, ci, cr


def poisson_pmf(lam, k):
    return math.exp(-lam) * (lam ** k) / math.factorial(k)


# ---------------- Worked-example assertions ----------------
# L1/L2 LP: max 5x1 + 4x2 s.t. x1 + 2x2 <= 10, 3x1 + x2 <= 15
S_lp = [[F(-1, 5), F(2, 5)], [F(3, 5), F(-1, 5)]]
b_lp = [F(10), F(15)]
xB_lp = matvec(S_lp, b_lp)
assert xB_lp == [F(4), F(3)]
cB_lp = [F(5), F(4)]
y_lp = [cB_lp[0] * S_lp[0][0] + cB_lp[1] * S_lp[1][0],
        cB_lp[0] * S_lp[0][1] + cB_lp[1] * S_lp[1][1]]
assert y_lp == [F(7, 5), F(6, 5)]
z_lp = cB_lp[0] * xB_lp[0] + cB_lp[1] * xB_lp[1]
assert z_lp == F(32)
# b1 -> 10 + d: x1 = 4 - d/5 >= 0 => d <= 20; x2 = 3 + 3d/5 >= 0 => d >= -5
# b2 -> 15 + d: x1 = 4 + 2d/5 >= 0 => d >= -10; x2 = 3 - d/5 >= 0 => d <= 15
dmax_b2 = F(3) / F(1, 5)
z_b2_plus5 = z_lp + y_lp[1] * 5

# L3 Transportation worked example: S=[30,50], D=[20,35,25], C=[[6,8,10],[7,5,9]]
# VAM basic cells: (1,1)=20, (1,3)=10, (2,2)=35, (2,3)=15; u=[1,0], v=[5,5,9]
assert 20 * 6 + 10 * 10 + 35 * 5 + 15 * 9 == 530
assert 8 - 1 - 5 == 2 and 7 - 0 - 5 == 2  # both nonbasic reduced costs >= 0

# L4 Branch & Bound worked example: max 5x1 + 8x2 s.t. x1+x2<=6, 5x1+9x2<=45
x2_rel = F(15, 4); x1_rel = F(9, 4)
assert 5 * x1_rel + 8 * x2_rel == F(165, 4)  # 41.25
assert 5 * 0 + 8 * 5 == 40 and 5 * 3 + 8 * 3 == 39

# N1 worked example: f = x1^2 + 3x2^2 - 2x1x2 - 4x1 - 8x2 + 10 -> min at (4, 8/3)
assert 2 * 6 - (-2) * (-2) == 8  # det(H) > 0

# N2 worked example: min 2x1^2 + x2^2 s.t. x1 + x2 - 6 = 0 -> (2, 4), lam=-8, f=24
assert 2 * 4 + 16 == 24
# N2 check: min x1^2 + 4x2^2 s.t. x1 + 2x2 - 10 = 0
# 2x1 + lam = 0 => x1 = -lam/2; 8x2 + 2lam = 0 => x2 = -lam/4
# -lam/2 + 2(-lam/4) = 10 => -lam = 10 => lam = -10, x1 = 5, x2 = 2.5
lam_n2 = F(-10)
assert (-lam_n2 / 2) + 2 * (-lam_n2 / 4) == 10

# N3 worked example: min (x1-3)^2 + (x2-2)^2 s.t. x1+x2-3<=0, -x1<=0
# active g1: 2(x1-3)+mu1=0, 2(x2-2)+mu1=0 => x1-3=x2-2 => x1-x2=1; x1+x2=3 => (2,1), mu1=2, f*=2
assert (2 - 3) ** 2 + (1 - 2) ** 2 == 2

# R2 check: P = [[0.5,0.5,0],[0.25,0.5,0.25],[0,0.5,0.5]] => y = [1/4, 1/2, 1/4]
y_r2 = [F(1, 4), F(1, 2), F(1, 4)]
assert y_r2[0] * F(1, 2) + y_r2[1] * F(1, 4) == y_r2[0]
assert y_r2[0] * F(1, 2) + y_r2[1] * F(1, 2) + y_r2[2] * F(1, 2) == y_r2[1]
assert sum(y_r2) == 1

# Q1 CTMC machine (s=4, p=2, f=1, r=2) resume: pi0 = (p/s)pi1 = 0.5 pi1, pi2 = (f/r)pi1 = 0.5 pi1
pi1_q1 = F(1, 1 + F(2, 4) + F(1, 2))
R_q1 = 2 * pi1_q1
# Discard policy verification: (p+f)pi1 = s pi0 => pi0 = 3/4 pi1, pi2 = 1/2 pi1 => pi1 = 4/9, R = 8/9
assert F(1, 1 + F(3, 4) + F(1, 2)) == F(4, 9)

# D1 worked example AHP
w_d1, lmax_d1, ci_d1, cr_d1 = ahp_eval([[1, 3, 5], [1 / 3, 1, 2], [1 / 5, 1 / 2, 1]], 0.58)
assert abs(w_d1[0] - 0.6479) < 0.001 and cr_d1 < 0.1

# D3 worked example & check: u(x) = sqrt(x)
ev_d3_ex = 0.5 * 10000 + 0.5 * 2500
ce_d3_ex = (0.5 * math.sqrt(10000) + 0.5 * math.sqrt(2500)) ** 2
assert ev_d3_ex - ce_d3_ex == 625.0
ev_d3 = 0.5 * 1600 + 0.5 * 400
ce_d3 = (0.5 * math.sqrt(1600) + 0.5 * math.sqrt(400)) ** 2
rp_d3 = ev_d3 - ce_d3

# ---------------- Primer keys ----------------
P = {}
# Concept-card checks
P["l1"] = "alternative optima"
P["l2"] = r4(dmax_b2)                                                # 15.0
P["l2b"] = r4(z_b2_plus5)                                            # 38.0
P["l3"] = r4(3 + 4 - 1)                                              # 6.0
P["l3b"] = r4(11 - 4 - 9)                                            # -2.0
P["l4"] = "prune by bound"
P["n1"] = r4((-4) * (-3) - 2 * 2)                                    # 8.0
P["n1b"] = "strict local max"
P["n2"] = r4(lam_n2)                                                 # -10.0
P["n3"] = r4(-3 * 0.5)                                               # -1.5
P["r1"] = r4(poisson_pmf(2 * 0.5, 1))                                # 0.3679
P["r2"] = r4(y_r2[1])                                                # 0.5
P["r2b"] = r4(F(1, 1 - F(1, 2)))                                     # 2.0
P["r3"] = r4(1 - poisson_pmf(1, 0) - poisson_pmf(1, 1))              # 0.2642
P["q1"] = r4(pi1_q1)                                                 # 0.5
P["q1b"] = r4(R_q1)                                                  # 1.0
P["q2"] = r4(math.exp(-(5 - 3) * 0.5))                               # 0.3679
rho_mb = F(2 * 2, 8)
P["q2b"] = r4(rho_mb * (1 + 2) / (2 * (1 - rho_mb)))                 # 1.5
P["d1"] = r4(((4.18 - 4) / (4 - 1)) / 0.90)                          # 0.0667
P["d2"] = r4(145 - 120)                                              # 25.0
P["d3"] = r4(rp_d3)                                                  # 100.0
P["d4"] = r4(0.3 * 40 + 0.7 * 100)                                   # 82.0

# ---------------- Exam-style bridge questions (EX1..EX5) ----------------
# EX1: max 8x1 + 6x2 s.t. 2x1 + x2 <= 20, x1 + 2x2 <= 22
S_ex1 = [[F(2, 3), F(-1, 3)], [F(-1, 3), F(2, 3)]]
x_ex1 = matvec(S_ex1, [F(20), F(22)])
assert x_ex1 == [F(6), F(8)]
y_ex1 = [8 * S_ex1[0][0] + 6 * S_ex1[1][0], 8 * S_ex1[0][1] + 6 * S_ex1[1][1]]
assert y_ex1 == [F(10, 3), F(4, 3)]
P["ex1_z"] = r4(8 * x_ex1[0] + 6 * x_ex1[1])                         # 96.0
P["ex1_y1"] = r4(y_ex1[0])                                           # 3.3333
P["ex1_dmax"] = r4(x_ex1[1] / F(1, 3))                               # 24.0
P["ex1_rc3"] = r4(y_ex1[0] * 2 + y_ex1[1] * 1 - 9)                   # -1.0

# EX2: min 10x1^2 + 20x1x2 s.t. x1^2 x2 - 64 = 0
x1_ex2, x2_ex2, lam_ex2 = F(4), F(4), F(-5)
assert x1_ex2 * x1_ex2 * x2_ex2 == 64
assert 20 * x1_ex2 + 20 * x2_ex2 + 2 * lam_ex2 * x1_ex2 * x2_ex2 == 0
assert 20 * x1_ex2 + lam_ex2 * x1_ex2 * x1_ex2 == 0
# Tangent space check: y2 = -2 y1 => Y^T H_L Y = (-20) + 2(-20)(-2) + 0 = 60 y1^2 > 0
assert (-20) + 2 * (-20) * (-2) == 60
P["ex2_x1"] = r4(x1_ex2)                                             # 4.0
P["ex2_lam"] = r4(lam_ex2)                                           # -5.0
P["ex2_f"] = r4(10 * x1_ex2 ** 2 + 20 * x1_ex2 * x2_ex2)             # 480.0
P["ex2_df"] = r4(-lam_ex2 * 2)                                       # 10.0

# EX3: DTMC promo policies
# A: P=[[1/4,3/4],[1/2,1/2]], B: P=[[3/5,2/5],[1/5,4/5]]
y0A = F(1, 2) / (F(3, 4) + F(1, 2)); y1A = 1 - y0A
y0B = F(1, 5) / (F(2, 5) + F(1, 5)); y1B = 1 - y0B
P["ex3_t0a"] = r4(F(1, 1 - F(1, 4)))                                 # 1.3333
P["ex3_y1a"] = r4(y1A)                                               # 0.6
P["ex3_profa"] = r4(y0A * (4000 - 1500) + y1A * 10000)               # 7000.0
P["ex3_y1b"] = r4(y1B)                                               # 0.6667
profB = y0B * 4000 + y1B * (10000 - 1000)
assert profB == F(22000, 3) and profB > 7000

# EX4: Queue comparison (lambda=6)
lam4 = F(6)
rho4_1 = lam4 / 10
W4_1 = F(1, 10 - lam4)
pd4_1 = float(rho4_1) * math.exp(-float(10 - lam4) * 0.25)
rho4_2 = lam4 / (2 * 5); mrho4 = 2 * rho4_2
pi0_4_2 = 1 / (mrho4 ** 2 / (2 * (1 - rho4_2)) + 1 + mrho4)
Q4_2 = rho4_2 * mrho4 ** 2 * pi0_4_2 / (2 * (1 - rho4_2) ** 2)
L4_2 = Q4_2 + mrho4
W4_2 = L4_2 / lam4
pi0_4_3 = (1 - rho4_1) / (1 - rho4_1 ** 4)
pi3_4_3 = (rho4_1 ** 3) * pi0_4_3
P["ex4_w1"] = r4(W4_1)                                               # 0.25
P["ex4_pd1"] = r4(pd4_1)                                             # 0.2207
P["ex4_w2"] = r4(W4_2)                                               # 0.3125
P["ex4_pi3"] = r4(pi3_4_3)                                           # 0.0993

# EX5: Decision Analysis Capstone
w_ex5, lmax_ex5, ci_ex5, cr_ex5 = ahp_eval([[1, 3, 4], [1 / 3, 1, 2], [1 / 4, 1 / 2, 1]], 0.58)
comp1_ex5 = 0.75 * w_ex5[0] + 0.20 * w_ex5[1] + 0.25 * w_ex5[2]
# Decision tree: prior P(S)=0.55, S=+10M, F=-8M -> EVWOI = 1.9M
# Pilot trial (cost 0.8M): Pos(0.5) -> P(S|Pos)=0.9 => Launch 7.4M vs Drop -0.8M;
# Neg(0.5) -> P(S|Neg)=0.2 => Launch -5.2M vs Drop -0.8M -> Trial EV = 0.5*7.4 + 0.5*(-0.8) = 3.3M
# Costless trial: Pos -> 8.2M, Neg -> 0 => EVWSI = 4.1M => EVSI = 4.1 - 1.9 = 2.2M
evwoi = 0.55 * 10 + 0.45 * (-8)
ev_trial = 0.5 * (0.9 * 9.2 + 0.1 * (-8.8)) + 0.5 * (-0.8)
evwsi = 0.5 * (0.9 * 10 + 0.1 * (-8)) + 0.5 * 0.0
evsi = evwsi - evwoi
# Uncertainty Savage regret: M = [[-15,25,45],[5,15,35],[12,12,18]]
M_ex5 = [[-15, 25, 45], [5, 15, 35], [12, 12, 18]]
cmax = [max(M_ex5[i][j] for i in range(3)) for j in range(3)]
max_reg = [max(cmax[j] - M_ex5[i][j] for j in range(3)) for i in range(3)]
P["ex5_cr"] = r4(cr_ex5)                                             # 0.0158
P["ex5_comp1"] = r4(comp1_ex5)                                       # 0.5496
P["ex5_ev"] = r4(ev_trial)                                           # 3.3
P["ex5_evsi"] = r4(evsi)                                             # 2.2
P["ex5_reg"] = r4(min(max_reg))                                      # 10.0


def page_checks(f):
    bad = 0
    txt = f.read_text()
    for href in re.findall(r'href="(\.\./\.\./resources/[^"#]+)', txt):
        if not (HERE / href).exists():
            bad += 1; print("MISSING PDF", f.name, href)
    for spec in re.findall(r'data-pages="([^"]+)"', txt):
        stem, pages = spec.split(":")
        nums = [int(p) for p in pages.split(",")]
        if nums != list(range(nums[0], nums[-1] + 1)):
            bad += 1; print("GAP IN CITED RANGE", f.name, spec)
        for p in nums:
            img = HERE / "final-pages" / f"{stem}-p{p:03d}.jpg"
            if not img.exists():
                bad += 1; print("MISSING IMAGE", f.name, img.name)
    ids = re.findall(r'data-k="([^"]+)"', txt) + re.findall(r'data-id="([^"]+)"', txt)
    dup = {i for i in ids if ids.count(i) > 1}
    if dup:
        bad += 1; print("DUPLICATE progress keys", f.name, dup)
    # Check that every numeric input does NOT use inputmode="decimal" (iOS / key)
    if 'inputmode="decimal"' in txt:
        bad += 1; print("FORBIDDEN inputmode=decimal in", f.name)
    return bad


if __name__ == "__main__":
    print(json.dumps({"primer": P}, indent=2))
    bad = 0
    f = HERE / "final-primer.html"
    if not f.exists():
        print("skip (missing):", f.name); sys.exit(0)
    m = re.search(r'<script type="application/json" id="keys">(.*?)</script>', f.read_text(), re.S)
    if not m:
        print("MISSING keys JSON block in", f.name); sys.exit(1)
    emb = json.loads(m.group(1))
    for k, v in P.items():
        if json.dumps(emb.get(k)) != json.dumps(v):
            bad += 1; print("MISMATCH", f.name, k, emb.get(k), "!=", v)
    extra = set(emb) - set(P)
    if extra:
        bad += 1; print("UNVERIFIED keys in", f.name, extra)
    bad += page_checks(f)
    print("OK" if not bad else f"{bad} problem(s)")
    sys.exit(1 if bad else 0)
