# OBL-030 — exact linearized source-normal projection-angle boundary

## Scope and question

This note records one bounded test on the actual nontrivial periodic carrier
selected by the current geometric route: fine side length `L=16`, coarse side
length `L=8`, dimension `d=4`, ordinary untwisted periodic boundary conditions,
and the exact folded 49-path symbol reconstructed from the current Kirk v4
pages 5--7.  The test is deliberately restricted to one concrete compact
simple group, `SU(2)`, and one traceless adjoint colour channel of the flat
linearized tangent.  It does not identify this channel with the nonlinear
gauge-invariant observable algebra in the source theorem.

At zero coarse momentum, let `A_f` be the four-by-64 folded symbol matrix.  Set
`B_X` equal to rows `(0,1)` and `B_J` equal to rows `(2,3)`, with the exact
Euclidean complex inner product over `Q(i)`.  Define the analyst-side row-space
projectors

```text
E_X = B_X^*(B_X B_X^*)^{-1}B_X,
E_J = B_J^*(B_J B_J^*)^{-1}B_J,
P_irr = I-E_X,
A = E_J P_irr.
```

The exact audit gives

```text
B_X B_X^* = 25 I_2,
B_J B_J^* = 25 I_2,
B_X B_J^* = 0.
```

The conjugate-transpose of the first row of `B_J` is therefore a nonzero
witness `w` with `||w||^2=25`, `E_X w=0`, and `E_J w=w`.  Hence `A w=w`.
The exact projection identity

```text
I-A^*A = E_X + (I-E_X)(I-E_J)(I-E_X)
```

is positive semidefinite, so the finite operator norm is exactly `||A||=1`.

## Stage-1 decomposition audit

On this explicitly defined common linearized space use

```text
T=A,  U=I,  A=A,  R=0.
```

The decomposition `T=U A+R` is exact, `||Uy||=||y||` gives `c=1`,
`||T||=1` gives `rho=1`, and `epsilon=0`.  The required strict margin is
`rho+epsilon<c`, i.e. `1<1`, which is false; the derived `kappa` is `0`.
Thus this natural source-normal row-space candidate cannot close the Stage-1
strict-angle gate on this finite carrier.

The witness is supported on aliases with the third alias bit `e_2=0`.  At zero
momentum the 16 rooted linearized gauge directions have their orientation-2
component only when `e_2=1`, so the witness is orthogonal to all of them.  The
traceless `su(2)` colour component has zero scalar-vacuum coordinate.  These are
finite tangent-channel statements only.

## Source and scope

The four-by-64 symbol was reconstructed from pp. 5–7 of [Kirk's v4 preprint](https://zenodo.org/records/21765806). The stated Gram blocks are exact inputs from that archived enumeration. The norm-one calculation above is algebra on those blocks; it does not supply or identify a marked/contact projector in the preprint. It concerns a flat finite tangent channel, not a nonlinear physical observable space, any removed regulator, or a mass gap.
