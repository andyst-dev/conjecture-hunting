import itertools, random, sys
from math import comb

def is_polymatroid(f, n):
    N = 1<<n
    if f[0] != 0: return False
    for S in range(N):
        for i in range(n):
            if not S>>i&1:
                if f[S|1<<i] < f[S]: return False
    for S in range(N):
        for i in range(n):
            for j in range(i+1,n):
                if not (S>>i&1) and not (S>>j&1):
                    if f[S|1<<i]+f[S|1<<j] < f[S|1<<i|1<<j]+f[S]: return False
    return True

def support_enum(f, n):
    N = 1<<n
    c = [0]*(n+1)
    ranges = [range(f[1<<i]+1) for i in range(n)]
    for x in itertools.product(*ranges):
        ok = True
        for S in range(3, N):
            if S & (S-1) == 0: continue
            s = 0
            for i in range(n):
                if S>>i&1: s += x[i]
            if s > f[S]: ok=False; break
        if ok:
            c[sum(1 for v in x if v>0)] += 1
    return c

def ulc_violation(c, n):
    out = []
    for k in range(1, n):
        lhs = c[k]*c[k]*comb(n,k+1)*comb(n,k-1)
        rhs = c[k+1]*c[k-1]*comb(n,k)**2
        if lhs < rhs: out.append(k)
    return out
