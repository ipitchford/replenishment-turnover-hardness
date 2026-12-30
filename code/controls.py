"""Negative controls: each test below applies a check to a deliberately wrong variant and must SEE it fail.
Exits 0 only if every wrong variant is caught. Raises on failure (no bare assert)."""
import itertools, random, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))   # -I leaves the script's own folder off the path
from fractions import Fraction as Fr
from math import prod
import check_line, check_subsetsum, check_primes, check_tree
def need(c, m):
    if not c: raise SystemExit("FAIL: " + m)
def line_off_by_one():
    """Level bounds one day longer, (m_j+1)T - a_j + 1: the value formula of Theorem 1 must break somewhere."""
    for a, S in [(a, S) for k in (1, 2) for a in itertools.combinations(range(2, 7), k) for S in range(a[-1], 9)]:
        caps, costs, thr, L, tot = check_line.build(a, S)
        if L > 2500: continue
        caps = [caps[0]] + [c + 1 for c in caps[1:-2]] + caps[-2:]
        if check_line.opt_line(caps, costs) != Fr(tot - check_line.best(a, S), L): return True
    return False
def subsetsum_small_base():
    """Base W = 2 instead of n*max(a)+S+2: digits overflow and the reduction must give a wrong answer somewhere."""
    rng = random.Random(1)
    for _ in range(400):
        n = rng.randint(1, 3); a = [rng.randint(1, 4) for _ in range(n)]; S = rng.randint(0, sum(a) + 2); W = 2
        items = [W**(n+2) + a[i]*W**(n+1) + W**(i+1) for i in range(n)] + [W**(n+2) + W**(i+1) for i in range(n)]
        T = n*W**(n+2) + S*W**(n+1) + sum(W**(i+1) for i in range(n))
        if check_subsetsum.unbounded(items, T) != check_subsetsum.subset(a, S): return True
    return False
def interpolation_wrong_point():
    """Interpolating at w = d instead of w = d-1 must fail to recover the independence polynomial."""
    P = [p for p in range(3, 4000) if check_primes.isprime(p)]
    n, E = 3, [(0, 1), (1, 2)]; fields = [l for l in P if l > 2 * n + 3][: n + 1]; got = []
    for l in fields:
        classes = {}
        for p in P:
            if p > l: classes.setdefault(p % l, []).append(p)
        good = [d for d in sorted(classes) if d not in (0, 1) and len(classes[d]) >= n][: n + 1]
        ws = [d % l for d in good]; vals = [check_primes.uncovered(classes[d][:n], E) for d in good]
        got.append((l, check_primes.interp_mod(ws, vals, l)))
    rec = []
    for j in range(n + 1):
        x = 0; m = 1
        for l, a in got: x += m * ((a[j] - x) * pow(m, -1, l) % l); m *= l
        rec.append(x)
    return rec[::-1] != check_primes.indep_poly(n, E)
def rogers_reversed():
    """The false claim 'zero offsets cover MOST' must be refuted on a small case."""
    taus = (4, 6); Q = 12
    f = lambda o: sum(any((x - a) % t == 0 for a, t in zip(o, taus)) for x in range(Q))
    return any(f((0, b)) > f((0, 0)) for b in range(6))
def cheap_leaves():
    """Leaf costs far below K*2^m*tau: the forced-period formula must fail."""
    t = (2, 3); K = 50
    return check_tree.opt_star(t, [1, 1], K) < sum(Fr(1, x) for x in t) + K * Fr(sum(any(y % x == 0 for x in t) for y in range(6)), 6)
def main():
    for name, f in [("line bound off by one", line_off_by_one), ("subset-sum base too small", subsetsum_small_base),
                    ("interpolation at the wrong point", interpolation_wrong_point), ("Rogers reversed", rogers_reversed),
                    ("cheap leaves", cheap_leaves)]:
        need(f(), "control not caught: " + name); print("control caught:", name)
if __name__ == "__main__":
    main()
