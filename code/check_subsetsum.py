"""Checks Lemma 1: subset sum reduces to unbounded subset sum. Raises on failure (no bare assert).
Items y_i = W^(n+2) + a_i W^(n+1) + W^i and z_i = W^(n+2) + W^i, target S' = n W^(n+2) + S W^(n+1) + sum_i W^i,
with W = n*max(a) + S + 2. Compares the two answers by brute force on random small instances."""
import itertools, random
def need(c, m):
    if not c: raise SystemExit("FAIL: " + m)
def subset(a, S): return any(sum(x for x, b in zip(a, bits) if b) == S for bits in itertools.product((0, 1), repeat=len(a)))
def unbounded(items, S):
    r = bytearray(S + 1); r[0] = 1
    for s in range(1, S + 1): r[s] = any(s >= x and r[s - x] for x in items)
    return bool(r[S])
def build(a, S):
    n = len(a); W = n * max(a) + S + 2
    items = [W**(n+2) + a[i]*W**(n+1) + W**(i+1) for i in range(n)] + [W**(n+2) + W**(i+1) for i in range(n)]
    return items, n*W**(n+2) + S*W**(n+1) + sum(W**(i+1) for i in range(n))
def main():
    rng = random.Random(7); yes = no = 0
    for _ in range(300):
        n = rng.randint(1, 3); a = [rng.randint(1, 4) for _ in range(n)]; S = rng.randint(0, sum(a) + 2)
        items, T = build(a, S)
        if T > 3_000_000: continue
        need(len(set(items)) == len(items), "distinct items")
        u = unbounded(items, T); s = subset(a, S); need(u == s, f"{a} {S}"); yes += s; no += not s
    need(yes > 5 and no > 5, "both answers")
    print("subset sum = unbounded subset sum after the reduction:", yes, "yes and", no, "no instances")
if __name__ == "__main__":
    main()
