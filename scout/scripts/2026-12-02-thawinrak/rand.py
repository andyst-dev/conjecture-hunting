import random, sys
from poly import *
def rand_poly(n, rng):
    N=1<<n
    f=[0]*N
    parts = rng.randint(1,3)
    for _ in range(parts):
        t = rng.random()
        if t<0.35:  # weighted coverage
            m = rng.randint(1,4)
            sets=[rng.randrange(1,N) for _ in range(m)]; w=[rng.randint(1,3) for _ in range(m)]
            g=[sum(wj for A,wj in zip(sets,w) if A&S) for S in range(N)]
        elif t<0.7: # concave of modular
            a=[rng.randint(0,3) for _ in range(n)]
            cap=rng.randint(1,6); sl=rng.randint(1,2)
            g=[0]*N
            for S in range(N):
                s=sum(a[i] for i in range(n) if S>>i&1)
                g[S]=min(s, cap) if sl==1 else min(s, cap+ (s-cap)//2 if s>cap else s)
        else: # uniform-matroid-like with box
            a=[rng.randint(0,3) for _ in range(n)]
            r=rng.randint(1,5)
            g=[min(sum(a[i] for i in range(n) if S>>i&1), r*bin(S).count('1')//2+1) if S else 0 for S in range(N)]
        f=[x+y for x,y in zip(f,g)]
    if rng.random()<0.5:
        t=rng.randint(1,max(1,f[N-1]))
        f=[min(x,t) for x in f]
    return f
if __name__ == "__main__":
    n=int(sys.argv[1]); trials=int(sys.argv[2]); rng=random.Random(int(sys.argv[3]))
    ok=0;bad=0;minr=10
    for _ in range(trials):
        f=rand_poly(n,rng)
        if not is_polymatroid(f,n): bad+=1; continue
        if max(f[1<<i] for i in range(n))>6: continue
        c=support_enum(f,n); ok+=1
        v=ulc_violation(c,n)
        if v: print("VIOL",f,c,v); 
    print("checked",ok,"nonpoly",bad)
