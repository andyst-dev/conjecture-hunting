"""Exhaustive float screen of Conjecture 2 (lambda2 <= mu1 - 2) on all connected graphs with n <= 10.
Connected graphs on n vertices = connected (n-1)-graphs + one vertex joined to a nonempty subset
(every connected graph has a non-cut vertex). Lists for n <= 9 are deduplicated exactly
(spectral bucket + networkx VF2) and their sizes are checked against OEIS A001349.
n = 10 is screened without deduplication (all 261080 x 511 extensions)."""
import numpy as np, networkx as nx, itertools, time, json, sys, pickle, os
A001349 = {1:1, 2:1, 3:2, 4:6, 5:21, 6:112, 7:853, 8:11117, 9:261080}

def subsets_matrix(n):
    S = np.array([[(s >> i) & 1 for i in range(n)] for s in range(1, 2**n)], dtype=np.float64)
    return S
def extend(adjs, n):
    """adjs: list of (n,n) uint8 arrays -> generator of (n+1,n+1) arrays batch per graph"""
    S = subsets_matrix(n)
    B = len(S)
    for a in adjs:
        M = np.zeros((B, n+1, n+1))
        M[:, :n, :n] = a
        M[:, n, :n] = S; M[:, :n, n] = S
        yield M
def slack_c2(M):
    deg = M.sum(2)
    lam = np.linalg.eigvalsh(M)           # ascending
    L = -M.copy(); idx = np.arange(M.shape[1]); L[:, idx, idx] = deg
    mu = np.linalg.eigvalsh(L)
    return mu[:, -1] - 2 - lam[:, -2], lam, mu

def dedupe(batches):
    """batches: iterable of (B,n,n) float arrays. Exact isomorphism dedupe (spectral bucket + VF2)."""
    buckets = {}
    reps = []
    for Ms in batches:
        lam = np.linalg.eigvalsh(Ms); deg = Ms.sum(2)
        L = -Ms.copy(); idx = np.arange(Ms.shape[1]); L[:, idx, idx] = deg
        mu = np.linalg.eigvalsh(L)
        for i in range(len(Ms)):
            key = ((np.round(lam[i], 6) + 0.0).tobytes(), (np.round(mu[i], 6) + 0.0).tobytes())
            lst = buckets.setdefault(key, [])
            if lst:
                G = nx.from_numpy_array(Ms[i])
                if any(nx.is_isomorphic(G, nx.from_numpy_array(reps[j])) for j in lst): continue
            lst.append(len(reps)); reps.append(Ms[i].astype(np.uint8))
    return reps

if __name__ == '__main__':
    t0 = time.time()
    graphs = {n: [] for n in range(2, 8)}
    for G in nx.graph_atlas_g():
        if 2 <= len(G) <= 7 and nx.is_connected(G):
            graphs[len(G)].append(nx.to_numpy_array(G, nodelist=sorted(G)).astype(np.uint8))
    for n in range(2, 8): assert len(graphs[n]) == A001349[n], n
    minslack = {}
    def screen(n, M):
        s, lam, mu = slack_c2(M)
        j = int(np.argmin(s)); 
        if n not in minslack or s[j] < minslack[n][0]:
            minslack[n] = (float(s[j]), M[j].astype(int).tolist())
        bad = np.where(s < 1e-7)[0]
        with open('data/enum_c2_hits.jsonl', 'a') as fh:
            for b in bad:
                fh.write(json.dumps(dict(n=n, slack=float(s[b]), adj=M[b].astype(int).tolist()))+'\n')
        return len(bad)
    hits = {}
    for n in range(2, 8):
        hits[n] = screen(n, np.array(graphs[n], dtype=float))
    for n in (8, 9):
        graphs[n] = dedupe(extend(graphs[n-1], n-1))
        print(n, 'candidates', len(graphs[n-1])*(2**(n-1)-1), 'classes', len(graphs[n]), 'expected', A001349[n], time.time()-t0, flush=True)
        assert len(graphs[n]) == A001349[n]
        hits[n] = screen(n, np.array(graphs[n], dtype=float))
    cnt = 0; hits[10] = 0
    for M in extend(graphs[9], 9):
        hits[10] += screen(10, M); cnt += len(M)
    print('n=10 extensions screened:', cnt, time.time()-t0)
    print('hits (slack < 1e-7):', hits)
    print('min slack per n:', {n: v[0] for n, v in minslack.items()})
    json.dump({str(n): v for n, v in minslack.items()}, open('data/enum_c2_minslack.json', 'w'))
