"""Key checker for final-relearn-e1-e3.html.

Recomputes every key from first principles (sympy), asserts that the keys embedded in the page
match, that progress keys are unique and every step has a key, that select keys and distractor
feedback name real options, and that every cited PDF and pop-up page image exists.
Run:  python3 final-relearn-e1-e3-check.py
"""
import json, re
from pathlib import Path
from sympy import Matrix, Rational as R, acos, exp, eye, integrate, limit, symbols, factor, simplify, solve, N

HERE = Path(__file__).resolve().parent
PAGE = (HERE / "final-relearn-e1-e3.html").read_text()
z, s, t, w = symbols("z s t w")
f = lambda x, d=6: round(float(N(x, 15)), d)
K = {}

K["s0_tf"] = "false"

# 1: inverses
M = Matrix([[2, 3], [0, 5]]).inv(); Nn = Matrix([[4, 2], [1, 3]]).inv()
K["s1_num"] = [f(M[0, 0]), f(M[0, 1]), f(M[1, 1]), f(Nn[0, 0]), f(Nn[1, 0])]
A = Matrix([[0, 1], [0, -4]]); Bv = Matrix([0, 1])
inv = simplify((s * eye(2) - A).inv())
assert simplify(inv[0, 0] - 1 / s) == 0 and simplify(inv[0, 1] - 1 / (s * (s + 4))) == 0
eAt = Matrix([[1, (1 - exp(-4 * t)) / 4], [0, exp(-4 * t)]])
assert simplify(eAt.diff(t).subs(t, 0) - A) == Matrix.zeros(2, 2)
K["s1_R7"] = ["a", "b"]

# 2: Phi, Theta at T = 0.1
T = R(1, 10)
Phi = eAt.subs(t, T); Th = integrate(eAt * Bv, (t, 0, T))
K["s2_R7"] = [f(Phi[0, 1], 5), f(Phi[1, 1], 4), f(Th[0], 6), f(Th[1], 5)]
assert float(Th[0]) < float(T**2 / 2) and float(Th[1]) < float(T)
K["s2_tf"] = "false"

# 3: W_C, x(0)
K["s3_pick"] = "b"
WC = Matrix.hstack(Th, Phi * Th); x2 = symbols("x2")
x20 = solve((Matrix([[1, 0]]) * Phi * Matrix([0, x2]))[0] - R(2, 100), x2)[0]
K["s3_R7"] = [f(WC.det(), 7), f(x20, 4)]

# 4: G(z) and DC check
b1 = -Th[0] * Phi[1, 1] + Phi[0, 1] * Th[1]
G = (Matrix([[1, 0]]) * (z * eye(2) - Phi).inv() * Th)[0]
Gform = (Th[0] * (z - Phi[1, 1]) + Phi[0, 1] * Th[1]) / ((z - 1) * (z - Phi[1, 1]))
assert abs(float(N((G - Gform).subs(z, 2.3)))) < 1e-12
dc = limit((z - 1) * Gform / (T * z), z, 1)
K["s4_R7"] = [f(b1, 6), f(dc, 4), f(limit(s / (s * (s + 4)), s, 0), 4)]
assert abs(K["s4_R7"][1] - K["s4_R7"][2]) < 1e-9

# 5: ripple-free R6(b)
Gz = R(1, 5) * (z + R(1, 2)) / ((z - 1) * (z - R(3, 5)))
Kc = solve(symbols("k") * R(3, 2) - 1)[0]
Gcl = Kc * (z + R(1, 2)) / z**2
roots = solve((z**2 * (1 - Gcl)).expand(), z); other = [r for r in roots if r != 1][0]
C = factor(simplify(Gcl / (Gz * (1 - Gcl))))
assert simplify(C - R(10, 3) * (z - R(3, 5)) / (z - other)) == 0
U = simplify(Gcl / Gz * z / (z - 1)); Y = Gcl * z / (z - 1)
def samples(F, n):
    ser = (F.subs(z, 1 / w)).series(w, 0, n).removeO()
    return [ser.coeff(w, k) for k in range(n)]
u = samples(U, 3); y = samples(Y, 2)
K["s5_R6b"] = [f(Kc), f(other), f(R(10, 3)), f(u[0]), f(u[1]), f(u[2]), f(y[1])]

# 6: R6(a) Jury limit, Kv; minimal-time u
k = symbols("k")
P = ((z - 1) * (z - R(3, 5)) + R(1, 5) * k * (z + R(1, 2))).expand()
a0 = P.coeff(z, 0); a1 = P.coeff(z, 1)
kmax = solve(a0 - 1, k)[0]
assert P.subs({k: kmax, z: 1}) > 0 and P.subs({k: kmax, z: -1}) > 0
th = acos(-a1.subs(k, kmax) / 2)
Kv = limit((z - 1) * 2 * Gz / (R(1, 20) * z), z, 1)
K["s6_R6a"] = [f(kmax), f(th / R(1, 20), 2), f(Kv), f(1 / Kv, 4)]
Umt = 5 * (z - R(3, 5)) / (z + R(1, 2))
K["s6_u0"] = [f(v) for v in samples(Umt, 3)]

# 7: R2 tail and FVT, R5
K["s7_R2"] = ["b", f(limit((z - 1) * R(1, 2) * (z**2 + z + 1) / (z**2 * (z - 1)), z, 1))]
X2 = R(1, 2) * (z**2 + z + 1) / (z**2 * (z - 1))
assert samples(X2, 6) == [0, R(1, 2), 1, R(3, 2), R(3, 2), R(3, 2)]
Y5 = 2 * z / ((z - 1) * (z - R(3, 5)))
A5 = limit((z - 1) * Y5 / z, z, 1); B5 = limit((z - R(3, 5)) * Y5 / z, z, R(3, 5))
yy = [0]
for _ in range(2): yy.append(R(3, 5) * yy[-1] + 2)
assert samples(Y5, 3) == yy
K["s7_R5"] = [f(A5), f(B5), f(yy[2])]

# 8: R4 ZOH
Gzas = simplify((1 - 1 / z) * (R(2, 3) * z / (z - 1) - z / (z - R(1, 2)) + R(1, 3) * z / (z - R(1, 8))))
assert simplify(Gzas - R(5, 24) * (z + R(2, 5)) / ((z - R(1, 2)) * (z - R(1, 8)))) == 0
assert Gzas.subs(z, 1) == R(2, 3) and R(5, 24) == R(2, 3) - R(1, 2) + R(1, 8) / 3
K["s8_R4"] = [f(R(5, 24), 4), f(R(-2, 5)), f(Gzas.subs(z, 1))]

# 9: R3
Yb = z**2 / ((z - 1) * (z + 1))
yb = samples(Yb, 5)
K["s9_R3"] = [12, f(yb[3]), f(yb[4]), "no"]
assert samples(3 * z / (z - 1) ** 2, 5)[4] == 12

# ---- compare with the page ----
page_keys = json.loads(re.search(r'<script type="application/json" id="keys">(.*?)</script>', PAGE, re.S).group(1))
for kk, v in K.items():
    pv = page_keys.get(kk)
    assert pv is not None, f"missing key {kk}"
    if isinstance(v, list):
        assert len(pv) == len(v), kk
        for a, b in zip(pv, v):
            assert (a == b) if isinstance(b, str) else abs(a - b) <= max(1e-6, abs(b) * 1e-3), (kk, pv, v)
    else:
        assert pv == v, (kk, pv, v)
assert set(page_keys) == set(K), set(page_keys) ^ set(K)

ids = re.findall(r'data-(?:k|id)="([^"]+)"', PAGE)
assert len(ids) == len(set(ids)), "duplicate progress keys"
for i in ids:
    if i not in K:
        assert re.search(rf'class="step written" data-id="{i}"', PAGE), i

# field counts and select options
for m in re.finditer(r'<div class="step" data-k="([^"]+)">(.*?)</div>\n', PAGE, re.S):
    kid, body = m.group(1), m.group(2)
    nfields = len(re.findall(r"<input|<select", body))
    want = len(K[kid]) if isinstance(K[kid], list) else 1
    assert nfields == want, (kid, nfields, want)
    sels = re.findall(r"<select(?: data-fb='([^']*)')?>(.*?)</select>", body, re.S)
    for fb, opts in sels:
        vals = re.findall(r'<option value="([^"]+)">', opts)
        if fb:
            for bad in json.loads(fb):
                assert bad in vals, (kid, bad)

# citations
for href, pages in re.findall(r'href="(\.\./\.\./resources/[^"#]+)#page=\d+" data-pages="([^"]+)"', PAGE):
    assert (HERE / href).exists(), href
    stem, rng = pages.split(":")
    a, b = (rng.split("-") + [rng])[:2]
    for p in range(int(a), int(b) + 1):
        img = HERE / "final-pages" / f"{stem}-p{p:03d}.jpg"
        assert img.exists(), img
print("ok:", len(K), "keys")
