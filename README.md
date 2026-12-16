# Yang–Mills existence and mass gap: research notebook

This project studies the [four-dimensional Yang–Mills existence and mass-gap problem](https://www.claymath.org/millennium/yang-mills-the-maths-gap/). It uses lattice gauge theory to investigate how to construct a nontrivial continuum quantum gauge theory and justify a positive spectral gap above its vacuum.

The research follows two related questions: how to control renormalization and recover a continuum theory from finite regulators, and how to turn estimates on gauge-invariant observables into control of the physical spectrum. We record the hypotheses of each argument, test finite versions, and use exact arithmetic and Lean where they can check a specific step.

- [Research history](HISTORY.md) covers the programme from its start in August 2026 to the current work.
- [Proof map](ROADMAP.md) lists the construction, reconstruction and spectral questions the programme tracks.
- [Proof evidence](EVIDENCE.md) links to derivations, negative results and verification files, with the scope of each.

**The problem remains open.** This notebook does not establish continuum existence or a Yang–Mills mass gap.

## Research scope and boundaries

**Yang–Mills owns the independent continuum questions.** This programme does not assume TECT. It studies regulator removal, reconstruction and the physical spectral gap. Finite-regulator work belongs here when it serves an explicit continuum proof obligation; a fixed-spacing spectral threshold alone does not settle it.

Related programmes: [TECT](https://github.com/TECT-OpenPhysics/TECT-Preview) (microscopic TECT derivations); [TECT Evidence](https://github.com/TECT-OpenPhysics/TECT-Evidence) (reproduction and observational discrimination); [TECT-YM](https://github.com/TECT-OpenPhysics/TECT-YM) (fixed-spacing Wilson results and the TECT–Wilson bridge).

Keep the source theorem in its owning project. When reusing a result, cite the exact revision and state the conditions under which it applies. A cross-project link is not a proof of transfer.

## Reproduce two public checks

From the repository root, use Python 3 (tested with CPython 3.12.9, standard library only). Keep assertions enabled. On Windows, substitute `py -3` for `python3`.

```sh
python3 -B checks/ward_orientation.py
python3 -B checks/stable_low_jet.py
```

Both print JSON with `"check": "PASS"`.

- **Finite calculation.** The [Ward check](notes/ward-orientation.md) gives inverse and forward scores per unit coupling of `-3/5` and `3/5`. These are local scores, not expectations. The source-specific plaquette mean is `null` (not computed).
- **Counterexample.** The [one-site S3 check](evidence/stable-low-jet-angle.md) tests `1296` configurations and finds a nonzero witness on `144`. It rules out strict contraction for that projection, not for general lattice gauge theories.

## What Lean and the public evidence can verify

For a scalar example, use Lean 4.32.1 with [Mathlib v4.32.1](https://github.com/leanprover-community/mathlib4/tree/520045ab14e26149ee970e2e617ca04b09bde5d6). With Mathlib and its dependencies on `LEAN_PATH`, run this from the repository root:

```sh
lean checks/KirkMixedTaylor.lean
```

Alternatively, from a built Mathlib checkout next to this repository, run `lake env lean ../Yang-Mills/checks/KirkMixedTaylor.lean`. Expect exit code 0 and five axiom reports, ending with `centered_remainder_signs`. [These lemmas](checks/KirkMixedTaylor.lean) verify algebra and the ordering of remainders **given** positive gain, positive variance and three endpoint equalities. They do not establish those inputs for the microscopic source. The toolchain is not bundled.

The public files do not include the enumeration behind the [folded Gram blocks](evidence/linearized-source-angle.md) or the local proofs used as premises in the [signed block estimate](evidence/signed-block-schur.md). Readers can check the deductions from those inputs, not reproduce their derivation from this checkout alone. The [transfer argument](evidence/transfer-resolvent.md) also requires a uniform physical-sector contraction that remains unproved.

## License and citation

[CC BY 4.0](LICENSE) (SPDX: `CC-BY-4.0`) applies only to project-owned material in this public repository. Third-party works, data and dependencies retain their own terms and notices. Unpublished material is excluded.

Cite the calculations as: Jusang Lee, *Yang–Mills existence and mass gap: research notebook*, TECT-OpenPhysics, [public evidence snapshot `74ecc66`](https://github.com/TECT-OpenPhysics/Yang-Mills/tree/74ecc66b792675a4531f204c21e1a604fd17242f) (2026). For a different revision, cite its full public commit ID and the file used.
