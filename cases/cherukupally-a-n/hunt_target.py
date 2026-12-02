from test_chain import A_def, A_size_div

statement = "For every n > 1, |A(n)| <= 3 (Cherukupally, Conjecture 3.4)."
source = "https://arxiv.org/abs/2603.17434v1"
scope = "All integers n from 2 through the inclusive bound. Exact divisor enumeration."


def controls():
    assert A_def(15) == [1, 4, 14] and A_def(35) == [1, 6, 34]
    assert all(A_size_div(n) == len(A_def(n)) for n in range(2, 100))


def samples(through):
    return range(2, through + 1)


def violation(n):
    if A_size_div(n) > 3:
        witnesses = A_def(n)
        if len(witnesses) <= 3:
            raise ArithmeticError("divisor enumeration disagrees with the definition")
        return {"members": witnesses}
