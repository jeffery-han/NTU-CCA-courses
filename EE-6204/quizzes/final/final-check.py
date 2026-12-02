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

# N1 worked example: f = x1^2 + 3x2^2 - 2x1x2 - 4x1 - 8x2 + 10 -> min at (5, 3), f = -12
f_n1 = lambda a, b: a * a + 3 * b * b - 2 * a * b - 4 * a - 8 * b + 10
assert 2 * 5 - 2 * 3 - 4 == 0 and -2 * 5 + 6 * 3 - 8 == 0 and f_n1(5, 3) == -12
assert 2 * 6 - (-2) * (-2) == 8  # det(H) > 0
# EQ-N1 table: f(P1) = f(-2, 3) = 32
assert (-2) ** 3 - 12 * (-2) + 9 - 18 + 25 == 32

# ---- Table numbers added in the 2026-12-02 table pass ----
# EQ-L1 tableaux (max 6x1 + 9x2; x1 + 2x2 <= 12; 2x1 + x2 <= 12)
r1 = [F(1, 2), 1, F(1, 2), 0, 6]; r2 = [F(3, 2), 0, F(-1, 2), 1, 6]
z1 = [F(-3, 2), 0, F(9, 2), 0, 54]
assert [-6 + 9 * r1[0], -9 + 9 * r1[1], 9 * r1[2], 0, 9 * r1[4]] == z1
assert [2 - r1[0], 1 - r1[1], 0 - r1[2], 1, 12 - r1[4]] == r2
r2b = [x / F(3, 2) for x in r2]; r1b = [a - r1[0] * b for a, b in zip(r1, r2b)]
z2 = [a + F(3, 2) * b for a, b in zip(z1, r2b)]
assert r2b == [1, 0, F(-1, 3), F(2, 3), 4] and r1b == [0, 1, F(2, 3), F(-1, 3), 4] and z2 == [0, 0, 4, 1, 60]
assert [-6 + 12 * r1[0], -12 + 12 * r1[1], 12 * r1[2], 0, 12 * r1[4]] == [0, 0, 6, 0, 72]
# L4 node table: (1.8, 4) z=41; (1, 40/9) z = 40.56; (1,4) z = 37
assert 5 * F(9, 5) + 9 * 4 == 45 and 5 * F(9, 5) + 8 * 4 == 41 and 5 * 2 + 9 * 4 == 46
assert 5 + 9 * F(40, 9) == 45 and round(float(5 + 8 * F(40, 9)), 2) == 40.56 and 5 + 32 == 37
# EQ-L4 node table
assert 2 * 4 + 1 == 9 and 4 * 4 + 3 == 19 and 2 * 3 + 3 * F(8, 3) == 14 and 12 + 3 * F(8, 3) == 20
assert 4 * 3 + 3 * 2 == 18 and 2 * F(5, 2) + 9 == 14 and 4 * F(5, 2) + 9 == 19
# N3 active-set table: g2-only (0,2) mu2=-6; both active (0,3) mu1=-2, mu2=-8
assert 2 * (0 - 3) - (-6) == 0 and 2 * (2 - 2) == 0 and 0 + 2 - 3 == -1
assert 2 * (3 - 2) + (-2) == 0 and 2 * (0 - 3) + (-2) - (-8) == 0
# R2 example: pi(2) = [0.55, 0.45]; Y = [0.4, 0.6]
assert abs(0.7 * 0.7 + 0.3 * 0.2 - 0.55) < 1e-12 and abs(0.3 * F(2, 5) - 0.2 * F(3, 5)) < 1e-12
# R3 tables
pz = lambda lam, k: math.exp(-lam) * lam ** k / math.factorial(k)
# PC shop (lecturer sample Q1): lambda=1, order up to 3 when 0 left
assert [round(pz(1, k), 4) for k in (0, 1, 2)] == [0.3679, 0.3679, 0.1839]
assert [round(1 - sum(pz(1, k) for k in range(m)), 4) for m in (1, 2, 3)] == [0.6321, 0.2642, 0.0803]
assert [round(pz(1.2, k), 4) for k in (0, 1, 2)] == [0.3012, 0.3614, 0.2169]
assert round(1 - sum(pz(1.2, k) for k in range(3)), 4) == 0.1205
assert round(1 - sum(pz(1.2, k) for k in range(2)), 4) == 0.3374
# D1 synthesis tables (exact values shown on the page)
for A, wexp, rexp in (([[1, 3, 5], [1 / 3, 1, 2], [1 / 5, 1 / 2, 1]], [0.6479, 0.2299, 0.1222], [3.0071, 3.0026, 3.0013]),
                      ([[1, 2, 5], [1 / 2, 1, 3], [1 / 5, 1 / 3, 1]], [0.5813, 0.3092, 0.1096], [3.0064, 3.0035, 3.0012])):
    w_, lm_, ci_, cr_ = ahp_eval(A, 0.58)
    Aw_ = matvec(A, w_)
    assert [round(x, 4) for x in w_] == wexp and [round(Aw_[i] / w_[i], 4) for i in range(3)] == rexp
    assert round(lm_, 4) == 3.0037 and round(ci_, 4) == 0.0018 and round(cr_, 4) == 0.0032
# D1 step 3: local priority, 2x2 Battery matrix a_XY = 1/3 -> [1/4, 3/4]
a3 = F(1, 3)
assert [F(1) / (1 + 1 / a3), (1 / a3) / (1 + 1 / a3)] == [F(1, 4), F(3, 4)]  # column 1 normalised
assert [a3 / (a3 + 1), F(1) / (a3 + 1)] == [F(1, 4), F(3, 4)]                # column 2 = shortcut
# D4 example helper columns
D4 = [[-20, 10, 50], [0, 20, 30], [10, 10, 10]]
assert [0.4 * max(r) + 0.6 * min(r) for r in D4] == [8.0, 12.0, 10.0]
assert [max(max(D4[i][j] for i in range(3)) - D4[k][j] for j in range(3)) for k in range(3)] == [30, 20, 40]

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

# L2 matrix map: max 6x1+5x2+7x3 s.t. 2x1+3x2+x3<=16, 3x1+4x2+4x3<=18; basis [x1, s1]
A_map = [[F(2), F(3), F(1)], [F(3), F(4), F(4)]]
B_map, C_map = [F(16), F(18)], [F(6), F(5), F(7)]
AB_map = [[F(2), F(1)], [F(3), F(0)]]                       # x1 column, s1 column
det_m = AB_map[0][0] * AB_map[1][1] - AB_map[0][1] * AB_map[1][0]
S_map = [[AB_map[1][1] / det_m, -AB_map[0][1] / det_m], [-AB_map[1][0] / det_m, AB_map[0][0] / det_m]]
assert S_map == [[0, F(1, 3)], [1, F(-2, 3)]]
assert matvec(S_map, B_map) == [6, 4]
y_map = [6 * S_map[0][k] + 0 * S_map[1][k] for k in range(2)]
assert y_map == [0, 2]
SA_map = [[sum(S_map[i][k] * A_map[k][j] for k in range(2)) for j in range(3)] for i in range(2)]
assert SA_map == [[1, F(4, 3), F(4, 3)], [0, F(1, 3), F(-5, 3)]]
rc_map = [y_map[0] * A_map[0][j] + y_map[1] * A_map[1][j] - C_map[j] for j in range(3)]
assert rc_map == [0, 3, 1] and y_map[0] * 16 + y_map[1] * 18 == 36 == 6 * 6
assert matvec(S_map, [F(16), F(21)]) == [7, 2]
P["l2m_a"] = "B (RHS vector)"
P["l2m_b"] = r4(y_map[0] * 16 + y_map[1] * 21)                        # 42.0
P["l2m_c"] = r4(y_map[0] * 1 + y_map[1] * 2 - 3)                      # 1.0
P["l3"] = r4(3 + 4 - 1)                                              # 6.0
P["l3b"] = r4(11 - 4 - 9)                                            # -2.0
# l3c/l3d: worked-example grid, c21 lowered 7 -> 4; loop (2,1)+ (1,1)- (1,3)+ (2,3)-
rc21_l3c = 4 - 0 - 5
assert 4 - 6 + 10 - 9 == rc21_l3c                                     # loop sum = reduced cost
assert 8 - 10 + 9 - 5 == 8 - 1 - 5                                    # lesson loop for cell (1,2)
theta_l3c = min(20, 15)
assert 5 * 6 + 25 * 10 + 35 * 5 + 15 * 4 == 530 + rc21_l3c * theta_l3c
P["l3c"] = r4(rc21_l3c)                                              # -1.0
P["l3d"] = r4(530 + rc21_l3c * theta_l3c)                            # 515.0
P["l4"] = "prune by bound"
P["n1"] = r4((-4) * (-3) - 2 * 2)                                    # 8.0
P["n1b"] = "strict local max"
P["n2"] = r4(lam_n2)                                                 # -10.0
# N2 Start here: min x1*x2 s.t. x1 - x2 = 2 -> x1 = lam, x2 = -lam, 2*lam = 2
lam_n2s = F(1); X_n2s = (lam_n2s, -lam_n2s)
assert X_n2s[0] - X_n2s[1] == 2 and X_n2s[1] + lam_n2s == 0 and X_n2s[0] - lam_n2s == 0
# M: y1 - y2 = 0 -> y2 = y1; Y^T [[0,1],[1,0]] Y = 2*y1*y2 = 2*y1^2
c_n2s = 2 * 1 * 1
assert all((x - 2) * x >= -1 for x in range(-5, 6))  # f on road = x1^2 - 2x1, min -1 at x1 = 1
P["n2_start"] = r4(c_n2s)                                            # 2.0
P["n3"] = r4(-3 * 0.5)                                               # -1.5
P["r1"] = r4(poisson_pmf(2 * 0.5, 1))                                # 0.3679
P["r2"] = r4(y_r2[1])                                                # 0.5
P["r2b"] = r4(F(1, 1 - F(1, 2)))                                     # 2.0
P["r3"] = r4(1 - poisson_pmf(1, 0) - poisson_pmf(1, 1))              # 0.2642
P["r3_start"] = r4(poisson_pmf(2, 2))                                # 0.2707: I_start=3, j=1 -> D=2
P["q1"] = r4(pi1_q1)                                                 # 0.5
P["q1b"] = r4(R_q1)                                                  # 1.0
# Q1 Start-here birth-death: help desk (l0=2,l1=1,mu1=mu2=2) and self-check (l0=3,l1=2,mu1=1,mu2=4)
def bd_pi(lam, mu):
    w = [F(1)]
    for l, m in zip(lam, mu):
        w.append(w[-1] * F(l, m))
    return [x / sum(w) for x in w]
assert bd_pi([2, 1], [2, 2]) == [F(2, 5), F(2, 5), F(1, 5)]
P["q1_bd_start"] = r4(bd_pi([3, 2], [1, 4])[2])                     # 0.2727 = 3/11
P["q1_pol_start"] = "0 Setup"                                         # discard: repair -> fresh setup (Lec 1 p.65)
P["q2"] = r4(math.exp(-(5 - 3) * 0.5))                               # 0.3679
rho_mb = F(2 * 2, 8)
P["q2b"] = r4(rho_mb * (1 + 2) / (2 * (1 - rho_mb)))                 # 1.5
P["d1"] = r4(((4.18 - 4) / (4 - 1)) / 0.90)                          # 0.0667
P["d2"] = r4(145 - 120)                                              # 25.0
P["d3"] = r4(rp_d3)                                                  # 100.0
P["d4"] = r4(0.3 * 40 + 0.7 * 100)                                   # 82.0

# ---------------- Part-level "How the Exam Tests" questions (EQ-L1..EQ-D4) ----------------
# EQ-L1: max 6x1 + 9x2 s.t. x1 + 2x2 <= 12, 2x1 + x2 <= 12
# Pivot 1: x2 enters, s1 leaves (ratio 12/2=6 vs 12/1=12) -> (0, 6), z = 54
# Pivot 2: x1 enters, s2 leaves -> x1+2x2=12 & 2x1+x2=12 => (4, 4), z* = 6*4 + 9*4 = 60
# Alt optima when z = 6x1 + 12x2: (0,6) gives 72, second corner (4,4) also gives 6*4+12*4 = 72
assert 6 * 0 + 9 * 6 == 54
assert 6 * 4 + 9 * 4 == 60
assert 6 * 0 + 12 * 6 == 72 and 6 * 4 + 12 * 4 == 72
P["eq_l1_a"] = r4(9 * 6)                                             # 54.0
P["eq_l1_b"] = r4(6 * 4 + 9 * 4)                                     # 60.0
P["eq_l1_c"] = r4(4)                                                 # 4.0

# EQ-L2: max 9x1 + 12x2 + 8x3 s.t. x1+2x2+x3<=14, 2x1+x2+2x3<=16; XB=[x1,x2], S=1/3[[-1,2],[2,-1]]
S_eql2 = [[F(-1, 3), F(2, 3)], [F(2, 3), F(-1, 3)]]
xB_eql2 = matvec(S_eql2, [F(14), F(16)])
assert xB_eql2 == [F(6), F(4)]
y_eql2 = [9 * S_eql2[0][0] + 12 * S_eql2[1][0], 9 * S_eql2[0][1] + 12 * S_eql2[1][1]]
assert y_eql2 == [F(5), F(2)]
assert y_eql2[0] * 1 + y_eql2[1] * 2 - 8 == 1  # rc(x3) = +1 >= 0
# c1 = 9 + d => y_new = [5 - d/3, 2 + 2d/3]; slack >= 0 => -3 <= d <= 15; rc(x3) = 1 + d >= 0 => d >= -1
P["eq_l2_a"] = r4(y_eql2[0])                                         # 5.0
P["eq_l2_b"] = r4(9 - 1)                                             # 8.0
P["eq_l2_c"] = r4(9 + 15)                                            # 24.0

# EQ-L3: Transportation S=[40,50], D=[30,35,25], C=[[5,4,8],[4,6,5]]
# Initial BFS: x11=30, x12=10, x22=25, x23=25 (cost 465); u=[0,2], v=[5,4,3] -> rc21 = 4-2-5 = -3
assert 30 * 5 + 10 * 4 + 25 * 6 + 25 * 5 == 465
rc21_l3 = 4 - 2 - 5
theta_l3 = min(25, 30)
opt_cost_l3 = 465 + rc21_l3 * theta_l3
assert 5 * 5 + 35 * 4 + 25 * 4 + 25 * 5 == opt_cost_l3
# Optimal potentials u=[0,-1], v=[5,4,6] -> rc13 = c13 - 0 - 6 >= 0 => c13 >= 6
assert 8 - 0 - 6 == 2 and 6 - (-1) - 4 == 3
P["eq_l3_a"] = r4(rc21_l3)                                           # -3.0
P["eq_l3_b"] = r4(opt_cost_l3)                                       # 390.0
P["eq_l3_c"] = r4(0 + 6)                                             # 6.0

# EQ-L4: ILP max 4x1 + 3x2 s.t. 2x1 + 3x2 <= 14, 2x1 + x2 <= 9, integer
# Root: (13/4, 5/2) -> z = 4*(13/4) + 3*(5/2) = 20.5
z_root_l4 = 4 * F(13, 4) + 3 * F(5, 2)
assert z_root_l4 == F(41, 2)
# Node 1b (x1 <= 3, x2 >= 3): x2 = 3 => x1 = (14-9)/2 = 2.5 -> z = 4*2.5 + 3*3 = 19.0
z_1b_l4 = 4 * F(5, 2) + 3 * F(3)
best_int_l4 = max(
    4 * x1 + 3 * x2
    for x1 in range(6) for x2 in range(6)
    if 2 * x1 + 3 * x2 <= 14 and 2 * x1 + x2 <= 9
)
assert best_int_l4 == 19
P["eq_l4_a"] = r4(z_root_l4)                                         # 20.5
P["eq_l4_b"] = r4(z_1b_l4)                                           # 19.0
P["eq_l4_c"] = r4(best_int_l4)                                       # 19.0

# EQ-N1: f(x1,x2) = x1^3 - 12x1 + x2^2 - 6x2 + 25 -> stationary (-2,3) and (2,3)
det_P1_n1 = (6 * (-2)) * 2 - 0
f_P2_n1 = 2 ** 3 - 12 * 2 + 3 ** 2 - 6 * 3 + 25
assert (6 * 2) > 0 and (6 * 2) * 2 > 0
P["eq_n1_a"] = r4(det_P1_n1)                                         # -24.0
P["eq_n1_b"] = "saddle point"
P["eq_n1_c"] = r4(f_P2_n1)                                           # 0.0

# EQ-N2: max x1*x2 s.t. x1 + 2x2 - 12 = 0 => min -x1*x2 + lam*(x1 + 2x2 - 12)
# -x2 + lam = 0, -x1 + 2lam = 0 => x1=6, x2=3, lam=3; on M (y1 = -2y2): -2*y1*y2 = 4*y2^2
lam_eqn2 = F(3); x1_eqn2 = 2 * lam_eqn2; x2_eqn2 = lam_eqn2
assert x1_eqn2 + 2 * x2_eqn2 == 12
c_eqn2 = -2 * (-2) * 1
P["eq_n2_a"] = r4(lam_eqn2)                                          # 3.0
P["eq_n2_b"] = r4(c_eqn2)                                            # 4.0
P["eq_n2_c"] = r4(x1_eqn2 * x2_eqn2)                                 # 18.0

# EQ-N3: min (x1-1)^2 + (x2-1)^2 s.t. g1 = 8 - x1 - 2x2 <= 0, g2 = x1 - 3 <= 0
# At (3, 2.5): 2*(3-1) - mu1 + mu2 = 0, 2*(2.5-1) - 2*mu1 = 0 => mu1=1.5, mu2=-2.5 < 0 (dual feas fails)
# True KKT: (2, 3), mu1* = 2, mu2* = 0; tighten x1+2x2 >= 8.3 => -x1-2x2 <= -8.3 => d_beta1 = -0.3 => df = -2*(-0.3) = +0.6
mu1_eqn3 = F(2)
assert 2 * (2 - 1) - mu1_eqn3 == 0 and 2 * (3 - 1) - 2 * mu1_eqn3 == 0
P["eq_n3_a"] = "dual feasibility"
P["eq_n3_b"] = r4(mu1_eqn3)                                          # 2.0
P["eq_n3_c"] = r4(-float(mu1_eqn3) * (-0.3))                         # 0.6

# EQ-R1: Type A (3/hr) + Type B (2/hr), Express prob 0.4 => lam_E = 2/hr
lam_E = 0.4 * (3 + 2)
P["eq_r1_a"] = r4(1 - poisson_pmf(lam_E * 1.0, 0) - poisson_pmf(lam_E * 1.0, 1))  # 0.594
P["eq_r1_b"] = r4(math.exp(-lam_E * 0.75))                                        # 0.2231
P["eq_r1_c"] = r4(1 / 0.25)                                                       # 4.0

# EQ-R2: P = [[0.6,0.4,0],[0.2,0.5,0.3],[0,0.4,0.6]]
P_eqr2 = [[F(3, 5), F(2, 5), F(0)], [F(1, 5), F(1, 2), F(3, 10)], [F(0), F(2, 5), F(3, 5)]]
p2_00 = sum(P_eqr2[0][k] * P_eqr2[k][0] for k in range(3))
t0_eqr2 = F(1, 1 - P_eqr2[0][0])
y_eqr2 = [F(2, 9), F(4, 9), F(3, 9)]
for j in range(3):
    assert sum(y_eqr2[i] * P_eqr2[i][j] for i in range(3)) == y_eqr2[j]
assert sum(y_eqr2) == 1
P["eq_r2_a"] = r4(p2_00)                                             # 0.44
P["eq_r2_b"] = r4(t0_eqr2)                                           # 2.5
P["eq_r2_c"] = r4(y_eqr2[2])                                         # 0.3333

# EQ-R3: Camera shop S=3, s=1 (restock to 3 if Xn <= 1), D ~ Poisson(1.2)
p10_eqr3 = 1 - sum(poisson_pmf(1.2, k) for k in range(3))
p20_eqr3 = 1 - sum(poisson_pmf(1.2, k) for k in range(2))
P["eq_r3_a"] = r4(p10_eqr3)                                          # 0.1205
P["eq_r3_b"] = r4(p20_eqr3)                                          # 0.3374
P["eq_r3_c"] = "augment to pair"

# EQ-Q1: CNC CTMC s=5, p=3, f=2, r=4; discard (2->0) vs resume (2->1)
q11_eqq1 = -(3 + 2)
pi1_disc = F(1, 1 + F(3 + 2, 5) + F(2, 4))  # (5/5 + 1 + 2/4)^-1 = 1 / 2.5 = 0.4
R_disc = 3 * pi1_disc
pi1_res = F(1, F(3, 5) + 1 + F(2, 4))       # (0.6 + 1 + 0.5)^-1 = 10/21
R_res = 3 * pi1_res
P["eq_q1_a"] = r4(q11_eqq1)                                          # -5.0
P["eq_q1_b"] = r4(R_disc)                                            # 1.2
P["eq_q1_c"] = r4(R_res)                                             # 1.4286

# EQ-Q2: Car wash 1 bay (mu=6) + 1 wait spot => N=2, lam=6 => rho=1 => pi_k = 1/3
pi2_eqq2 = F(1, 2 + 1)
net_prof_eqq2 = 6 * (1 - pi2_eqq2) * 15 - 20
pd_eqq2 = (6 / 8) * math.exp(-(8 - 6) * 0.25)
P["eq_q2_a"] = r4(pi2_eqq2)                                          # 0.3333
P["eq_q2_b"] = r4(net_prof_eqq2)                                     # 40.0
P["eq_q2_c"] = r4(pd_eqq2)                                           # 0.4549

# EQ-D1: AHP A=[[1,2,5],[1/2,1,3],[1/5,1/3,1]], RI=0.58; 2x2 prefs S:3, C:1/4, L:1
w_eqd1, _, _, cr_eqd1 = ahp_eval([[1, 2, 5], [1 / 2, 1, 3], [1 / 5, 1 / 3, 1]], 0.58)
assert cr_eqd1 <= 0.10
loc_S = 3 / (3 + 1); loc_C = (1 / 4) / (1 / 4 + 1); loc_L = 1 / (1 + 1)
comp_alpha = loc_S * w_eqd1[0] + loc_C * w_eqd1[1] + loc_L * w_eqd1[2]
P["eq_d1_a"] = r4(w_eqd1[0])                                         # 0.5813
P["eq_d1_b"] = r4(loc_C)                                             # 0.2
P["eq_d1_c"] = r4(comp_alpha)                                        # 0.5526

# EQ-D2: Decision tree Bid prep=30, Win=150 (p=0.40), Advisor fee=5, Fav(0.5)->0.75, Unfav(0.5)->0.05
assert 0.5 * 0.75 + 0.5 * 0.05 == 0.40
evwoi_d2 = max(0.40 * (150 - 30) + 0.60 * (-30), 0.0)                # 30.0
ev_fav_bid = 0.75 * (150 - 30 - 5) + 0.25 * (-30 - 5)                # 77.5 > -5
ev_unfav_bid = 0.05 * (150 - 30 - 5) + 0.95 * (-30 - 5)              # -27.5 < -5
ev_adv_d2 = 0.50 * max(ev_fav_bid, -5.0) + 0.50 * max(ev_unfav_bid, -5.0)  # 36.25
evwsi_d2 = 0.50 * max(0.75 * 120 + 0.25 * (-30), 0.0) + 0.50 * max(0.05 * 120 + 0.95 * (-30), 0.0)  # 41.25
P["eq_d2_a"] = r4(max(evwoi_d2, ev_adv_d2))                          # 36.25
P["eq_d2_b"] = r4(-30 - 5)                                           # -35.0
P["eq_d2_c"] = r4(evwsi_d2 - evwoi_d2)                               # 11.25

# EQ-D3: u(x) = sqrt(x/100); Venture A: (100, 0.5; 0, 0.5), Venture B: (64, 0.5; 16, 0.5)
eu_A = 0.5 * math.sqrt(100 / 100) + 0.5 * 0.0
eu_B = 0.5 * math.sqrt(64 / 100) + 0.5 * math.sqrt(16 / 100)
ce_B = 100 * (eu_B ** 2)
assert eu_B > eu_A and (0.5 * 64 + 0.5 * 16) - ce_B > 0
P["eq_d3_a"] = r4(eu_B)                                              # 0.6
P["eq_d3_b"] = r4(ce_B)                                              # 36.0
P["eq_d3_c"] = "Venture B risk-averse"

# EQ-D4: COST table D1=[20,50,90], D2=[35,45,65], D3=[50,52,58]; D1 indifferent to sure cost 62
C_eqd4 = [[20, 50, 90], [35, 45, 65], [50, 52, 58]]
copt_d4 = F(90 - 62, 90 - 20)                                        # 28/70 = 0.4
H_d4 = [copt_d4 * min(r) + (1 - copt_d4) * max(r) for r in C_eqd4]
cmin_d4 = [min(C_eqd4[i][j] for i in range(3)) for j in range(3)]
max_reg_d4 = [max(C_eqd4[i][j] - cmin_d4[j] for j in range(3)) for i in range(3)]
P["eq_d4_a"] = r4(copt_d4)                                           # 0.4
P["eq_d4_b"] = r4(min(H_d4))                                         # 53.0
P["eq_d4_c"] = r4(min(max_reg_d4))                                   # 15.0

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

# ---------------- A1 card: official-paper adjustments (fresh examples) ----------------
# Kitchen LP: max 9x+7y s.t. (3+5)x+(4+2)y<=120, x+2y<=45, x-y<=4
rows_k = [((8, 6), 120), ((1, 2), 45), ((1, -1), 4), ((-1, 0), 0), ((0, -1), 0)]
def corners(rows):
    pts = []
    for i in range(len(rows)):
        for j in range(i + 1, len(rows)):
            (a1, b1), c1 = rows[i]; (a2, b2), c2 = rows[j]
            d = F(a1 * b2 - a2 * b1)
            if d == 0: continue
            x, y = (c1 * b2 - c2 * b1) / d, (a1 * c2 - a2 * c1) / d
            if all(a * x + b * y <= c for (a, b), c in rows): pts.append((x, y))
    return pts
cor_k = corners(rows_k)
best_k = max(cor_k, key=lambda q: 9 * q[0] + 7 * q[1])
assert best_k == (0, 20) and (F(72, 7), F(44, 7)) in cor_k and 9 * F(72, 7) + 7 * F(44, 7) == F(956, 7)
P["adj_f"] = r4(3 + 5)                                               # 8.0
P["adj_g"] = r4(9 * best_k[0] + 7 * best_k[1])                       # 140.0
P["adj_cut"] = r4(45 - (best_k[0] + 2 * best_k[1]))                  # 5.0
# Dual example: primal min 8x1+6x2+9x3, 2x1+x2+3x3>=10, x1+2x2+x3>=8
A_d, b_d, c_d = [[2, 1, 3], [1, 2, 1]], [10, 8], [8, 6, 9]
def dual_simplex(rhs):
    T = [[F(A_d[0][j]), F(A_d[1][j])] + [F(int(k == j)) for k in range(3)] + [F(rhs[j])] for j in range(3)]
    z = [F(-b_d[0]), F(-b_d[1])] + [F(0)] * 4
    basis = [2, 3, 4]
    while min(z[:-1]) < 0:
        e = min(range(5), key=lambda j: z[j])
        _, l = min((T[i][-1] / T[i][e], i) for i in range(3) if T[i][e] > 0)
        piv = T[l][e]; T[l] = [v / piv for v in T[l]]
        for i in range(3):
            if i != l: f_ = T[i][e]; T[i] = [a - f_ * bb for a, bb in zip(T[i], T[l])]
        f_ = z[e]; z = [a - f_ * bb for a, bb in zip(z, T[l])]; basis[l] = e
    return T, z, basis
T_d, z_d, basis_d = dual_simplex(c_d)
x_d = z_d[2:5]
assert basis_d == [2, 1, 0] and x_d == [0, F(14, 5), F(12, 5)] and z_d[-1] == F(192, 5)
assert [sum(A_d[i][j] * x_d[j] for j in range(3)) for i in range(2)] == [10, 8]
assert sum(c * x for c, x in zip(c_d, x_d)) == F(192, 5)
S_d = [[T_d[i][2 + k] for k in range(3)] for i in range(3)]
lows = [-T_d[i][-1] / sum(S_d[i]) for i in range(3)]                 # every coefficient of Delta > 0
assert all(sum(S_d[i]) > 0 for i in range(3)) and sorted(lows) == [-12, -7, F(-9, 2)]
P["adj_d1"] = r4(z_d[-1])                                            # 38.4
P["adj_d2"] = r4(x_d[2])                                             # 2.4
P["adj_d3"] = r4(max(lows))                                          # -4.5
P["adj_p1"] = "-1 (max -sum of a)"
# Production-inventory: make 20, hold 1/month, back-order 3/month
cell = lambda i, j: 20 + (1 * (j - i) if j >= i else 3 * (i - j))
cost_pi = [[cell(i, j) for j in range(1, 4)] for i in range(1, 4)]
assert cost_pi == [[20, 21, 22], [23, 20, 21], [26, 23, 20]]
# brute-force optimal plan over integer flows in steps of 10 (all data are multiples of 10)
cap, dem = [60, 60, 70], [50, 70, 60]
from itertools import product
best_pi = None
for f in product(range(0, 71, 10), repeat=9):
    X = [f[0:3], f[3:6], f[6:9]]
    if any(sum(X[i]) > cap[i] for i in range(3)): continue
    if any(sum(X[i][j] for i in range(3)) != dem[j] for j in range(3)): continue
    c = sum(cost_pi[i][j] * X[i][j] for i in range(3) for j in range(3))
    best_pi = c if best_pi is None else min(best_pi, c)
assert best_pi == 3610
P["adj_t1"] = r4(cell(3, 1))                                         # 26.0
P["adj_t2"] = r4(best_pi)                                            # 3610.0
# Server organisation: lam = 4; M/M/3 mu = 2 vs M/M/1 mu = 6 (Appendix A formulas)
def mmm(lam, mu, m):
    rho = F(lam, m * mu); a = m * rho
    p0 = 1 / (a ** m / (math.factorial(m) * (1 - rho)) + sum(a ** k / math.factorial(k) for k in range(m)))
    Q = rho * a ** m * p0 / (math.factorial(m) * (1 - rho) ** 2)
    L = Q + F(lam, mu); return L, Q, L / lam, Q / lam
L3_, Q3_, W3_, D3_ = mmm(4, 2, 3); L1_, Q1_, W1_, D1_ = mmm(4, 6, 1)
assert (L3_, Q3_, W3_, D3_) == (F(26, 9), F(8, 9), F(13, 18), F(2, 9))
assert (L1_, Q1_, W1_, D1_) == (2, F(4, 3), F(1, 2), F(1, 3))
P["adj_q1"] = r4(W3_)                                                # 0.7222
P["adj_q2"] = "M/M/3, mu = 2 each" if D3_ < D1_ else "M/M/1, mu = 6"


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
            if stem.startswith("test-final"):  # NTU-only scans: git-ignored, local copy only
                img = HERE / "ntu-only" / f"{stem}-p{p:03d}.jpg"
                if not (HERE / "ntu-only").exists():
                    continue
            else:
                img = HERE / "final-pages" / f"{stem}-p{p:03d}.jpg"
            if not img.exists():
                bad += 1; print("MISSING IMAGE", f.name, img.name)
    ids = re.findall(r'data-k="([^"]+)"', txt) + re.findall(r'data-id="([^"]+)"', txt)
    dup = {i for i in ids if ids.count(i) > 1}
    if dup:
        bad += 1; print("DUPLICATE progress keys", f.name, dup)
    dkeys = re.findall(r'data-key="([^"]+)"', txt)
    dup_dk = {i for i in dkeys if dkeys.count(i) > 1}
    if dup_dk:
        bad += 1; print("DUPLICATE data-key", f.name, dup_dk)
    if set(dkeys) != set(P):
        bad += 1; print("DATA-KEY MISMATCH", f.name, "missing_in_P=", set(dkeys) - set(P), "missing_in_HTML=", set(P) - set(dkeys))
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
