# Proof map and research history

**Snapshot: 21 November 2026.** The twelve entries below are this project's accounting system, not twelve separate Clay problems or a percentage-complete score. Every entry is **open**. The root target and final integration gate are intentionally counted.

| ID | What would have to be established |
| --- | --- |
| OBL-000 | The complete Clay target, with one compatible set of hypotheses. |
| OBL-010 | A precise problem statement covering every compact simple gauge group. |
| OBL-020 | A regularized gauge theory with the required observables and symmetries. |
| OBL-030 | Ultraviolet estimates and renormalization that remain controlled as the cutoff is removed. **Current research focus.** |
| OBL-040 | Existence of limiting Euclidean correlation functions. |
| OBL-050 | The Osterwalder–Schrader axioms, including reflection positivity. |
| OBL-060 | An infinite-volume limit and an appropriate vacuum. |
| OBL-070 | Reconstruction of the physical Hilbert space, Hamiltonian, and local fields. |
| OBL-080 | Nontriviality and the required short-distance structure. |
| OBL-090 | A positive gap estimate uniform in the relevant regulators and volumes. |
| OBL-100 | Passage of that gap to the reconstructed target theory. |
| OBL-110 | Integration and independent audit of the argument across all groups. |

## How the current question arose

See [the chronology from project registration](HISTORY.md) and [the linked proof documents](EVIDENCE.md).

- **Building the reference base.** The internal catalog began with the 50 numbered references in Jaffe and Witten's statement. A catalog entry tracks provenance; it is not a certification of a paper's theorem. Third-party PDFs are not bundled with this release.
- **From toy models to Wilson links.** Finite projection tests exposed failures of proposed contraction arguments in specific models. Such a failure is a reason to abandon that implementation, not a no-go theorem for Yang–Mills theory. The current work keeps the original periodic four-dimensional Wilson lattice rather than enlarging a toy model.
- **Separating conditioning from transport.** On a fixed spatial volume the choice of a base slice, the direction of a link displacement, and the choice of terminal observable are distinct parts of the calculation. Agreement of two partition functions or of their first few derivatives need not determine a normalized mixed expectation.
- **The current finite test.** The [public note](notes/ward-orientation.md) gives a configuration where forward and inverse transports have distinguishable local scores. It also explains why this does not decide the finite source's response on the one centered plaquette we actually wish to compare.

## What would count as progress

For this finite question: identify the microscopic source on the same two slices, or derive its normalized response on the same observable, keeping both regular and irregular contributions. For the main proof: build compatible operators on a common gauge-invariant space and prove strict, regulator-controlled bounds. A finite calculation can distinguish candidate definitions without supplying either of those results.
