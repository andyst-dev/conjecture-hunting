"""Invariants of K_(a,b) with t private leaves at every core vertex."""
import numpy as np


def invariants(samples):
    a, b, t = np.array(samples, dtype=float).T
    if np.any(a < 1) or np.any(a > b) or np.any(t < 1):
        raise ValueError("require 1 <= a <= b and t >= 1")
    core = a + b
    n = core * (1 + t)
    da, db = b + t, a + t
    degrees = np.stack((np.ones_like(a), da, db))
    weights = 1 / np.sqrt(np.stack((da * db, da, db)))
    # For each core adjacency eigenvalue x, the two roots solve y²-xy-t=0.
    x = np.sqrt(a * b)
    first = (x + np.sqrt(x*x + 4*t)) / 2
    second = np.where(core == 2, t / first, np.sqrt(t))
    # A core Laplacian eigenvalue q contributes roots of
    # y²-(q+t+1)y+q=0. The larger root increases with q.
    def lap(q):
        total = q + t + 1
        return (total + np.sqrt(total**2 - 4*q)) / 2
    q2 = np.where(a > 1, b, np.where(b > 1, a, 0))
    return dict(rank=2*core, randic=a*b*weights[0] + t*(a*weights[1]+b*weights[2]),
                laprank=n-1, trace=2*(a*b+t*core), adjtrace=np.zeros_like(a),
                l1=first, l2=second, mu1=lap(core), mu2=lap(q2),
                rad=np.where(a == 1, 2, 3), diam=np.where(core == 2, 3, 4),
                degree=degrees, temp=degrees/(n-degrees), weight=weights)
