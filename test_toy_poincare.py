#!/usr/bin/env python3
"""Self-checks for toy_poincare.py.  Run:  python3 test_toy_poincare.py"""
from math import gcd

from mpmath import mp, j as I

from toy_poincare import classes, delta_qproduct, e4, e6, term, unfold


def check():
    # 1. the identity coset (c,d)=(0,1) contributes exactly the main term e^(2*pi*i*z)
    assert abs(term(0, 1, I) - mp.exp(-2 * mp.pi)) < mp.mpf(10) ** -30

    # 2. classes(): primitive pairs, one representative per +-1 class
    cl = classes(100)
    assert all(gcd(c, d) == 1 for _, c, d in cl)
    assert all(d > 0 or (d == 0 and c > 0) for _, c, d in cl)
    assert [(c, d) for _, c, d in classes(1)] == [(0, 1), (1, 0)]

    # 3. E4^3 - E6^2 = 1728*Delta at z = 3i (both sides computed independently)
    w = 3 * I
    err = abs(e4(w) ** 3 - e6(w) ** 2 - 1728 * delta_qproduct(w))
    assert err < mp.mpf(10) ** -25, err

    # 4. truncation stability: P_1(i) at N<=400 vs N<=1600 agrees to 1e-12
    m1, g1 = unfold(I, 400)
    m2, g2 = unfold(I, 1600)
    assert abs((m1 + sum(g1.values())) - (m2 + sum(g2.values()))) < mp.mpf(10) ** -12

    # 5. the published value of P_1(i) (N <= 1600)
    assert abs((m2 + sum(g2.values())).real - mp.mpf("0.00507096344678359007")) \
        < mp.mpf(10) ** -17

    print("all checks passed")


if __name__ == "__main__":
    check()
