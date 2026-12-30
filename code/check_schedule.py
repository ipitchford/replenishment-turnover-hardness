"""Builds the explicit half-line schedule of Theorem 1 and checks gaps, nesting and cost. Raises on failure."""
import random, itertools
from fractions import Fraction as Fr
def need(c,m):
    if not c: raise SystemExit("FAIL: "+m)
def instance(a,S):
    n=len(a); T=S+1; q=-(-S//a[0]); m=[q*2**j for j in range(n)]; mB=m[-1]+1; R=max(2,S//a[0]); N=R*mB
    e=[a[0]]+[a[j]-a[j-1] for j in range(1,n)]; L=N*T-S
    base=sum(e[j]*R*((mB-1)//m[j]+1) for j in range(n))
    eB=1+sum(e)*N; eT=1+eB*R+base; mid=eT*N+eB*R+base; eTop=1+L*mid
    return n,T,m,mB,R,N,L,[T]+[(m[j]+1)*T-a[j] for j in range(n)]+[mB*T,L],[eT]+e+[eB,eTop],mid,eTop
def run(a,S,items):
    n,T,m,mB,R,N,L,caps,cost,mid,eTop=instance(a,S)
    need(sum(items)==S and len(items)<=R,"items fit")
    D=[set() for _ in range(n+3)]; t=0
    for r in range(R):
        k=a.index(items[r])+1 if r<len(items) else 0
        ends=[]                                    # end day of each block; the shortened block comes first
        for b in range(mB):
            t+=T-(items[r] if k and b==0 else 0); ends.append(t)
        D[0].update(ends); D[n+1].add(ends[-1])
        for j in range(1,n+1):
            M=m[j-1]; q=(mB-1)//M
            if j<=k: cut=[1+M*i for i in range(1,q)]
            elif k: cut=[1+M*i-m[k-1] for i in range(1,q+1)]
            else: cut=[M*i for i in range(1,q+1)]
            D[j].update(ends[c-1] for c in cut); D[j].add(ends[-1])
    need(t==L,"length"); D[n+2].add(L)
    for i,(d,c) in enumerate(zip(D,caps)):
        s=[0]+sorted(d); need(s[-1]==L and all(0<y-x<=c for x,y in zip(s,s[1:])),f"gap level {i}")
        if i: need(D[i]<=D[i-1],f"nested {i}")
    need(sum(len(d)*c for d,c in zip(D,cost))==eTop+mid-S,"cost meets the threshold")
def main():
    rng=random.Random(5); c=0
    for _ in range(400):
        a=sorted(rng.sample(range(3,60),rng.randint(1,4))); it=[rng.choice(a) for _ in range(rng.randint(1,5))]
        S=sum(it)
        if S<a[-1]: continue
        run(a,S,it); c+=1
    need(c>200,"enough cases"); print("explicit schedules feasible, nested and exactly at the threshold:",c,"instances")
if __name__ == "__main__":
    main()
