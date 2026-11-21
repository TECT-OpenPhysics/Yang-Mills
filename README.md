# Yang–Mills existence and mass gap

An open research notebook on the four-dimensional Yang–Mills existence and mass-gap problem. **The problem is open. This project does not claim a solution.** We publish calculations that can be checked independently, including failed comparisons and the assumptions that remain unproved.

## The question

For each compact simple gauge group, the [Clay problem](https://www.claymath.org/millennium/yang-mills-the-maths-gap/) asks for a nontrivial quantum Yang–Mills theory on four-dimensional Euclidean space with a positive mass gap. In Hamiltonian language, with vacuum energy set to zero, the target is an interval $(0,m)$, for some $m>0$, containing no spectrum of the physical Hamiltonian. Discrete spectra or decay estimates at one lattice spacing and one volume are not enough.

## First result to review

On a finite periodic four-dimensional SU(2) Wilson lattice, does moving a link in the direction of a clover field give the same response as conditioning the original law on the displaced base? The distinction between moving the measure and moving the conditioning point matters. At one explicit configuration the two prescriptions give **opposite signs** for a local derivative of the log density: in the score convention used here the values are $+3\beta/5$ and $-3\beta/5$. These are not expectations of the plaquette and are not energies.

1. Read [A one-link test of transport orientation](notes/ward-orientation.md) for the lattice, observable, calculation, and its limits.
2. Run `python3 -B checks/ward_orientation.py` (or `py -3 -B checks/ward_orientation.py` on Windows). It uses only the Python standard library; no papers or private files are required. The output reports the two exact rational coefficients per unit coupling.
3. Inspect the [Lean cross-check](checks/KirkOffBaseWard.lean). It checks a limit-uniqueness step and scalar algebra, **not** the identification of a source law or the mass-gap problem. This preview does not ship a Lean toolchain or mathlib build.

## Status at this snapshot

The [proof map and research history](ROADMAP.md) explain how this calculation fits into the wider programme.

| Question | Status |
| --- | --- |
| Can the two finite transports be distinguished at the level of conditional histories? | Yes, at the specified configuration and in a neighbourhood of flow time zero. |
| Does the source in the cited preprint give the same normalized response on our one centered plaquette at the chosen finite time? | Undetermined. Different full laws can agree on a single observable. |
| Is there a volume-uniform contraction on the required physical sector, followed by a controlled continuum limit? | Not established. All twelve proof obligations tracked by this project remain open. |

The public record is a selection from a larger research archive, not a mirror of its Git history. The source snapshot for this first note is `df2cf7ff3f33442b2bfbd5ffb33da70a62a389d0` (2026-11-21); it is a provenance identifier, not a commit in this public repository. Third-party papers are linked at their source. [TECT](https://github.com/TECT-OpenPhysics/TECT-Preview) and this project have separate evidence and claims.

## How to review

A useful objection identifies the precise inference that fails. For instance: does reversing the orientation of the temporal plaquette change the sign? Does the argument distinguish a raw conditional law from one scalar expectation? Independent calculations and corrections are welcome in the issue tracker. A passing script, a Lean lemma, or an internally reviewed note is not independent confirmation of a physical result.
