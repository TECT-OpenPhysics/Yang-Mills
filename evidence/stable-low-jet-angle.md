# Stable-low-jet subtraction can retain a norm-one sector

The 31 August 2026 result (EVT-1014 / FINAL-699), with an explicit
involution proof. Work on the one-site periodic four-dimensional lattice
with four links $U_i$ in $S_3$. Use simultaneous-conjugation invariant
functions and a probability proportional to

$$
 \prod_i\mu_q(U_i)\prod_{i<j}\big(1+\lambda\chi([U_i,U_j])\big).
$$

Here $\mu_q$ has class weights $1:q^2:q^3$ per element for the identity,
transpositions and three-cycles, respectively. Use $q\in\{1/2,1/4,1/16\}$
and $\lambda\in\{0,1/32,1/16,1/8\}$; all weights are strictly positive.
The character $\chi$ is the number of fixed points minus one, the
two-dimensional irreducible part of the permutation representation.
Let $\Pi_{\rm low}$ be the weighted orthogonal projection onto the
span of the constant, the one-link sign and standard characters and
the six $\chi([U_i,U_j])$. Let $E_J$ integrate links 2 and 3 conditionally
on links 0 and 1.

Consider $f(U)=\chi(U_0U_1)-\chi(U_0^{-1}U_1)$. It is invariant under
simultaneous conjugation and $E_J f=f$. Under $U_0\mapsto U_0^{-1}$ it
changes sign, but the probability and every low feature are unchanged.
Single-link features are inverse-invariant. For
$[a,b]=aba^{-1}b^{-1}$, conjugating $[a^{-1},b]$ by $a$ gives
$[b,a]=[a,b]^{-1}$, whose character is the same. Swapping slots
gives the same assertion for inversion of the second slot.
Pairing $f$ with any low feature thus gives its own negative:
$\Pi_{\rm low}f=0$, including orthogonality to constants. At
$U_0=U_1$ a three-cycle, $f=-1-2=-3$, so it is nonzero on positive mass.

Thus $E_J(I-\Pi_{\rm low})f=f$. The product of two orthogonal
projections has norm at most 1, so its norm is exactly 1 for every
listed row. The archived historical experiment also checked Gram
ranks by exact enumeration; the proof here does not rely on those ranks.

This is a finite model of low-jet extraction, not an identification of
Kirk's extraction or a universal obstruction to physical contraction.
