"""Standalone check of A220840(10) = 2,258,314 (not 2,258,313).
Builds geng if needed, then counts cop-win graphs among all connected 10-vertex graphs with the
game solver copgame.c (retrograde game analysis; no dismantling, shares no code with dismantle.c).
Also checks that geng produced all 11,716,571 connected graphs (A001349(10)). About 2 minutes."""
import os, subprocess, sys
if not (os.path.exists("geng") and os.path.exists("copgame")):
    subprocess.run(["sh", "build.sh"], check=True)
n = int(sys.argv[1]) if len(sys.argv) > 1 else 10
expected = {8: (11117, 3791), 9: (261080, 65561), 10: (11716571, 2258314)}
g = subprocess.Popen(["./geng", "-cq", str(n)], stdout=subprocess.PIPE)
out = subprocess.run(["./copgame"], stdin=g.stdout, capture_output=True, check=True).stdout.decode()
g.wait()
tot, cw = int(out.split()[1]), int(out.split()[3])
print(f"n={n}: connected graphs {tot}, cop-win {cw}")
if n in expected:
    assert (tot, cw) == expected[n], expected[n]
    print("OK: matches", expected[n], "(OEIS A220840 lists 2258313 for n=10)" if n == 10 else "")
