"""Float screen of the open conjectures of Cazenave, arXiv:2611.03879, Sec. 7."""
import numpy as np, networkx as nx, math

def inv(G):
    A = nx.to_numpy_array(G, nodelist=sorted(G))
    d = A.sum(1)
    lam = np.sort(np.linalg.eigvalsh(A))[::-1]
    L = np.diag(d) - A
    mu = np.sort(np.linalg.eigvalsh(L))[::-1]
    m = G.number_of_edges()
    R = sum(1/math.sqrt(d[u]*d[v]) for u, v in nx.to_edgelist(nx.convert_node_labels_to_integers(G, ordering='sorted'), )) if False else None
    H = nx.convert_node_labels_to_integers(G, ordering='sorted')
    R = sum(1/math.sqrt(d[u]*d[v]) for u, v in H.edges())
    rk = np.linalg.matrix_rank(A)
    ecc = nx.eccentricity(H)
    return dict(n=len(d), m=m, l1=lam[0], l2=lam[1], m1=mu[0], m2=mu[1], R=R, rk=rk,
                rad=min(ecc.values()), diam=max(ecc.values()))

# slack >= 0 means conjecture holds
CONJ = {
 'C1':  lambda x: x['R'] - x['l2'] - 1,
 'C2':  lambda x: x['m1'] - 2 - x['l2'],
 'C3':  lambda x: x['rk']*x['l1'] - 2*x['R'],
 'C4':  lambda x: x['R'] + x['m2'] - x['l1'],
 'C5':  lambda x: 2*x['m'] - x['m2'] - x['rk'],
 'C6i': lambda x: x['R']**2 - (x['m']+1)/2,
 'C6ii':lambda x: x['m2']**2 - 4*x['l2'] - 1,
 'C6iii':lambda x: x['m1']**2 - 4*x['l2'] - 8,
 'C6iva':lambda x: x['R'] - 2/3*math.sqrt(x['m']) - 1/3,
 'C6ivb':lambda x: x['R'] - 1.5*math.sqrt(x['rk']) - 1 + 1.5*math.sqrt(2),
 'C7':  lambda x: x['R'] - x['rad'] - math.sqrt(2) + 1.5,
 'S1':  lambda x: 2*x['m'] - x['l1']**2 - (x['l2']+1)**2,   # strengthening (first)
 'S2':  lambda x: x['m'] - x['l1']*(x['l2']+1),
}
def slacks(G):
    x = inv(G)
    return {k: f(x) for k, f in CONJ.items()}
