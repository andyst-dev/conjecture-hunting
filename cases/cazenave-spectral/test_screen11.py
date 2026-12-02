"""Cross-check of the screen11.c prefilter (protocol step 4).
On every connected graph with n <= 9 (geng), the full Jacobi computation is run on all graphs:
every graph the prefilter discards must have slack mu1 - 2 - lambda2 >= 0, and the Jacobi
eigenvalues must match numpy on a sample. Run from this directory after building
../copwin-count-a220840 (sh build.sh) and `gcc -O3 -o screen11_audit screen11.c -lm`."""
import subprocess, numpy as np, networkx as nx, random
G = "../copwin-count-a220840/geng"
for n in range(3, 10):
    g6 = subprocess.run([G, "-cq", str(n)], capture_output=True, check=True).stdout
    out = subprocess.run(["./screen11_audit", "0", "-audit"], input=g6, capture_output=True, check=True).stdout.decode().split("\n")
    rows = [l.split() for l in out if l.startswith("A ")]
    graphs = g6.split()
    assert len(rows) == len(graphs), n
    filt = [float(r[2]) for r in rows if r[1] == "1"]
    assert min(filt, default=1) >= -1e-9, (n, min(filt))
    random.seed(n)
    for k in random.sample(range(len(graphs)), min(300, len(graphs))):
        g = nx.from_graph6_bytes(graphs[k]); A = nx.to_numpy_array(g); L = np.diag(A.sum(1)) - A
        ref = np.linalg.eigvalsh(L)[-1] - 2 - np.linalg.eigvalsh(A)[-2]
        assert abs(ref - float(rows[k][2])) < 1e-8, (n, k)
    print(n, len(graphs), "filtered", len(filt), "min slack among filtered", round(min(filt, default=1), 6), "ok")
