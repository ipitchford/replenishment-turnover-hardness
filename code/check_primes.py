"""Checks for Lemma 4 (prime supply) and the interpolation recovery of Theorem 2. Raises on failure (no bare assert).

Part 1: the elementary bound pi(z) >= z/(2 ln z) for 20 <= z <= 2*10^6, by sieve.
Part 2: the inequalities of the lemma's proof for t = n+2 from 3 to 10^6, with X = 2^18 t^5, Y = 2^12 t^3:
        ln X <= 7.5 t, ln Y <= 5 t, 4 n ln X < 64 t^2, 409.6 t^2 - 64 t^2 > t, X/(30 t) >= (n+1) Y + n.
Part 3: the recovery step of Theorem 2 on random graphs, with small practical fields and classes found by search:
        the uncovered count U, reduced mod each field, is the independence polynomial at w = d-1; interpolation and CRT
        return the number of independent sets.
"""
import math, random, itertools
from math import prod
def need(c, m):
    if not c: raise SystemExit("FAIL: " + m)
def sieve(n):
    s = bytearray([1]) * (n + 1); s[0] = s[1] = 0
    for i in range(2, int(n ** .5) + 1):
        if s[i]: s[i*i::i] = bytearray(len(s[i*i::i]))
    return s
def part1():
    Z = 2_000_000; s = sieve(Z); c = 0
    for z in range(2, Z + 1):
        c += s[z]
        if z >= 20: need(c >= z / (2 * math.log(z)), f"pi({z})")
    print("pi(z) >= z/(2 ln z) for 20 <= z <= 2e6")
def part2():
    for t in range(3, 1_000_001):
        n = t - 2; X = 2**18 * t**5; Y = 2**12 * t**3; lX = math.log(X); lY = math.log(Y)
        need(lX <= 7.5 * t and lY <= 5 * t, f"logs t={t}")
        need(4 * n * lX < 64 * t * t, f"field floor t={t}")
        need(409.6 * t * t - 64 * t * t > t, f"field count t={t}")
        need(X / (30 * t) >= (n + 1) * Y + n, f"class count t={t}")
    print("lemma inequalities hold for t = 3 .. 10^6")
def isprime(p): return p > 1 and all(p % d for d in range(2, int(p ** .5) + 1))
def uncovered(ps, E):
    n = len(ps); t = 0
    for x in itertools.product((0, 1), repeat=n):
        if not any(x[u] and x[v] for u, v in E): t += prod(1 if x[v] else ps[v] - 1 for v in range(n))
    return t
def indep_poly(n, E):
    c = [0] * (n + 1)
    for x in itertools.product((0, 1), repeat=n):
        if not any(x[u] and x[v] for u, v in E): c[sum(x)] += 1
    return c
def interp_mod(ws, vals, l):
    """coefficients a_0..a_n (of w^0..w^n) mod prime l from n+1 distinct points, by Gaussian elimination."""
    k = len(ws); A = [[pow(w, j, l) for j in range(k)] + [v % l] for w, v in zip(ws, vals)]
    for c in range(k):
        r = next(i for i in range(c, k) if A[i][c] % l); A[c], A[r] = A[r], A[c]
        inv = pow(A[c][c], -1, l); A[c] = [x * inv % l for x in A[c]]
        for i in range(k):
            if i != c and A[i][c]: f = A[i][c]; A[i] = [(x - f * y) % l for x, y in zip(A[i], A[c])]
    return [A[i][k] for i in range(k)]
def part3():
    rng = random.Random(3); P = [p for p in range(3, 60000) if isprime(p)]
    for trial in range(40):
        n = rng.randint(1, 7); E = [e for e in itertools.combinations(range(n), 2) if rng.random() < .45]
        fields = [l for l in P if l > 2 * n + 3][: n + 1]
        coef_mod = []
        for l in fields:
            classes = {}
            for p in P:
                if p > l: classes.setdefault(p % l, []).append(p)
            good = [d for d in sorted(classes) if d != 1 and len(classes[d]) >= n][: n + 1]
            need(len(good) == n + 1, "enough populated classes")
            ws, vals = [], []
            for d in good:
                ps = classes[d][:n]; U = uncovered(ps, E)
                # U is also the direct count of uncovered residues mod Q on small cases
                if prod(ps) < 200000:
                    Q = prod(ps); need(sum(not any(y % (ps[u] * ps[v]) == 0 for u, v in E) for y in range(Q)) == U, "direct count")
                ws.append((d - 1) % l); vals.append(U)
            a = interp_mod(ws, vals, l)            # a_j = coefficient of w^j = i_{n-j} mod l
            coef_mod.append((l, a))
        M = prod(l for l, _ in coef_mod); need(M > 2 ** n, "fields exceed 2^n")
        rec = []
        for j in range(n + 1):
            x = 0; m = 1
            for l, a in coef_mod: x += m * ((a[j] - x) * pow(m, -1, l) % l); m *= l
            rec.append(x)
        need(rec[::-1] == indep_poly(n, E), f"recovery n={n} E={E}")
    print("independence polynomial (hence the independent-set count) recovered by interpolation and CRT on 40 random graphs")
if __name__ == "__main__":
    part1(); part2(); part3()
