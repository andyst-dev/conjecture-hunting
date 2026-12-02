"""Cross-check the bounded generator and the bitset lattice-point counts."""
import random
import runpy
import unittest
from pathlib import Path
from hunt_target import counts, controls, samples

reference = runpy.run_path(str(Path(__file__).resolve().parents[2] /
    "scout/scripts/2026-12-02-thawinrak/poly.py"))


class SupportTest(unittest.TestCase):
    def test_counts(self):
        controls()
        rng = random.Random(35499)
        for f in samples(2):
            if rng.randrange(13) == 0:
                self.assertTrue(reference["is_polymatroid"](f, 4))
                self.assertEqual(counts(f), reference["support_enum"](f, 4))

    def test_matroid_boundary(self):
        # At singleton bound 1 the integral polymatroids are exactly matroids.
        # Enumerate all 2^15 choices for the nonempty independent subsets.
        ranks = set()
        for flags in range(1 << 15):
            independent = {0} | {s for s in range(1,16) if flags & (1 << (s-1))}
            if any((s ^ bit) not in independent for s in independent
                   for bit in (1,2,4,8) if s & bit):
                continue
            f = tuple(max(i.bit_count() for i in independent if i & s == i)
                      for s in range(16))
            if reference["is_polymatroid"](f,4):
                ranks.add(f)
        generated = list(samples(1))
        self.assertEqual(len(generated), len(ranks))
        self.assertEqual(set(generated), ranks)
