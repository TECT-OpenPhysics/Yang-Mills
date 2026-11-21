# Transport the joint observable before marginalization

20 November 2026. These are exact conditional identities for a specified microscopic source in [Kirk's v4 preprint](https://zenodo.org/records/21765806). The original orbit pin and the terminal observable must travel as one insertion; a product of transported means does not replace it.

## Original input (before any block)

Use the XPL-1465 pure d=4 fundamental SU(2) Wilson setup: periodic,
spatial L=16, a_s=a_t=1, beta in [1,2], initially period N=16. The marked
spatial link, U0, Uplus, tau=log 2, adjacent slices and parent two-slab
clock are unchanged. No regulator is removed here. For original
configuration x write u=pi_0 x, v=pi_1 x. Put

    B(x)=H_n([U0],u),    A(x)=B(x) g_p(v),
    g_p(v)=s(P_p(v))-c_p(C(v)),    s=ReTr/2,    |g_p|<=2.

C is the APP spatial two-link product map, not Kirk's Karcher block.
Explicitly c_p(c) is the quotient of the two residual Haar integrals of
Omega(F(c,r))^2 s(P_p(F(c,r))) and Omega(F(c,r))^2, with F the inverse
(c,r)->fine links of the parent Wilson coarse splitting and Omega the
unchanged Wilson vacuum. This defines the readout before the J-tilt.
Both factors are gauge invariant. Use the parent's orbit-averaged pin
with its common constant z_n^(-E) suppressed.

## From the original slices to (55)

Thm 2.6 (p.8) solves y=w-N(P y+zeta) on its stated contraction ball;
P_N=P y+zeta in chart coordinates. In the first *inner regular* Wilson
step Thm 4.19 (p.32) therefore gives actual insertions: set x=P_N(W,zeta)
in both A and B above, using the paper's physical link representative.
The FP, Haar and coarea factors are already in the one common density,
not in the observable. The gauge quotient does not change A or B.
For an assigned source one includes its actual pre-block density in this
same integral. A regular one-step reconstruction is not a global inverse.
Do not replace P_N by the reference Gaussian linear extension (p.31).

For a specified microscopic law Q_J linked to the matching construction,
transport the two decorated measures A Q_J and B Q_J alongside the
undecorated law. For discarded histories use the actual conditional
kernel under that J: K_j f(x') integrates the preceding fine state given
x'. On a recombined real positive law this is a normalized kernel; in a
signed activity expansion propagate the three unnormalized integrals
first, recombine all labels, and divide only by the physical positive
mass. In particular do not normalize irregular activity terms separately.
Concretely, if dL_{j,J,l}(r;x') denotes the unnormalized fine-detail
weight at retained x' in branch l (including its label cutoff once),
the update for f_j=a_j or b_j is

    f_{j+1}(x') = [sum_l int f_j(x_l(x',r)) dL_{j,J,l}(r;x')]
                  / [sum_l int dL_{j,J,l}(r;x')].

For a label not described by P_N this is integration on the original
labelled fibre, not evaluation at an invented normal section. The
denominator is the unmarked mass, common to the two updates at this J.
Lemma 6.7 (p.57) concerns already retained measures after successive
weak steps. A matching optical variable is not a record of all earlier
details. Write a_55,b_55 for the resulting joint test and pin test given
(W,zeta). On a deterministic common chart these are simply A(x),B(x);
otherwise they are conditional means. The exact (55) ratio is

    R_n(J) = int dgamma_opt(zeta)dH(W) exp(-V_J) a_55(W,zeta)
             / int dgamma_opt(zeta)dH(W) exp(-V_J) b_55(W,zeta).   (I)

This is also the Radon-Nikodym description of each pushed decoration
relative to the matched base measure, whenever an augmented joint law is
used instead of a deterministic map. There is no second multiplication
by the source likelihood inside an already J-conditioned kernel.

## Before the private variables of (61) are integrated

In one legitimate hybrid chart (pp.61-62), active-path links stay live;
on inactive paths the first link is reconstructed from the retained path
product and the remaining links. Do not hold an active path product
fixed while integrating its pivot. Write s for the optical and residual
nonpivot data, x_p for the live pivots, y_p for their privately owned
fresh variables, and lambda_p for their underlying measures. All symbols
below have their exterior arguments restored even when suppressed in
(61). Lemma 6.26 pp.65-66 gives, on the unmarked physical weight,

    A_p,J(s,x_p,y_p) = sum of physical F_J with incidence {p},
    w_p,J = int exp(-A_p,J) d lambda_p,   h_p,J = -log w_p,J,
    kappa_p,J(dy_p | s,x_p) = exp(-A_p,J) d lambda_p / w_p,J,
    Z_p,J(s) = int w_p,J dm(x_p),    nu_p,J(dx_p|s)=w_p,J dm/Z_p,J.

Here the private variables occur in the stated one-pivot factors only.
Any shared variable must stay live until the joint integration that owns
it. The test is an external insertion, not a new physical factor in the
incidence classification. On the pre-private variables take f_pre to be
the pullback of the corresponding (55) readout via the hybrid chart, or
the joint conditional readout if some earlier history has been discarded.

    D_J f(s,x) = int f_pre(s,x,y) product_p kappa_p,J(dy_p|s,x_p),
    dM_J(s,x) = d eta(s) exp(-H_0(s;J)) product_p Z_p,J(s)
                * exp(-V_>=2,J(s,x)) product_p nu_p,J(dx_p|s),
    R_n(J) = int (D_J A) dM_J / int (D_J B) dM_J.                (II)

d eta includes the optical reference, residual nonpivot reference and
the required chart integrations/recombination, with no duplicate mass.
To prove (II), expand each kappa; w_p from Z_p nu_p cancels its private
denominator, recovering the original weighted y and x integrals. Fubini
then yields (I). Only the global Z(J) cancels from the ratio. A factor
that is constant at fixed s generally remains inside BOTH outer integrals.
This is a ratio of integrals, not the outer mean of fibrewise ratios.

The mixed contact can be tracked exactly. Start with h=B, g=g_p, c=0
on the raw pair. After each conditional integration K (including D_J):

    h' = Kh,   g' = Kg,   c' = Kc + K(hg) - (Kh)(Kg).
    a' = h'g'+c' = K(hg+c).

If one mark is measurable at that reduction its new covariance vanishes;
earlier contacts still travel via Kc. No such measurability of the
original two slices at the final matching state has been established.

## A finite, positive two-integral implementation

Instead of a log derivative or a fit at new physical sources, insert
B(1+g_p/4) and B(1-g_p/4) once before the first marginalization, then
carry each decoration through every subsequent integration. Denote the
resulting two unnormalized integrals by I+ and I-. Positivity and
linearity give the exact finite formula

    R_n(J) = 4 (I+ - I-)/(I+ + I-).                             (III)

For fixed n even denominator positivity on the original readout has no
support ambiguity. Let E=12288, q=(1+s)/2. Along each spatial edge the
two vertex Haar gauge variables are distinct and independent, so each
q_e under orbit averaging has the Beta(3/2,3/2) marginal irrespective
of the original links. No independence across edges is needed. The beta
integral gives E(1/q_e)=4, hence E log q_e>=-log 4 by Jensen. Applying
Jensen again to exp(n sum log q_e) gives the bounded unnormalized pin
4^(-nE)<=B<=1. Thus I+ + I- >= 2*4^(-nE) times the original mass.
This fixed-n floor does not control n->infinity or the temporal limit.

The formulas do not assign a finite microscopic source at log(2). Positivity at a fixed pin does not control either a temporal limit or a continuum limit.
