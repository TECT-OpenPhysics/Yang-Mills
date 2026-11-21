# A finite Wilson interval for the full mixed Taylor remainder

21 November 2026. The carrier is the original periodic pure Euclidean
fundamental SU(2) Wilson lattice, \(L=N=16\), \(\beta\in[1,2]\),
\(a_s=a_t=1\), normalized Haar, same two adjacent time slices and finite
pin index \(n\ge1\). The clover time is \(\tau=\log 2\), not a transfer
clock. **There is no evaluated interval specific to Kirk's finite source
in this note.** We obtain an explicit Wilson-side interval and a rigorous
nonseparating envelope for any matched positive continuation.

## The interval and the comparison threshold

Write \(P\) for Wilson and \(R_W=(F_{-\tau})_*P\) for the inverse
geometric comparator, with the original clover flow \(F_t\) on the
one specified base link. Write \(f=s(P_p)\), \(s=\operatorname{ReTr}/2\),
and \(g=f-c(C)\) for the original terminal vacuum-coarse-centered
readout. Let \(B\) be the orbit pin on the base using the bounded
convention (the common factor \(z_n^{-12288}\) is omitted). Set
\(m_W=\mathbb E_{R_W}[Bg]/\mathbb E_{R_W}B\) and \(F=B(g-m_W)\);
here the scalar insertion \(F\) is distinct from the maps \(F_t\).

For a positive \(C^2\) family \(Q_t\) on the same original histories
with \(Q_0=P\) and the forward Ward tangent (135), set
\(D(t)=\mathbb E_{Q_t}F\), \(T=-D(0)-\tau D'(0)\). The total remainder
\(\mathcal R=\int_0^\tau(\tau-t)D''(t)\,dt\) obeys
\(\mathcal R-T=D(\tau)\). This integration by parts combines *all*
the private, retained and earlier-lift contributions from the
[Hessian split](pre-marginal-hessian.md), rather than bounding or
dropping any one contribution. \(T\) is the exact Wilson equality
threshold for a candidate with the **forward** initial tangent. The
ordinary inverse-push remainder has the opposite initial slope.

Put \(a=439/500\), \(z_j=(3/2)_j/(3)_j\) and
\(b_n=\min\{z_n^{4095},z_{3n}^{3840}\}\). The conclusions in the bounded
pin convention are:

$$
 |m_W|\le 439/250,\qquad |T|\le(28096/3125)b_n,\qquad
 \mathcal R-T\in[-(1817/500)b_n,(1817/500)b_n],\qquad
 \mathcal R\in[-(157809/12500)b_n,(157809/12500)b_n].
$$

The first two are Wilson-side bounds (the threshold uses the stipulated
forward Ward tangent). The last two are **conditional all-continuation
envelopes**, not evaluations for an identified source. If a probability
is paired with the literally normalized pin \(H_n\), multiply the bounds
for \(T,\mathcal R-T,\mathcal R\) by \(z_n^{-12288}\); \(m_W\) is unchanged.
Small numbers in bounded-pin units do not imply closeness after division
by the pin mass. The interval for \(\mathcal R-T\) contains zero.

## Proof of the explicit constants

**Heat bath.** Choose the coarse-unused terminal axis-1 link \(z\) at
spatial site \((1,1,1)\) and time 1. The clover flow changes only the
axis-2 link at that site at time 0. Neither its clover stencil nor a
Wilson plaquette containing that marked base link contains \(z\).
Thus \(P\) and \(R_W\) have the same conditional law \(K_E\) of \(z\)
given its entire raw exterior \(E\). It is the uniform unit quaternion
law weighted by \(e^{k\cdot z}\), \(|k|\le6\beta\le12\) (six unit
staples). At fixed \(E\), \(f=\ell(E)\cdot z\) with \(|\ell|=1\);
both \(B\) and \(c(C)\) are exterior-measurable.

Write \(Z(x)=\mathbb E_{\rm Haar}e^{xz_0}\). Rotational invariance
gives \(|K_E f|\le Z'(|k|)/Z(|k|)\), and the ratio increases since
its derivative is the tilted variance. The coordinate moments on
the three-sphere give \(Z(x)=\sum_{j\ge0}(x^2/4)^j/(j!(j+1)!)\).
For \(A_j=36^j/(j!(j+1)!)\), use \(Z(12)\ge\sum_{0}^{14} A_j\)
and \(6Z'(12)=\sum_{j\ge0}jA_j\). The successive term ratio of
\(jA_j\) is \(36/[j(j+2)]<1/2\) for \(j\ge15\), so

$$
 Z'(12)/Z(12)\le
 \frac{\sum_{j=0}^{14}j A_j+30A_{15}}{6\sum_{j=0}^{14}A_j}
 <439/500.
$$

The strict last inequality is rational. The same six-staple bound
holds at each temporal period at fixed spatial volume. Because the
coarse product map omits \(z\), it persists for the conditional
expectations of \(f\) given \(C\). Integrating against all bounded
coarse tests and using the [fixed-volume Perron limit](../evidence/fixed-base-disintegration.md)
proves \(|c(C)|\le a\) in the vacuum coarse law. The continuous
version extends the bound everywhere: the vacuum density is
strictly positive, and coarse product coordinates express the
conditioning by compact Haar integration with positive denominator.
This use of the temporal vacuum is already in the readout
definition; no \(N\)-limit is taken in the comparison itself.
Consequently \(|g|\le 1+a\), \(|m_W|\le 2a\), and integrating \(z\)
before evaluating the Wilson baseline gives \(|K_E g|\le2a\).

**Pin.** The pin is the orbit average of \(\prod_e q_e^n\),
\(q_e=(1+s(((h.U_0)_e)^{-1}u_e))/2\). Drop all factors off a
spanning tree, since they are at most 1. On a tree, integrating
one leaf vertex gauge at a time makes its edge argument Haar,
with \(n\)-th moment \(z_n\) independent of the parent (the
one-edge \(q_e\) has Beta\((3/2,3/2)\) law). This gives \(B\le
z_n^{4095}\). Alternatively split the product by its three spatial
axes and apply Hölder with exponent 3 to each axis-product.
Each axis has 256 disjoint cycles of length 16. Drop one factor
from each cycle and use the same Haar tree calculation on each
path. This gives \(B\le z_{3n}^{3840}\).

**Ward variance.** Let \(q\) denote the marked base link and \(b\) the
half-difference of its two clover staples (real quaternions). Write
\(r=|b|\le1\), \(Xq=b-(b\cdot q)q\), and \(W\) for the sum of its
six oriented Wilson staples. The same two staples occur with a sum
in \(W\); their sum has length \(2\sqrt{1-r^2}\). Thus
\(|W|\le4+2\sqrt{1-r^2}\). The Wilson Ward score
\(S=X\Phi-\operatorname{div}_{H}X\) in (135) is independent of \(z\).
Since \(\operatorname{div}_{H}X=-3b\cdot q\),
\(|X^2q|\le r^2\), and \(0\le b\cdot Xq\le r^2\), it follows that
\(|XS|\le\beta r^2(4+2\sqrt{1-r^2})+3\le(17/4)\beta+3\).
For the last inequality put \(x=\sqrt{1-r^2}\); \((1-x^2)(4+2x)\le
4+2x-4x^2\le17/4\). The derivative estimate \(|X^2q|\le r^2\)
also follows directly by differentiating \(Xq\): if \(u=b\cdot q\),
then \(X^2q=-(r^2-u^2)q-uXq\), with perpendicular terms.
The two Wilson Ward identities with tests 1 and \(S\) yield
\(\mathbb E_P S=0\) and \(\mathbb E_P S^2=\mathbb E_P XS\le23/2\).

Now \(T=-\mathbb E_P[B(g-m_W)(1+\tau S)]\). Integrate \(z\) first:
\(|K_Eg-m_W|\le4a\). Cauchy–Schwarz gives
\(|T|\le4ab_n\sqrt{1+(23/2)\tau^2}\).
The positive series for \(2\operatorname{arctanh}(1/3)\) gives
\(\tau<2/3+1/36=25/36\), by bounding the tail denominators below by
3. Thus the square root is \(<64/25\). Finally for any positive
endpoint \(Q_\tau\), \(|D(\tau)|\le(1+3a)b_n\), giving the stated
remainder envelope by interval addition. No positivity proof for the
pin denominator is repeated here.

## Why the interval cannot determine the actual sign

Even the entire exterior of this terminal link and finitely many
forward jets are insufficient. Take the [middle path](mixed-taylor-bound.md)
\(Q_t^0\) whose endpoint equals \(R_W\), with enough matching forward
jets. Keep its exterior, and change its conditional law only by the
normalized positive tilt \(L_\lambda=e^{\lambda f}/K_Ee^{\lambda f}\).
For the full path use the multiplier \(1-h(t)+h(t)L_\lambda\), with
\(h(t)=(t/\tau)^{2k}\) and \(k\) large. It preserves that exterior
law and all initial jets through \(2k-1\), stays positive on the real
interval, and is holomorphic as a mixed moment on \(|t|<1\) for
each fixed \(\lambda\). It leaves the original base-link Ward score
unchanged because the heat bath and its residual do not use that link.
There is no shared quantitative complex-norm claim as \(\lambda\)
varies and these are not Kirk-admitted sources.

Let \(\bar f_W=\mathbb E_{R_W}[Bf]/\mathbb E_{R_W}B\). With the exterior
fixed at that of \(R_W\), the possible \(\mathcal R-T\) for these
positive tilted paths fill the exact open interval

$$
 \mathbb E_{R_W}B\,(-1-\bar f_W,\ 1-\bar f_W).
$$

Indeed the exterior-dependent \(c(C)\) cancels in the difference.
Every conditional tilted mean of \(f\) is strictly increasing in
\(\lambda\) (its derivative is the strictly positive conditional
variance), with limits \(-1,1\) by full support on each heat bath.
Dominated convergence and the intermediate value theorem give the
claim after averaging the pinned exterior. Thus both signs, including
a symmetric open interval of radius \((61/500)\mathbb E_{R_W}B\),
are consistent with these shared data. This is sharp information for
that class, not for the unspecified Kirk family.

## What was checked in the preprint

[Kirk v4](https://zenodo.org/records/21765806) (55) and (61) concern an
assigned matching source. The closest additional estimate is Appendix
A, Theorem A.20 (233)–(238), pp.109–110, and Theorem A.23 / Corollary
A.24 (243)–(244), p.112. These include regular and irregular histories,
but differentiate the particular weak-coupling trajectory
\(u_0(g_{\rm c})=g_{\rm c}^2\), holding first-crossing depth within
a cell. They bound the fixed reflected curvature form and a defect
root, not this fixed-\(\beta\) clover path and orbit-pinned terminal
plaquette. A.20 expressly restricts its derivative direction, and
(234)–(235) take the passive source derivatives at \(J=0\).
The checked (135), (151)–(153) and scalar-source definitions did not
supply a finite clover \(J(\log 2)\) for this pairing. The official
deposit's verification appendix documents finite block-symbol constants,
not a table of this mixed integral.

Two closer-looking shortcuts also fail the scope check. Lemma A.15,
p.105, cancels a selected root-separating bridge for completed scalar
curvature packets in the weak terminal logarithm; its hypothesis is
not a general identity for the pinned plaquette and its private pairs.
Lemma A.17 introduces an ordered auxiliary pivot-jet polydisc
(222)–(226), pp.106–107. Its variables generate frame words on individual
pivots. Smooth splice factors are replaced by square-free jets at zero,
not evaluated as actual analytically continued cutoffs. The polydisc
radius is neither a measured clover amplitude nor a certification of
membership at \(\log 2\). In addition, matching the bare Wilson action
does not by itself place this lattice and coupling interval inside
the scheduled weak first-crossing class of pp.56–57.

There is an endpoint route if a source provides a matched original
joint density. For \(L=dQ_\tau/dR_W\) it needs only the two conditional
moments \(K_E L\) and \(K_E[fL]\) on the retained raw exterior:
\(D(\tau)=\mathbb E_{R_W,E}\{B[K_E(fL)-(c(C)+m_W)K_E L]\}\).
The part of \(L\) orthogonal to \(1\) and \(f\) under \(K_E\) is invisible
to the comparison. This equivalence follows from the remainder identity, not
a claim that the preprint supplies the two moments or an interval
for them. No source-specific sign, physical gap, or continuum result.

[Exact rational checks](../checks/wilson_taylor_interval.py) and
[Lean algebra](../checks/KirkWilsonInterval.lean).
