# Appendix A — Unfolding one Poincaré-series term: worked toy notes

Study notes (not a proof) that unfold **one** Poincaré series in a toy model —
main term vs. remaining terms, with explicit numbers — as a readable warm-up
for the unfolding behind the second moment of *Theorem B* in the Lean
formalization of Alpöge's GRH argument. The outline of that argument presents
this toy case in Appendix A (outline section 13); these notes imitate that
style and are themselves numbered §1–§13 so sections can be quoted the same
way. Each section pins its Lean claims to exact files of `lsernau/grh-lean`
(readable edition `grh/`, commit `72fead102f663d5c7a407964a13dc0cf9d977207`;
line numbers are for that commit). All numbers below are reproducible from
this repository alone: run `python3 toy_poincare.py` (needs `mpmath`) and
compare with `output_poincare.txt`; `python3 test_toy_poincare.py` re-checks
five key facts.

## 1. What the Lean proof does around this point

Theorem A (short forms) and Theorem B (enough forms) are assembled in
`grh/src/New/Reduction/ShortAndEnough` (listed in `grh/CONTENTS.md`, line 36;
see also `grh/GUIDE.md`). Theorem B needs a family of auxiliary forms that
*spans*; spanning is proved through a second moment, whose files are listed
under "Spanning: a second moment" in `grh/CONTENTS.md` (line 155). The
second-moment input is a Petersson inner product of Poincaré series, and its
unfolding — the step these notes rehearse — lives in
`grh/src/New/Spanning/Unfolding/`. The chain ends at
`grh/src/New/Spanning/SecondMoment/SpanningTheorem.lean`, whose proof calls
`petersson_poincare` at line 177.

## 2. The toy group and its cosets

Take Γ = SL₂(ℤ), weight k = 12, level 1, and Γ∞ = {±[[1,n],[0,1]]}. Then
Γ∞\Γ is indexed by primitive coprime integer pairs (c, d) up to ±1: the lower
row of γ = [[a,b],[c,d]]. We group classes by N = c² + d² and keep one
canonical representative per ±1-class (`d > 0`, or `d = 0, c > 0`); for
N > 1 the number of classes at N is r₂(N)/2. In Lean the analogue of "the
classes c" is the type `S.Classes` appearing in
`grh/src/New/Spanning/Unfolding/PoincareSeries.lean:307`.

## 3. The toy Poincaré series

P₁(z) = Σ_{(c,d) primitive /±1} (cz+d)^−12 · e^{2πi·γz}, γ any completion with
ad − bc = 1; the summand depends only on the coset. We evaluate at z = i. The
Lean definition is `def poincareSeries` in
`grh/src/New/Spanning/Unfolding/PoincareSeries.lean:307`, built from Bessel
data rather than e^{2πiz} — see §11 for that difference.

## 4. The unfolding identity

Pairing P₁ against a cusp form f and unfolding the Γ∞-period collapses the
Petersson product into a sum over cosets: ⟨P₁, f⟩ = Σ_{γ∈Γ∞\Γ} ∫ … . The Lean
form is `theorem petersson_poincare` in
`grh/src/New/Spanning/Unfolding/PoincareSeries.lean:734`, whose statement
(see the file header, line 27) says the Petersson pairing equals the *amplitude
sums* times the volume of the level; `SeriesPeriod.lean` in the same directory
unfolds a period against the series itself.

## 5. The main term

The main term is the identity coset (c,d) = (0,1): it contributes e^{2πiz}, at
z = i the value **e^(−2π) = 0.001867442732**. This is the toy shadow of the
"main term" directory `grh/src/New/Spanning/MainTerm/` (Siegel-type bounds in
`MainTerm/SiegelTopBound.lean`, energy bounds in `MainTerm/EnergyEstimate.lean`).

## 6. The remaining terms

Every coset with c ≠ 0 or d ≠ ±1 is a "remaining term" — in Lean,
`def remainingTerms` in `grh/src/New/Spanning/Unfolding/TermStructure.lean:830`.
Grouped by N = c² + d² and summed at z = i (N ≤ 400):

| N | #cosets | Σ terms |
|---|---|---|
| 1 | 1 | +1.86744273171e−3 |
| 2 | 2 | +1.35043494574e−3 |
| 5 | 4 | −1.61179927763e−5 |
| 10 | 4 | +1.83334910174e−6 |
| 13 | 4 | −3.7259727012e−8 |
| 17 | 4 | −3.32108975205e−8 |
| 25 | 4 | +1.20941945497e−8 |
| 26 | 4 | −9.21977364728e−9 |
| … | … | (decays; last row N = 397 has size 8.97e−16) |

Total of remaining terms, N ≤ 400: **0.003203520715075643560183**, so
**P₁(i) = main + remaining = 0.00507096344678363…** at N ≤ 400, and
**P₁(i) = 0.00507096344678359007** at N ≤ 1600 (stable: the change from
N ≤ 400 to N ≤ 1600 is 4.23e−17).

## 7. The pointwise picture is misleading

A *single* remaining coset, (c,d) = (1,0), has value 0.0018674427317079888 —
ratio to |main| exactly **1.0**. Summing absolute values squared gives
Σ|remaining|² = 4.4005e−6 vs |main|² = 3.4873e−6, ratio **1.2618514**: the
remaining terms do *not* lose to the main term termwise. At z = 2i the total
remaining/main ratio is **1.8400497**. What survives is cancellation between
the phases e^{2πi·Re(γz)} of different cosets.

## 8. Cross-check: the same number, computed twice

Solve P₁ = α·E₄³ + β·E₆² from its values at i and 2i:
α = 0.001643684823592317252483, β = −0.001643684823592931973501 (note
α + β ≈ 0 up to 1e−12, i.e. P₁ is a multiple of E₄³ − E₆² = 1728·Δ, the only
cusp form of weight 12, level 1). Predicted value at z = 3i:
1.8497118466e−8; direct coset sum (N ≤ 400): 1.8497119118e−8 — they agree to
6.5e−16, which is exactly the N ≤ 400 truncation error. A second check at
z = 10i: coset sum −1.97e−16 vs a₁·Δ(10i) = 1.46e−27; again agreement to the
truncation error.

## 9. The raw series is not Fourier-normalized

The raw coset sum equals **a₁·Δ with a₁ = 720α − 1008β = 2.840287375168**,
*not* q + O(q²): the c ≠ 0 cosets also feed a₁ through Bessel-type terms. To
normalize a Poincaré series to a₁ = 1, the Lean setup builds in the volume and
mass factors: `def besselDegree` (`Setup.lean:470`), `def mass`
(`grh/src/Lib/Adelic/Unitary/Defs.lean:557`), and the level volume
`volume.real S.stdPrincipalLevel.carrier` inside `petersson_poincare`.

## 10. How Lean organizes the remaining terms

Lean does not group by an integer N. It blocks the double cosets by
`(c, s, c')`: `def termsOver (c) (s) (c') : Set (S.G E)` in
`grh/src/New/Spanning/Unfolding/Setup.lean:382` (the γ whose
h_c⁻¹·γ·h_c' is integral), and sums amplitudes per block with
`def amplitudeSum` (`Setup.lean:680`). `SquareExpansion.lean` then proves the
blocks vanish or are small unless the square expansion matches (its header,
lines 20–22 and 189–196, states exactly this bookkeeping). Our N-grouping is
the class-number-one, level-one shadow of this (c, s, c') block decomposition.

## 11. Weight k = 12 vs. Bessel degree

We inserted the automorphy factor (cz+d)^−12 by hand; Lean encodes the
archimedean type through Bessel systems, with `def besselDegree`
(`Setup.lean:470`) as the real-place degree and Bessel-function estimates in
`grh/src/New/Spanning/Bessel/` (e.g. `Basic.lean`, `SobolevBound.lean`). The
toy exponential e^{2πiz} is the degenerate case of that Bessel data.

## 12. Kloosterman sums: where the cancellation gets estimated

§7 shows cancellation numerically but proves nothing. In Lean the coset phases
are packaged as `def PlaceData.kloostermanSum` in
`grh/src/New/Spanning/MainTerm/KloostermanSum.lean:89`, and their bounds feed
the main-term/energy estimates (`MainTerm/EnergyEstimate.lean`). This is the
single point where the toy computation most clearly stands in for real work.

## 13. What does NOT generalize to the full second moment

This toy exercise rehearses only the shape of one unfolded term. It is not a
proof, and these gaps are essential, not cosmetic:

1. **One value vs. an L² pairing.** We evaluated P₁(z) at two points; Theorem B
   needs Petersson *pairings* of Poincaré series against test functions with
   Bessel cutoffs — the whole `Unfolding/` directory (moments, cutoff
   integrals, Sobolev bounds), not point evaluation.
2. **Second moment vs. one series.** The second moment sums |periods|² over a
   spanning family and needs positivity and frame machinery
   (`SecondMoment/PositiveType.lean`, `FewTranslates.lean`) — absent here.
3. **Cancellation is observed, not bounded.** We saw the ratio 1.84 at z = 2i;
   the proof needs uniform Kloosterman-type bounds (§12) for all blocks, plus
   Siegel-type upper bounds (`MainTerm/SiegelTopBound.lean`).
4. **Level 1 / class number 1.** SL₂(ℤ) with primitive (c,d)/±1 replaces the
   adelic block data (c, s, c') over a general field E with level and twists
   (§10); our N-grouping has no analogue there.
5. **No volume/mass bookkeeping.** Our P₁ is un-normalized (a₁ = 2.84…, §9);
   the Lean series carries mass, besselDegree and level-volume factors so that
   multiplicities come out exact (`EqualMultiplicities`).
6. **One coset representative vs. measurable quotients.** We chose completions
   by hand (extended Euclid); Lean integrates over quotient measure spaces and
   needs the homeomorphism/volume-preservation lemmas in `PoincareSeries.lean`.

## References

- Toy computation: `toy_poincare.py` (this repo), output `output_poincare.txt`,
  checks `test_toy_poincare.py`.
- Lean: `github.com/lsernau/grh-lean`, commit `72fead1`, files as cited above;
  orientation via `grh/README.md`, `grh/GUIDE.md`, `grh/CONTENTS.md`.
- Source argument: L. Alpöge, "The Riemann Hypothesis" remark,
  https://alpo.ge/remark.pdf (the formalization is based on it, per
  `grh/README.md`). The outline's Appendix A / section 13 (toy second-moment
  case) is the model for these notes; as of 2026-12-02 the outline PDF at
  alpo.ge could not be fetched, so its numbering is cited as given in the
  bounty text and this document's own §1–§13 mirror it.
