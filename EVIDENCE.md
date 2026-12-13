# Proof evidence

These documents contain project-written derivations, not just summaries. They include scoped implications, exact negative results for specific routes, and conditional formulae whose hypotheses are not yet verified. [History](HISTORY.md) places them in time; [the proof map](ROADMAP.md) tracks what remains.

| Document | Scope and evidence |
| --- | --- |
| [Transfer-to-resolvent implication](evidence/transfer-resolvent.md) | Spectral proof under an assumed uniform physical-sector transfer bound, with the zero-transfer subspace treated explicitly. |
| [Stable-low-jet projection boundary](evidence/stable-low-jet-angle.md) | Exact one-site S3 result; an involution gives an explicit norm-one witness. |
| [Linearized source-angle boundary](evidence/linearized-source-angle.md) | Restricted periodic SU(2) tangent calculation; folded-symbol Gram blocks are exact archived inputs, not a source-authored selector. |
| [Wilson heat-kernel mixture](evidence/wilson-heat-kernel-mixture.md) | Character-expansion proof and a bound on a conditional inverse heat-time moment. |
| [Gauge-charge bound and its limitation](evidence/gauge-charge-boundary.md) | Gauge-variant sector contraction and a non-domination argument on a gauge-invariant observable. |
| [Signed block-Schur estimate](evidence/signed-block-schur.md) | Operator proof under stated Wilson covariance bounds; the nonnegative off-block remainder still needs a bound. |
| [Fixed-base Wilson disintegration](evidence/fixed-base-disintegration.md) | Finite joint law and temporal-vacuum limit at fixed spatial volume. |
| [Joint insertion before marginalization](evidence/pre-marginal-insertion.md) | Exact integration and recombination conditional on an identified microscopic source. |
| [Ward orientation](notes/ward-orientation.md) | Exact local score check; not an expectation or an energy. |
| [Mixed Taylor remainder](notes/mixed-taylor-bound.md) | Signed non-identification at the same Wilson threshold; constructed comparators are not the manuscript's source. |
| [Pre-marginal mixed Hessian](notes/pre-marginal-hessian.md) | Exact singleton, pair and retained-score split; cutoff derivatives cancel but the two-score contacts need not. |
| [Wilson-side Taylor interval](notes/wilson-taylor-interval.md) | Explicit heat-bath, orbit-pin and Ward-variance bounds. The enclosure is conditional and cannot decide the actual source sign. |
| [Reflected exterior](notes/reflected-exterior.md) | A signed single-link test, a sharp projected-error interval under stated hypotheses, and a two-link information boundary. |
| [Microscopic Ward insertion](notes/microscopic-ward.md) | Exact parity and coupling coefficients of the bare mark. The finite-source response remains open. |

## Reproduce the published checks

Run `python3 -B checks/ward_orientation.py` and
`python3 -B checks/mixed_taylor.py` from the root (on Windows, replace
`python3` with `py -3`). Both use only the Python standard library.
The first checks rational score coefficients; the second checks finite-jet
cancellation and sign algebra. Neither integrates the full SU(2) lattice.
`python3 -B checks/stable_low_jet.py` checks the finite involution witness
on all 1,296 configurations of the one-site S3 model.
`python3 -B checks/pivot_hessian.py` checks the ownership split and
recombined signs using exact rationals.

[KirkOffBaseWard.lean](checks/KirkOffBaseWard.lean) and
[KirkMixedTaylor.lean](checks/KirkMixedTaylor.lean) were checked with
Lean 4.32.1 and Mathlib. They check algebra and, in the first file,
a topological limit-uniqueness step. The toolchain is not bundled.
Historical raw logs and third-party papers are not part of this export.
Where a derivation uses an archived result as a premise, it states it.

[KirkPivotHessian.lean](checks/KirkPivotHessian.lean) cross-checks the
two-score contact, same-pivot species products, and cutoff algebra.

Run [reflected_exterior.py](checks/reflected_exterior.py) and
[microscopic_ward.py](checks/microscopic_ward.py) with Python 3 and
assertions enabled. They check finite extremization, geometry and
Haar-moment calculations. [Reflected exterior algebra](checks/KirkReflectedExterior.lean)
and [microscopic Ward algebra](checks/KirkMicroscopicWard.lean) use Lean
4.32.1 and Mathlib. No bundled source manuscript is needed.
