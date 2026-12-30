"""Exact checks for the star-with-trunk reduction. Raises on failure."""
from fractions import Fraction as Fr
from math import prod,lcm
import itertools, random, time
def need(c,m):
    if not c: raise SystemExit("FAIL: "+m)
def isprime(p): return p>1 and all(p%d for d in range(2,int(p**.5)+1))
def uncovered(ps,E):
    n=len(ps); t=0
    for x in itertools.product((0,1),repeat=n):
        if not any(x[u] and x[v] for u,v in E): t+=prod(1 if x[v] else ps[v]-1 for v in range(n))
    return t
def nis(n,E): return sum(not any(x[u] and x[v] for u,v in E) for x in itertools.product((0,1),repeat=n))
def opt_star(taus,cs,K):
    """min mean cycle over age vectors by Karp; exact."""
    n=len(taus); idx={tuple([0]*n):0}; order=list(idx); ed=[]; k=0
    subs=list(itertools.product((0,1),repeat=n))
    while k<len(order):
        s=order[k]
        for S in subs:
            t=tuple(0 if v else a+1 for a,v in zip(s,S))
            if any(a>=q for a,q in zip(t,taus)): continue
            if t not in idx: idx[t]=len(order); order.append(t)
            ed.append((k,idx[t],(K if any(S) else 0)+sum(c for c,v in zip(cs,S) if v)))
        k+=1
    V=len(order); INF=float('inf'); D=[[INF]*V for _ in range(V+1)]; D[0][0]=0
    for r in range(V):
        a,b=D[r],D[r+1]
        for u,v,w in ed:
            if a[u]+w<b[v]: b[v]=a[u]+w
    return min(max(Fr(D[V][v]-D[r][v],V-r) for r in range(V) if D[r][v]<INF) for v in range(V) if D[V][v]<INF)
def main():
    t0=time.time(); rng=random.Random(2)
    # 1. forced periods: optimum = sum c/tau + K*density, exactly
    for taus in [(2,3),(4,6),(3,4),(6,10),(2,3,5),(4,6,3),(2,2,3),(5,7),(4,6,5)]:
        m=len(taus); K=rng.randint(1,5); cs=[K*2**m*t+rng.randint(0,3) for t in taus]; Q=lcm(*taus)
        d=Fr(sum(any(x%t==0 for t in taus) for x in range(Q)),Q)
        need(opt_star(taus,cs,K)==sum(Fr(c,t) for c,t in zip(cs,taus))+K*d,f"forced {taus}")
    # control: with cheap leaves the formula must fail somewhere
    bad=sum(opt_star(t,[1]*len(t),50)<sum(Fr(1,x) for x in t)+50*Fr(sum(any(y%x==0 for x in t) for y in range(lcm(*t))),lcm(*t)) for t in [(2,3),(3,4),(5,7)])
    need(bad==3,"control: cheap leaves deviate"); print("forced-period formula exact; cheap-leaf control deviates",round(time.time()-t0,1),"s")
    # 2. zero offsets minimise the union (all offsets, squarefree and general)
    for taus in [(6,10,15),(6,14,21),(4,6,9),(4,6,10),(6,10,15,2)]:
        Q=lcm(*taus); f=lambda o:sum(any((x-a)%t==0 for a,t in zip(o,taus)) for x in range(Q))
        z=f([0]*len(taus)); need(all(f((0,)+o)>=z for o in itertools.product(*[range(t) for t in taus[1:]])) if prod(taus[1:])<1500 else all(f([rng.randrange(t) for t in taus])>=z for _ in range(1500)),f"offsets {taus}")
    print("zero offsets minimal",round(time.time()-t0,1),"s")
    # 3. the uncovered count equals the independent-set sum (the recovery itself is in check_primes.py)
    # density identity by direct counting
    for E,n in [(((0,1),(1,2)),3),(((0,1),(1,2),(0,2)),3)]:
        ps=[5,11,17]; Q=prod(ps); need(sum(not any(y%(ps[u]*ps[v])==0 for u,v in E) for y in range(Q))==uncovered(ps,E),"density identity")
    print("uncovered count = sum over independent sets",round(time.time()-t0,1),"s")
if __name__ == "__main__":
    main()
