#!/usr/bin/env python3
"""Part 1: unfold ONE Poincare-series term, with explicit numbers.

Toy model of the unfolding in lsernau/grh-lean (readable edition, commit
72fead102f663d5c7a407964a13dc0cf9d977207; line numbers are for that commit):
  grh/src/New/Spanning/Unfolding/PoincareSeries.lean  (def poincareSeries L307;
      theorem petersson_poincare L734: Petersson product = amplitude sums x volume)
  grh/src/New/Spanning/Unfolding/SeriesPeriod.lean    (unfolding a period against the series)

Model: classical Gamma = SL2(Z), weight k = 12, Poincare series P_1 of level 1.
The coset space Gamma_infty \\ Gamma is indexed by primitive coprime pairs (c, d)
modulo +-1, so

    P_1(z) = sum_{(c,d) primitive / +-1} (cz+d)^-12 * exp(2*pi*i * gamma z),

gamma = [[a,b],[c,d]] any completion (ad - bc = 1); the summand depends only on
the coset. The MAIN term is the identity coset {(0,1),(0,-1)}: it contributes
exp(2*pi*i*z). The REMAINING terms are all other cosets; we group them by
N = c^2 + d^2 and evaluate at z = i.

Lean analogue of the main/remaining split: grh/src/New/Spanning/Unfolding/
TermStructure.lean (def remainingTerms, L830); the coset blocks and their
amplitude sums are grh/src/New/Spanning/Unfolding/Setup.lean (def termsOver,
L382; def amplitudeSum, L680), grouped and estimated in SquareExpansion.lean.

Run:  python3 toy_poincare.py            (prints tables + cross-checks)
"""
from math import gcd, isqrt

from mpmath import mp, j as I

mp.dps = 40
K = 12


def egcd(a: int, b: int):
    if b == 0:
        return a, 1, 0
    g, x, y = egcd(b, a % b)
    return g, y, x - (a // b) * y


def complete(c: int, d: int):
    """a, b with a*d - b*c = 1."""
    if c == 0:
        return d, 0  # d = +-1
    g, x, y = egcd(abs(c), abs(d))
    sgn_c, sgn_d = (1 if c >= 0 else -1), (1 if d >= 0 else -1)
    # x*|c| + y*|d| = 1; take a = y*sgn_d, b = -x*sgn_c so that a*d - b*c = 1
    return y * sgn_d, -x * sgn_c


def term(c: int, d: int, z):
    """Summand of P_1 at the coset with lower row (c, d)."""
    a, b = complete(c, d)
    gz = (a * z + b) / (c * z + d)
    return (c * z + d) ** (-K) * mp.exp(2 * mp.pi * I * gz)


def classes(B: int):
    """All primitive cosets (c,d)/+-1 with 0 < c^2+d^2 <= B, one canonical
    representative per +-1 class (standard: d > 0, or d == 0 and c > 0),
    as a list sorted by N = c^2+d^2."""
    out = []
    r = isqrt(B)
    for c in range(-r, r + 1):
        for d in range(0, r + 1):
            N = c * c + d * d
            if 1 <= N <= B and gcd(c, d) == 1 and (d > 0 or (d == 0 and c > 0)):
                out.append((N, c, d))
    return sorted(out)


def unfold(z, B: int):
    """(main term, {N: sum of remaining coset terms}) for P_1 at z."""
    main = mp.exp(2 * mp.pi * I * z)  # identity coset (c,d) = (0,1)
    grouped = {}
    for N, c, d in classes(B):
        if (c, d) == (0, 1):
            continue
        grouped.setdefault(N, mp.mpc(0))
        grouped[N] += term(c, d, z)
    return main, grouped


def e4(z):
    """Eisenstein E_4 = 1 + 240 * sum sigma_3(n) q^n."""
    q = mp.exp(2 * mp.pi * I * z)
    s, qn = mp.mpf(1), mp.mpf(1)
    for n in range(1, 200):
        qn *= q
        sig3 = sum(dd ** 3 for dd in range(1, n + 1) if n % dd == 0)
        s += 240 * sig3 * qn
        if abs(qn) < mp.mpf(10) ** (5 - mp.dps):
            break
    return s


def e6(z):
    """Eisenstein E_6 = 1 - 504 * sum sigma_5(n) q^n."""
    q = mp.exp(2 * mp.pi * I * z)
    s, qn = mp.mpf(1), mp.mpf(1)
    for n in range(1, 200):
        qn *= q
        sig5 = sum(dd ** 5 for dd in range(1, n + 1) if n % dd == 0)
        s -= 504 * sig5 * qn
        if abs(qn) < mp.mpf(10) ** (5 - mp.dps):
            break
    return s


def delta_qproduct(z):
    """Delta = q * prod_{n>=1} (1 - q^n)^24 (independent of the coset sum)."""
    q = mp.exp(2 * mp.pi * I * z)
    p, n = mp.mpf(1), 1
    while True:
        p *= (1 - q ** n) ** 24
        if abs(q ** n) < mp.mpf(10) ** (5 - mp.dps):
            break
        n += 1
    return q * p


def show(x, digits=8):
    return mp.nstr(x, digits + 2)


if __name__ == "__main__":
    z = mp.mpc(0, 1)  # z = i
    BOUND = 400
    main, grouped = unfold(z, BOUND)

    print(f"=== P_1 at z = i, weight {K}, cosets with c^2+d^2 <= {BOUND} ===\n")
    print(f"MAIN TERM (identity coset, (c,d)=(0,1)): e^(2*pi*i*z) = e^(-2*pi) = {show(main)}")

    print("\nREMAINING TERMS grouped by N = c^2+d^2:")
    print(f"{'N':>4} {'#cos':>5} {'Re(sum)':>12} {'Im(sum)':>12} {'|sum|':>12}")
    rows_by_N, cnt = {}, {}
    for N, c, d in classes(BOUND):
        cnt[N] = cnt.get(N, 0) + (0 if (c, d) == (0, 1) else 1)
    lines = [f"{N:>4} {cnt.get(N, 0):>5} {show(grouped[N].real, 10):>12} "
             f"{show(grouped[N].imag, 10):>12} {show(abs(grouped[N]), 10):>12}"
             for N in sorted(grouped)]
    print("\n".join(lines[:12]))
    if len(lines) > 13:
        print(f" ... ({len(lines) - 13} more rows; total sum uses all N <= {BOUND})")
    if len(lines) > 12:
        print("\n".join(lines[-1:]))

    total_rest = sum(grouped.values())
    P = main + total_rest
    print(f"\nsum of remaining terms, all N <= {BOUND}: {show(total_rest, 20)}")
    print(f"P_1(i) = main + remaining =               {show(P, 25)}")

    sq_main = abs(main) ** 2
    sq_rest = sum(abs(term(c, d, z)) ** 2 for N, c, d in classes(BOUND) if (c, d) != (0, 1))
    print(f"\n|main|^2 = {show(sq_main, 18)}")
    print(f"sum of |remaining coset terms|^2 (N <= {BOUND}) = {show(sq_rest, 18)}"
          f"   (ratio {show(sq_rest / sq_main, 6)})")
    t10 = term(1, 0, z)
    print(f"single remaining coset (c,d)=(1,0): value {show(t10, 20)}, "
          f"|value|/|main| = {show(abs(t10) / abs(main), 6)}")

    print("\n--- cross-checks ---")
    # P_1 is a weight-12 form, so P_1 = alpha*E4^3 + beta*E6^2 (dim M_12 = 2).
    # Fit (alpha, beta) at z = i and z = 2i, then VERIFY at z = 3i, at the
    # q-coefficient a_1 (E4^3 = 1 + 720 sum sigma_3(n) q^n, E6^2 = 1 - 1008q + ...)
    # and against the q-product Delta at z = 10i.
    e4i, e6i = e4(z), e6(z)
    P = main + total_rest
    z2 = mp.mpc(0, 2)
    main2, grouped2 = unfold(z2, BOUND)
    P2 = main2 + sum(grouped2.values())
    z3 = mp.mpc(0, 3)
    main3, grouped3 = unfold(z3, BOUND)
    P3 = main3 + sum(grouped3.values())
    A = mp.matrix([[e4i ** 3, e6i ** 2], [e4(z2) ** 3, e6(z2) ** 2]])
    ab = mp.lu_solve(A, mp.matrix([P, P2]))
    alpha, beta = ab[0], ab[1]
    pred3 = alpha * e4(z3) ** 3 + beta * e6(z3) ** 2
    a1 = 720 * alpha - 1008 * beta
    print(f"fit P_1 = alpha*E4^3 + beta*E6^2 : alpha = {show(alpha, 20)}, beta = {show(beta, 20)}")
    print(f"check at z = 3i: unfolded {show(P3, 20)} vs predicted {show(pred3, 20)} "
          f"(diff {show(abs(P3 - pred3), 8)})")
    print(f"a_1(P_1) = 720*alpha - 1008*beta = {show(a1, 20)}")
    zt = mp.mpc(0, 10)
    main_t, grouped_t = unfold(zt, BOUND)
    Pt = main_t + sum(grouped_t.values())
    print(f"check at z = 10i: coset sum {show(Pt, 20)} vs a_1 * Delta(10i) "
          f"{show(a1 * delta_qproduct(zt), 20)} (diff {show(abs(Pt - a1 * delta_qproduct(zt)), 8)})")
    print(f"NOTE: the RAW coset sum equals {show(a1, 12)} * Delta, NOT q + O(q^2): the")
    print("c != 0 cosets also contribute to a_1 (Bessel-type terms), so normalising a")
    print("Poincare series to a_1 = 1 requires the volume/mass factors that the Lean")
    print("setup builds in: Setup.lean def besselDegree (L470), Lib/Adelic/Unitary/")
    print("Defs.lean def mass (L557), and the level volume inside petersson_poincare.")

    print(f"\nFourier view at z = 2i: main term e^(-4pi) = {show(main2, 18)}")
    print(f"remaining terms (N <= {BOUND}) = {show(P2 - main2, 18)}"
          f"   -> |remaining|/|main| = {show(abs(P2 - main2) / abs(main2), 6)}")

    # truncation stability of P_1(i)
    print("\ntruncation stability of P_1(i):")
    prev = None
    for B in (100, 400, 1600):
        m_, g_ = unfold(z, B)
        v = m_ + sum(g_.values())
        d_ = "" if prev is None else f"  (change {show(abs(v - prev), 8)})"
        print(f"  N <= {B:>5}: {show(v, 25)}{d_}")
        prev = v

    print("\nNOTE: the c=1 cosets have the SAME size as the main term at z=i; the")
    print("series is NOT pointwise dominated by its main term. Cancellation between")
    print("cosets (phases e^{2 pi i Re(gamma z)}) is what keeps things small - this")
    print("is exactly where the Lean proof replaces absolute values by Kloosterman-")
    print("type sums: grh/src/New/Spanning/MainTerm/KloostermanSum.lean.")
