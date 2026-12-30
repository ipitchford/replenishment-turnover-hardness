"""Exact checks for the half-line reduction. Raises on failure (no bare assert)."""
from fractions import Fraction as Fr
import random, itertools, sys, time
def need(c,m):
    if not c: raise SystemExit("FAIL: "+m)
def opt_line(caps,costs):
    """caps increasing, costs e_i of edge i (inner to outer). Exact min average edge cost, by nested-partition DP."""
    top=caps[-1]; INF=float('inf')
    g=[0]*(top+1)                       # g[l]: min cost strictly below the current level in a gap of length l
    for cap,e in zip(caps[:-1],costs[:-1]):
        W=[INF]*(top+1); W[0]=0         # W[l]: min cost of cutting l into gaps <= cap at this level
        for l in range(1,top+1):
            W[l]=e+min(W[l-x]+g[x] for x in range(1,min(cap,l)+1))
        g=W
    return min(Fr(costs[-1]+g[l],l) for l in range(1,top+1))
def opt_states(taus,costs):
    """Independent: minimum mean cycle over all age vectors (Karp). Client i needs a visit in every tau_i days;
    visiting i uses edges 1..i."""
    n=len(taus); start=tuple([0]*n); idx={start:0}; order=[start]; edges=[]; k=0
    while k<len(order):
        s=order[k]
        for S in itertools.product((0,1),repeat=n):
            t=tuple(0 if v else a+1 for a,v in zip(s,S))
            if any(a>=q for a,q in zip(t,taus)): continue
            far=max([i+1 for i in range(n) if S[i]],default=0)
            if t not in idx: idx[t]=len(order); order.append(t)
            edges.append((k,idx[t],sum(costs[:far])))
        k+=1
    V=len(order); INF=float('inf'); D=[[INF]*V for _ in range(V+1)]; D[0][0]=0
    for r in range(V):
        a,b=D[r],D[r+1]
        for u,v,w in edges:
            if a[u]+w<b[v]: b[v]=a[u]+w
    return min(max(Fr(D[V][v]-D[r][v],V-r) for r in range(V) if D[r][v]<INF) for v in range(V) if D[V][v]<INF)
def build(a,S):
    n=len(a); T=S+1; q=-(-S//a[0]); m=[q*2**j for j in range(n)]; mB=m[-1]+1; R=max(2,S//a[0]); N=R*mB
    L=N*T-S; e=[a[0]]+[a[j]-a[j-1] for j in range(1,n)]
    base=sum(e[j]*R*((mB-1)//m[j]+1) for j in range(n))
    eB=1+sum(e)*N; eT=1+eB*R+base; mid=eT*N+eB*R+base; eTop=1+L*mid
    caps=[T]+[(m[j]+1)*T-a[j] for j in range(n)]+[mB*T,L]; costs=[eT]+e+[eB,eTop]
    need(all(x<y for x,y in zip(caps,caps[1:])),"caps increasing")
    return caps,costs,Fr(eTop+mid-S,L),L,eTop+mid
def best(a,S):
    r=[True]+[False]*S
    for s in range(1,S+1): r[s]=any(s>=x and r[s-x] for x in a)
    return max(s for s in range(S+1) if r[s])
def main():
    t0=time.time(); rng=random.Random(1); c=0
    for _ in range(40):
        n=rng.choice([1,2,2,3]); taus=sorted(rng.sample(range(1,6),n)); costs=[rng.randint(1,9) for _ in range(n)]
        need(opt_line(taus,costs)==opt_states(taus,costs),f"DP v states {taus} {costs}"); c+=1
    print("nested DP = minimum mean cycle on",c,"random small lines",round(time.time()-t0,1),"s")
    yes=no=0
    cases=[(a,S) for k in (1,2,3) for a in itertools.combinations(range(2,8),k) for S in range(a[-1],11)]
    rng.shuffle(cases)
    for a,S in cases:
        caps,costs,thr,L,tot=build(a,S)
        if L>2500: continue
        o=opt_line(caps,costs); b=best(a,S)
        need(o==Fr(tot-b,L),f"value {a} {S}: {o} v {Fr(tot-b,L)}"); need((o<=thr)==(b==S),f"decision {a} {S}")
        yes+=b==S; no+=b!=S
        if time.time()-t0>50: break
    need(yes>3 and no>3,"both answers seen"); print("reduction exact:",yes,"yes and",no,"no instances",round(time.time()-t0,1),"s")
if __name__ == "__main__":
    main()
