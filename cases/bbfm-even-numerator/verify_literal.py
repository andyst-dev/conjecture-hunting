"""Full-degree convention only: independently clear both denominators at n=2."""
from flint import fmpz_poly

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run without -O")
    x = fmpz_poly([0,1])
    a, b = 1+x*x, (1+x)**2
    assert a.gcd(b) == 1
    num = a+b
    even = (num + num(-x)) // 2
    assert list(even) == [2,0,2]
    print("full-degree sequence:", list(even), "even-degree subsequence:", list(even)[::2])
