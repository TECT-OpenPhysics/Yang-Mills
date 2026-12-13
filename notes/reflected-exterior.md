# What site reflection can recover from one deleted link

13 December 2026.
**Scoped negative result and conditional test.** No identification of a finite
Kirk law, no sign for that law, no change of proof status. The exact question is
whether site reflection can replace the mixed conditional moment by *less*
than the signed mass of the one-link exterior. In general it cannot.

## Fixed data and source audit

Use the [original pin](microscopic-ward.md) and
[Wilson comparator](wilson-taylor-interval.md):
untwisted periodic pure Euclidean d=4 fundamental SU(2), L=N=16,
a_s=a_t=1, beta in [1,2], normalized product Haar, s=ReTr/2.
The marked link q is axis 2 at x=(1,1,1), slice 0, with the spatial
(1,2) clover of (126) and the same H,-H spectator target U0.
B is the bounded orbit pin there for any fixed integer n>=1. Let P be
Wilson and R=(F_{-tau})_*P, the **inverse** clover push, tau=log 2.
Neither tau nor the adjacent-slice readout changes the two-slab clock.
Write f+ and f- for s(P_{+1,2}(x)) on slices 1 and 15; c+ is the original
Wilson vacuum conditional mean given the coarse products on slice 1.
Keep g+=f+-c+ and m_W=R(Bg+)/R(B). No pin, temporal or continuum limit.

Theta sends t to -t modulo 16, reversing the orientations of temporal
links. The planes at 0 and 8 are fixed. It exchanges the two plaquettes,
fixes B and commutes with the clover flow: its defining spatial stencil is
entirely on the fixed slice. Haar and the Wilson action are invariant.
Thus R is invariant. For the same reason the **actual bare** score
S=X Phi-div_H X of (135) is even: push the divergence through the
Haar-preserving map, or pair the past and future staples in X Phi.
In particular P[B(f+ - f-) S]=0. This kills the odd first variation
of the pinned difference, including its normalization, for any path with
that tangent. The same cancellation holds against any bounded function of
S alone. It does not specify the endpoint tilt as a function of S.

In the 118-page [Kirk v4 snapshot](https://zenodo.org/records/21765806),
Prop. 1.2 p.3 and Lemma 8.14 p.81 use the original Wilson probability
after recombination. The latter treats the exact transformations as
changes of variables or identities of observables, not replacement laws.
Lemma 8.17 p.82 and (135) p.83 give field compatibility and a bare Ward
mark. Thm 8.28 p.86 (151)-(153) transports one/two marks in its weak
domain. The joint integral (55) p.63 and (61) pp.65-66 keep the assigned
source, including all pivot normalizations. These passages do not identify
the actual microscopic finite J(tau) with a reflection-even weight on
these raw histories, nor do they evaluate the signed exterior insertion
below. This is a scope finding, not an assertion about all possible sources.

## Exact test, weaker than full invariance

Delete only z+, the positive axis-1 link at x on slice 1. Write E for
that raw exterior, z-=Theta z+, and D for the coarser exterior deleting
**both** z+ and z-. B, c+ and f- are E-measurable; c+ is even D-measurable
because the indicated link is coarse-unused. For any matched probability
Q with L=dQ/dR and Q(B)>0, let pi=B Q/Q(B), alpha=pi_E,
gamma=(Theta_*pi)_E, M=K_E L for the R heat bath. Then

    alpha(dE) = B M dR_E / Q(B),       Q(B) = R_E[B M],
    A = alpha[f- - c+ - m_W],
    Delta = pi[g+] - m_W = A + (gamma-alpha)[f-].                 (1)

Indeed gamma[f-]=pi[f+]. Do **not** replace c+ by c- in (1).
For the unnormalized Taylor comparison multiply Delta by Q(B).
Thus equality of just these two reflected one-deletion marginals suffices;
even the single odd scalar vanishing suffices. A need not be zero.
Equivalently the odd scalar is the imaginary part of

    Q[B (1-i f-)(1+i f+)] / Q(B).                                 (2)

Reality of just this matrix element would suffice, e.g. complex site
reflection positivity of that *same* Q on the closed-half test
sqrt(B)(1+i f+). No positivity for the source has been inferred.
A real diagonal test without the complex cross term does not do this.
If Q is specified only through matched integrations, transport the full
decorations B, B(f- - c+ - m_W) and, if needed, B(f+ - f-) **before**
marginalization, recombining all labels as in the
[parent construction](../evidence/pre-marginal-insertion.md).
This formulation also works without a likelihood if the raw moments exist.

## Sharp robust version for an approximate reflection certificate

Suppose TV(alpha,gamma) <= d <= 1 (TV is half the L1 distance).
Let q(u) be the increasing quantile of f- under alpha, and set
l_d = integral from 0 to d of q, h_d = integral from 1-d to 1 of q.
These are unnormalized tail integrals, splitting atoms if necessary.
Here q(u) denotes a quantile, not the marked link.
Then

    A - d - h_d  <=  Delta  <=  A + d - l_d.                        (3)

In particular A>d+h_d proves a positive response and A<l_d-d a
negative one. At d=0 this gives exact equality to A, not to zero.
A bound on the full *pinned* TV implies this marginal bound by projection.
Unweighted TV cannot be substituted without controlling the pin mass.

Proof: remove from alpha its excess over gamma and insert the opposite
excess. Each has mass r<=d. Add an identical part of mass d-r from
their common measure to both operations, possible since 1-r>=d-r.
The removed f- integral lies in [l_d,h_d]: for the minimum subtract
a lower-tail selector of equal mass and integrate (f- - q(d)) times
the difference of selectors, nonnegative pointwise; negate f- for
the maximum. The cases d=0,1 follow directly. The inserted integral
lies in [-d,d]. This proves (3), which is contained in A+[-2d,2d].

Sharpness as infimum/supremum for the **projected** defect, if alpha_D is
Theta-invariant: for the upper edge remove the bottom d of alpha, replacing
its mass at each D by the same mass on a Haar cap where the past trace
is strictly greater than 1-epsilon. This defines a candidate gamma with
unchanged D marginal and TV<=d. To realize it, draw E with law alpha,
then z+ with the reflected conditional of gamma at Theta D, independently
of z- given D. Reflection of this joint law has E marginal gamma, precisely
because alpha_D is invariant. At fixed D the trace is a unit quaternion
coordinate up to Haar isometries, so every such cap has positive mass.
Reflect the construction in trace value for the lower edge. Mixing the
replacement law with an arbitrarily small fraction of the original alpha
keeps strict positivity for positive densities without changing the limit.
For a given positive source exterior, use the same *unpinned* exterior
and this z+ kernel: the pin only reweights D. No assertion of sharpness
under a full-law TV bound, a prescribed source family or an asymmetric
D marginal is needed. Equation (3) itself needs none of those assumptions.

## Why even site reflection positivity plus the shared exterior fails

This obstruction uses the original continuous lattice, not an abstract
replacement group. The two deleted links share no plaquette, and neither
shares a plaquette with q. Conditional on D under R they are independent
with Wilson heat baths K+ and K-. Indeed the action separates, and the
clover change of variables and Jacobian involve neither link. The two
kernels transform into one another under Theta. Each uses only its own
closed time half: the positive stencil uses slices 0,1,2 and their
connectors. No coefficient of either bath uses q.

For any real lambda form on each side

    H± = exp(lambda f±) / K± exp(lambda f±).

Both are strictly positive gauge-invariant functions and H-=Theta H+.
The probability Q_lambda=H+ H- R has **exactly** the R marginal on D
and the same conditional law of q given its exterior. It is site
reflection invariant and site reflection positive. To see the latter
directly, fix spatial boundary links at 0 and 8. Wilson splits into
a positive boundary weight times reflected copies of the two half
weights; each plaquette is in a closed half, boundary plaquettes counted
only once. The reflected quadratic form is an integral of absolute
squares. A push moving only slice 0 by its own spatial data commutes
with reflection and pulls half-tests to half-tests. Multiplication by
H+ H- then replaces a half-test G by H+ G. Pinning replaces it by
sqrt(B) G as well. This proves only this site-plane statement.
Critically, K_E(dQ_lambda/dR)=H-, **not** 1.

Write fbar=R[B f+]/R(B). Integrating conditionally now gives

    Delta(lambda) = R[B (K+(f+ H+) - K+ f+)] / R(B),
    {Delta(lambda): lambda in R} = (-1-fbar, 1-fbar).               (4)

The coarse subtraction cancels here only because D is fixed. The
conditional derivative is a strictly positive tilted variance; every
open cap has positive conditional mass. Dominated convergence at
lambda going to either infinity and continuity yield the entire open
interval. No positive density with that D marginal can attain either
endpoint, since |f+|=1 is Haar null. Thus **even imposing exact site
reflection positivity leaves the entire possible interval** if only
the two-link exterior is retained. The one-link exterior in (1) detects
precisely what changed. Conversely, keeping only H+ instead of the
product preserves the one-deletion exterior but breaks the reflection
test and changes the sign with lambda.

This obstruction survives any specified finite list of initial forward
jets. For even m larger than the last order put h=(t/tau)^m and use

    R_t^0=(1-h)(F_t)_*P + h(F_{-t})_*P,
    Q_{t,lambda}=(1-h+h H+)(1-h+h H-) R_t^0,   0 <= t <= tau.

Both components share the same two baths. The factors normalize
separately given D at every t; all competitors have the same D law
as R_t^0, the same base-link conditional score as R_t^0, and site
reflection positivity by the preceding argument and convexity.
Their bounded-test jets through m-1 agree with the forward push by
the order of h and smooth compact densities. At tau they are exactly
Q_lambda. This does not preserve an infinite analytic germ, the
one-deletion exterior, or any unverified Kirk support restriction.

## Decision and replay

Actual Kirk sign: **undetermined**. The competitors prove an information
boundary, not nonuniqueness within Kirk's admitted family. The sufficient
next input is a matched evaluation of the one-link exterior insertion
in (1), with a site identity for (2) or a certified defect for (3).
Do not substitute the coarser D law. No all-volume norm, physical-sector
contraction, OS reconstruction, continuum result or Clay gate follows.

Run the [exact verifier](../checks/reflected_exterior.py)
with Python 3 -B -X utf8 and the [Lean check](../checks/KirkReflectedExterior.lean)
with Lean 4.32.1 and prebuilt mathlib. The rational quadrature checks
normalization, hostile omissions, Gram minors and 1,485 exhaustive
transport extrema; it does not evaluate the SU(2) integral. Lean checks
the scalar algebra and exchange argument, not disintegration, analytic
source admission or the lattice measure.
