"""Key checker for final-sprint.html (Mock B relearn + E4).

Recomputes every key with sympy, asserts the page's embedded keys match, progress keys are unique,
and every pop-up page image exists.  Run:  python3 final-sprint-check.py   (--print to dump keys)
"""
import json, re, sys
from pathlib import Path
from sympy import Matrix, Rational as R, exp, eye, integrate, inverse_laplace_transform, symbols, simplify, solve, log, N, limit, factor, apart

HERE = Path(__file__).resolve().parent
z, s, t = symbols("z s t")
f = lambda x, d=4: round(float(N(x, 15)), d)
K = {}

# s1: Phi, Theta for y'' + 3y' + 2y = u, T = ln 2
A = Matrix([[0, 1], [-2, -3]]); B = Matrix([0, 1]); C = Matrix([[1, 0]]); T = log(2)
eAt = Matrix([[2*exp(-t) - exp(-2*t), exp(-t) - exp(-2*t)], [-2*exp(-t) + 2*exp(-2*t), -exp(-t) + 2*exp(-2*t)]])
assert simplify(eAt.diff(t) - A * eAt) == Matrix.zeros(2, 2) and eAt.subs(t, 0) == eye(2)
Phi = simplify(eAt.subs(t, T)); Th = simplify(integrate(eAt * B, (t, 0, T)))
assert simplify(Th - A.inv() * (Phi - eye(2)) * B) == Matrix.zeros(2, 1)
K["s1_phi"] = [f(v) for v in list(Phi) + list(Th)]
K["s1_tf"] = "false"

# s2: G(z), DC, controllability, observability, deadbeat u(0), u(1)
G = simplify((C * (z * eye(2) - Phi).inv() * Th)[0])
num = (Th[0] * z + (Phi[0, 1] * Th[1] - Phi[1, 1] * Th[0]))
assert simplify(G - num / (z**2 - Phi.trace() * z + Phi.det())) == 0
K["s2_G"] = [f(Th[0]), f(Phi[0, 1] * Th[1] - Phi[1, 1] * Th[0]), f(G.subs(z, 1))]
assert G.subs(z, 1) == R(1, 2)  # = 1/(s^2+3s+2) at s = 0
WC = Matrix.hstack(Th, Phi * Th); WO = Matrix.vstack(C, C * Phi)
u = WC.inv() * (-(Phi**2) * Matrix([1, 0]))  # [Theta PhiTheta][u1; u0]
x2 = Phi**2 * Matrix([1, 0]) + Phi * Th * u[1] + Th * u[0]
assert simplify(x2) == Matrix([0, 0])
K["s2_ctrl"] = [f(WC.det(), 6), f(WO.det()), f(u[1]), f(u[0])]

# s3: ZOH of G = 2/(s(s+2)), T = ln 2
GZ = simplify((1 - 1/z) * ((T*z/(z-1)**2) - R(1, 2)*z/(z-1) + R(1, 2)*z/(z - R(1, 4))))
b1 = T - R(3, 8); b0 = R(3, 8) - T/4
assert simplify(GZ - (b1*z + b0)/((z-1)*(z-R(1, 4)))) == 0
assert simplify(apart(2/(s**2*(s+2)), s) - (1/s**2 - R(1, 2)/s + R(1, 2)/(s+2))) == 0
step_at_T = (T - R(1, 2) + R(1, 2)*exp(-2*T))  # inverse Laplace of 2/(s^2(s+2)) at T
assert abs(float(step_at_T - b1)) < 1e-12
assert abs(float(limit((z-1)*GZ/(T*z), z, 1)) - 1) < 1e-12
K["s3_zoh"] = [f(b1), f(b0)]

# s4: error constants, G = 0.3(z+0.5)/((z-1)(z-0.5)), T = 0.2, K = 1
G4 = R(3, 10)*(z + R(1, 2))/((z-1)*(z - R(1, 2))); T4 = R(1, 5)
Kv = limit((z-1)*G4/(T4*z), z, 1)
K["s4_err"] = [0, f(Kv), f(1/Kv)]
K["s4_pick"] = "a"

# s5: deadbeat, G = 0.5(z+0.6)/((z-1)(z-0.2))
G5 = R(1, 2)*(z + R(3, 5))/((z-1)*(z - R(1, 5))); Rz = z/(z-1)
def seq(F, n):
    w = symbols("w"); Fw = simplify(F.subs(z, 1/w)); ser = Fw.series(w, 0, n).removeO()
    return [ser.coeff(w, k) for k in range(n)]
U1 = simplify(z**-1 * Rz / G5)
K["s5_i"] = [f(v) for v in seq(U1, 3)]
Kc = 1 / R(8, 5); Gcl = Kc*(z + R(3, 5))/z**2
roots = [r for r in solve(z**2 - Kc*(z + R(3, 5)), z) if r != 1]; assert len(roots) == 1
C5 = factor(simplify(Gcl/(G5*(1 - Gcl))))
assert simplify(C5 - R(5, 4)*(z - R(1, 5))/(z - roots[0])) == 0
U2 = simplify(Gcl*Rz/G5); Y2 = Gcl*Rz
us, ys = seq(U2, 4), seq(Y2, 4)
assert us[2] == 0 and us[3] == 0 and ys[2] == 1 and ys[3] == 1
K["s5_ii"] = [f(Kc), f(roots[0]), f(us[0]), f(us[1]), f(ys[1])]

# s6-s9: E4 system
A4 = Matrix([[1, R(2, 5)], [0, R(3, 5)]]); B4 = Matrix([R(1, 5), 1]); C4 = Matrix([[1, 0]])
W = Matrix.hstack(B4, A4*B4)
ac = A4**2 - R(4, 5)*A4 + R(1, 4)*eye(2)
Kg = Matrix([[0, 1]]) * W.inv() * ac
cp = (z*eye(2) - (A4 - B4*Kg)).det().expand(); assert simplify(cp - (z**2 - R(4, 5)*z + R(1, 4))) == 0
K["s6_ack"] = [f(W.det()), f(Kg[0]), f(Kg[1])]
WO4 = Matrix.vstack(C4, C4*A4)
LO = A4**2 * WO4.inv() * Matrix([0, 1]); assert ((A4 - LO*C4)**2) == Matrix.zeros(2, 2)
Lr = solve(R(3, 5) - symbols("L")*R(2, 5) - R(1, 5))[0]
LC = A4**2 * Matrix.vstack(C4*A4, C4*A4**2).inv() * Matrix([0, 1])
assert ((A4 - LC*C4*A4)**2) == Matrix.zeros(2, 2)
K["s7_obs"] = [f(LO[0]), f(LO[1]), f(Lr), f(LC[0]), f(LC[1])]
kr = 1 / (C4*(eye(2) - A4 + B4*Kg).inv()*B4)[0]
K["s8_kr"] = [f(kr)]
K["s8_pick"] = "c"
Ssym = symbols("S", positive=True); a, b, q, r = R(3, 2), 1, 2, 2
S = [v for v in solve(Ssym - (a*a*Ssym - (a*Ssym*b)**2/(b*b*Ssym + r) + q), Ssym)][0]
Kl = a*S*b/(b*b*S + r); pole = a - b*Kl
K["s9_inf"] = [q, f(S), f(Kl), f(pole), f(S/2)]
S1 = q; K0 = a*S1*b/(b*b*S1 + r); S0 = (a - b*K0)**2*S1 + r*K0**2 + q
K["s9_fin"] = [f(K0), f(S0), f(S0/2)]

# s10: quick fixes
K["s10_fix"] = ["b", f(R(34871, 10000)*exp(-R(1, 5)), 3), "a"]

# s11: pole-zero matching D(s) = 4(s+2)/(s+8), T = 0.1
zz, pp = exp(-R(1, 5)), exp(-R(4, 5)); al = (1 - pp) / (1 - zz)
assert abs(float(al * (1 - zz) / (1 - pp)) - 1) < 1e-12
K["s11_pzm"] = [f(zz), f(pp), f(al), f(al * zz)]

if "--print" in sys.argv:
    print(json.dumps(K)); sys.exit()

page = (HERE / "final-sprint.html").read_text()
emb = json.loads(re.search(r'<script type="application/json" id="keys">(.*?)</script>', page, re.S).group(1))
assert emb == K, {k: (emb.get(k), K[k]) for k in K if emb.get(k) != K[k]}
ids = re.findall(r'class="step[^"]*" data-k="([^"]+)"', page)
assert len(ids) == len(set(ids)) and set(ids) <= set(K), ids
for stem, rng in re.findall(r'data-pages="([^:"]+):([\d,-]+)"', page):
    for part in rng.split(","):
        a_, b_ = (part.split("-") + [part])[:2]
        for p in range(int(a_), int(b_) + 1):
            img = HERE / "final-pages" / f"{stem}-p{p:03d}.jpg"
            assert img.exists(), img
print("final-sprint: all", len(K), "keys OK")
