"""Long constant-direction blocks interspersed with short zigzags."""
from itertools import product
from random import Random

from crossing_strips import expand, margin, source, statement, violation
from flint import fmpz_poly

scope = ("At 32,64,... sides through the bound, repeat L^a(RL)^s R^b(LR)^t "
         "and truncate to n-4 turns. a,b in {4,8,16,32}, s,t in {1,3}. "
         "Deduplicate words per size. Check tip-adjacent, block-end and seeded edge pairs.")


def samples(through):
    for n in range(32, through+1, 32):
        words = set()
        for a,b,s,t in product((4,8,16,32), (4,8,16,32), (1,3), (1,3)):
            pattern = 'L'*a + 'RL'*s + 'R'*b + 'LR'*t
            words.add((pattern*((n-4)//len(pattern)+1))[:n-4])
        rng = Random(20261202+n)
        for word in sorted(words):
            tip = 2+word.count('L')
            landmarks = {0, n-1, tip-1, tip}
            left,right = 1,n-1
            for i,turn in enumerate(word):
                if turn == 'L':
                    left += 1
                else:
                    right -= 1
                if i+1 < len(word) and word[i+1] != turn:
                    landmarks.add(left if turn == 'L' else right)
            pairs = {(start,end) for start in (0,1,n-1) for end in landmarks}
            pairs.update(tuple(rng.sample(range(n),2)) for _ in range(40))
            for i,j in sorted({tuple(sorted(pair)) for pair in pairs}):
                if 1 < j-i < n-1:
                    yield word,(i,j)


def controls():
    # Compare the aligned-cut specialization with the general geometry routine.
    for length in range(7):
        for letters in product('LR', repeat=length):
            word = ''.join(letters)
            a = b = fmpz_poly([1])
            for turn in word:
                if turn == 'L':
                    a = a + b.left_shift(1)
                else:
                    b = a + b
            assert list(a+b.left_shift(1)) == expand(word,(0,2+word.count('L')))
