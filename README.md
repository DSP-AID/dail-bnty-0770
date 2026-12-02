# bnty_0770 — one unfolded Poincaré-series term, worked in a toy model

Study notes (a write-up, not a proof) rehearsing the main-term / remaining-terms
split of one Poincaré series, as it appears in the second moment behind
Theorem B of the Lean GRH formalization (`lsernau/grh-lean`). All Lean claims
carry exact file paths and line numbers, verified against commit
`72fead102f663d5c7a407964a13dc0cf9d977207`.

Files:

- `writeup.md` — the notes (Appendix-A style, §1–§13; §13 lists what does
  *not* generalize to the full second moment).
- `toy_poincare.py` — the computation: SL₂(ℤ), weight 12, P₁ at z = i, cosets
  grouped by N = c² + d²; prints main term vs. remaining terms with explicit
  numbers and independent cross-checks (E₄³ − E₆² = 1728Δ, Δ q-product).
- `output_poincare.txt` — captured output of a fresh run (mpmath, 40 digits).
- `test_toy_poincare.py` — five assert-based self-checks.

Reproduce:

    pip install mpmath
    python3 toy_poincare.py > out.txt   # compare with output_poincare.txt
    python3 test_toy_poincare.py        # -> "all checks passed"

Headline numbers: main term e^(−2π) = 0.001867442732; remaining terms (N ≤ 400)
= 0.003203520715; P₁(i) = 0.00507096344678359007 (stable to 4.2e−17); the single
coset (c,d)=(1,0) has ratio 1.0 to the main term and total remaining/main =
1.84 at z = 2i — cancellation, not domination, is what the proof must capture.
