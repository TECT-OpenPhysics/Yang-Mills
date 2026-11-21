# Recombined mixed Taylor remainder at the fixed Wilson endpoint

21 November 2026. **The actual finite comparison remains undetermined.** The result below concerns what local holomorphic competitors can reproduce, not the value of the preprint's source.

The carrier is the original Euclidean pure fundamental SU(2) Wilson
probability P, untwisted periodic L=N=16, normalized Haar, a_s=a_t=1,
1<=beta<=2. Fix the original base U0, marked link e (axis 2, x=(1,1,1),
time 0), g=(I-E_C)s(P_p) on the adjacent slice, s=ReTr/2, B=H_n([U0],u)
with the same finite n and vacuum coarse centering. Keep the original
two-slab clock and both temporal transporters. No regulator or pin limit.
Write tau=log(2) and R_W=(F_-tau)_*P for the Wilson comparator, where F_t
changes only e using Kirk's clover field X. Put m=E_RW(Bg)/E_RW(B),
F=B(g-m). The exact Wilson side is E_RW F=0 by definition, or

    m = E_P[(B composed with F_-tau) g] / E_P[B composed with F_-tau].

No numerical value for m is asserted. The oriented reference is a
finite-period Wilson law, not the temporal-vacuum conditional. If
R_inv is the ordinary Taylor remainder of E_(F_-t)_*P F, its initial
slope is the negative of the forward slope, so the exact Wilson
comparison threshold is T=R_inv-2*tau*D'(0), not R_inv itself.

## What the source would have to bound

Assume an admitted positive microscopic family Q_t with Q_0=P is
identified, has two dominated derivatives for these insertions along
[0,tau], and has forward Ward tangent (135). D(t)=E_Qt F; the sign of
the normalized difference is exactly that of D(tau), since E_Qtau B>0.
Let T=-D(0)-tau D'(0) with D'(0)=E_P[(XB)(g-m)]. The desired sign is
the sign of R-T, where R=int_0^tau (tau-t) D''(t) dt. For source values
enclosed in intervals, zero is excluded only if the entire certified
remainder interval is separated from the Wilson threshold interval.

At raw fixed coordinates an unnormalized log density ell_t has score
S_t=partial_t ell_t and acceleration A_t=partial_t S_t. If the
derivatives and conditional integrals exist as above, the normalized
Hessian is the exact identity

    D'' = Cov_Q(F, A + (S-E_Q S)^2).

At the matched coordinates y=(W,zeta) of (55), put f_t(y)=E_Qt[F|y],
nu_t their normalized law and S=-partial_t V_J(t) at fixed y. If
the matched differentiation and conditioning are justified at common
coordinates, the corresponding identity is

    D'' = E_nu f'' + 2 Cov_nu(f',S)
          + Cov_nu(f, partial_t S + (S-E_nu S)^2).

This follows by differentiating E_nu f twice, using (E_nu h)'=
E_nu h'+Cov_nu(h,S); if a change of chart depends on t, its effects
must be included in f_t and the actual log density. At (61) the
corresponding later conditional readout integrates over the original
labelled histories and the private pivot variables before they are
discarded, not over a product of separately averaged marks. For a genuinely assigned additive test
source, the same packet is the derivative of the connected logarithm
with two physical-source derivatives *and a distinguishable mixed-test
leaf*, with an additional term for J'' on a curved source path.

In [Kirk's v4 preprint](https://zenodo.org/records/21765806):
(55) p.63 and (61) pp.65-66 retain every source-dependent factor for
an assigned J. The bounds (62)-(63) on marked factors are at J=0;
Lemma 6.27 covers higher orders on the common tube for assigned species.
Formula (117) and Cor. 8.7 p.78 recombine connected coefficients from
all labels, and Cor. 8.12 p.80 supplies a neighborhood of analyticity.
The displacement equation (135) p.83 fixes the forward tangent;
Thm 8.28 p.86 and (152)-(153) concern one-/two-mark root estimates on
the common weak domain, not a bound for the full scalar Hessian on
[0,log 2] of this probe. The complete twice-differentiated estimate
around (181)-(182) (p.95) follows a running-coupling parameter and
reflected curvature insertions, not this fixed-beta displacement and
two-slice pin. The exact source-independent product algebra
does not determine f_t' and f_t'' or their contribution by itself.
For example a concrete analytic certificate would bound the **fully
normalized decorated** D on |z|=r>tau by M; Cauchy's bound then gives
|R|<=M(tau/r)^2/(1-tau/r). No numerical r,M for this curve or mixed
sign interval was identified. The [SU(2) companion](https://zenodo.org/records/21479499) and official
v4 deposit likewise did not supply the needed specification in the
checked passages. This is not a claim about every possible supplement
or about the lack of all-order formulas in the preprint.

## Same-carrier obstruction at the actual Wilson threshold

The following completions do not approximate or identify Kirk's J.
They show that the available structural information cannot decide the
comparison even with any specified finite number of forward mixed
Taylor coefficients and analyticity beyond the endpoint.

For k>=1 define Q_t^0=(1-h(t))(F_t)_*P+h(t)(F_-t)_*P with
h(t)=(t/tau)^(2k). It is a positive probability for -tau<=t<=tau,
has identical derivatives through order 2k at zero to the forward
geometric path, for all bounded tests (the difference of the two
pushes is O(t)), and equals R_W at tau. Its microscopic likelihood
is local and gauge invariant: both Jacobians depend on the same
marked link and its clover stencil, and the action ratio involves
only the six Wilson plaquettes incident to e.

Use z=(time 1,x,axis 1), a different link of the terminal plaquette.
It is absent from the coarse two-link products and from the six
changed plaquettes of e (temporal plaquettes touching e use axis 2,
not axis 1). The clover stencil also misses z. Hence both components
and their mixture keep the Wilson conditional q_E for z, given its
entire raw exterior E. This heat-bath density is proportional to
exp(beta sum_{i=1}^6 s(z A_i)) with six SU(2) staples after changing
loop orientations as needed. Write f=s(P_p(v)) and
K=f-E_qE f, so |K|<=2, E_qE K=0, and B and the subtraction c_p(C)
in g are exterior-measurable. K is smooth, gauge invariant, and uses
only the terminal plaquette and its staple neighbourhood. It is
independent of e, since no z-plaquette contains e.

For 0<delta<=1/4 let Q_t^plus/minus=(1 +/- delta*t^(2k+1) K)Q_t^0.
They are positive on the real segment, preserve the entire exterior
marginal (including the pin expectation) at every time, have the
same original e-link Ward score as Q_t^0, and all three share every
t-jet through order 2k. The full integral after summing all chart
labels is independent of which partition is used. At tau,

    D_0=0;
    D_plus/minus = +/- delta*tau^(2k+1) E_RW[B Var_qE(f)].

Indeed the exterior term c_p(C)+m drops against E_qE K; the term
f K integrates to Var_qE(f). The conditional density is bounded
below by exp(-12 beta) times Haar (six traces in [-1,1]), so taking
the infimum of squared-error losses over constant centers gives
Var_qE(f)>=exp(-12 beta)/4: each trace is one coordinate of a uniform
unit quaternion after Haar translations/inversion, whose variance
is 1/4. Thus the normalized comparator difference is zero for the
middle path, and has opposite nonzero signs separated from zero by
delta*tau^(2k+1) exp(-12 beta)/4 for the other two. For k=1, delta=1/4
this lower bound is tau^3 exp(-12 beta)/16. Because D(0),D'(0) and T
are exactly the same, these are also strict opposite signs of R-T
before the harmless pin normalization. A certificate preserving every
base denominator and the specified finite jets does not decide this sign.

The three mixed functions D(t), normalized by the total source mass
but not divided by the pin expectation, have holomorphic continuations
on |t|<1 (closed disk fits in the strip |Im t|<pi/2). At fixed raw
exterior the one-link clover on S^3 is q'=b-(b.q)q with r=|b|<=1.
Its explicit hyperbolic solution has denominator
cosh(rt)+a sinh(rt), a in [-1,1]; its Haar Jacobian is the inverse
cube of this denominator by conformal scaling on S^3. The real part
of the denominator for t=u+iv is cos(rv)(cosh(ru)+a sinh(ru)), strictly
positive in the strip. The formula is regular for b=0 (identity);
the link and Wilson traces are analytically continued in quaternion
coordinates, not by taking a complex real part. Uniform domination
on closed subdisks follows from compactness or the denominator lower
bound. Each complex push integrates to 1 by the identity theorem.
The mixture and the terminal factors are polynomial in t outside
these weights, and the exterior integrations of K vanish identically.
This establishes ordinary analyticity up to and past tau, not the
paper's particular norm, class of allowed J, or log-density radius.
It does not keep the full mixed Taylor germ, nor claim all admissible
source completions of Kirk behave this way.

The comparison for the actual Kirk finite law remains open. Do not
use any of the three completions as that law. The next admissible
calculation is a signed estimate on the recombined mixed Hessian or
the equivalent normalized decorated source packet for a demonstrably
matched microscopic source. OBL-030 and all Clay obligations remain
open; no uniform analytic, continuum, OS/Wightman, or mass-gap result.

[Exact arithmetic replay](../checks/mixed_taylor.py) and [the scoped Lean cross-check](../checks/KirkMixedTaylor.lean) verify the finite-jet and sign algebra, not the analytic measure or source identification.
