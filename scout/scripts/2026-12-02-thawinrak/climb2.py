import random, sys
from fractions import Fraction
from poly import *
from rand import rand_poly
def score(f,n):
    c=support_enum(f,n)
    best=None
    for k in range(2,n):
        lhs=c[k]*c[k]*comb(n,k+1)*comb(n,k-1); rhs=c[k+1]*c[k-1]*comb(n,k)**2
        if rhs==0: continue
        r=Fraction(lhs,rhs)
        if best is None or r<best: best=r
    return best,c
n=int(sys.argv[1]); rng=random.Random(int(sys.argv[2])); iters=int(sys.argv[3]); cap=int(sys.argv[4])
N=1<<n
glob=None
for rest in range(30):
    while True:
        f=rand_poly(n,rng)
        if is_polymatroid(f,n) and max(f[1<<i] for i in range(n))<=cap: break
    s,c=score(f,n)
    if s is None: continue
    for it in range(iters):
        g=f[:]
        for _ in range(rng.randint(1,3)):
            S=rng.randrange(1,N); g[S]+=rng.choice([-1,1])
        if not is_polymatroid(g,n) or max(g[1<<i] for i in range(n))>cap: continue
        t,cc=score(g,n)
        if t is None: continue
        if t<=s: f,s,c=g,t,cc
    if glob is None or s<glob[0]: glob=(s,f,c)
    print(rest, float(s), f, c, flush=True)
print("GLOBAL", float(glob[0]), glob)
