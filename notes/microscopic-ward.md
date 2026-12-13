# The microscopic clover insertion: parity, first nonzero terms and the missing finite source

13 December 2026. **Finite Wilson result, not a finite-source identification.**
The actual bare mark in [Kirk v4](https://zenodo.org/records/21765806),
(126) and (135), has zero time-odd pairing. Its remaining pinned exterior
insertion is **not identically zero** as a function of the Wilson coupling.
This does not fix its sign at a specified coupling in [1,2], or identify
a probability at finite source amplitude. We keep these two questions separate.

## Setup and result

Take pure fundamental SU(2), normalized Haar, untwisted periodic Euclidean
four-dimensional lattice with spatial side and temporal period 16, unit
spacings, and Wilson probability $P_\beta$ proportional to
$\exp(\beta\sum_p s(P_p))$, $s=\operatorname{ReTr}/2$. Omit the constant
action offset. The interval of interest is $1\le\beta\le2$; we **also**
continue this finite model to a neighborhood of zero to test whether a
function vanishes identically. This is not a weak-coupling limit or an RG
trajectory. Source time $\tau=\log 2$ is not a transfer-clock change.

At spatial $x=(1,1,1)$ on slice 0 mark the axis-2 link $q$. Let $A,D$
be the three-link paths completing the positive and negative axis-1
plaquettes before the final inverse of $q$. In unit quaternions put
$b=(A-D)/2$, $Xq=b-(b\cdot q)q$, with all other links fixed.
Write $S=X\Phi-\operatorname{div}_H X$ for the **forward** score (135),
$\Phi=-\beta\sum s(P_p)$ up to a constant.
Let $B$ be the vertex-gauge average of the product over slice-0 links of
$((1+s(v_e^{-1}U_e))/2)^n$, integer $n\ge1$. The target $v$ is identity
except that the axis-2 links at $x+\hat1,x-\hat1$ are $H,-H$,
$H=\operatorname{diag}(i,-i)$. The pin is held fixed when differentiating.

Use the [reflected single-link exterior](reflected-exterior.md): $f_\pm$
are the same positive (1,2) plaquette traces on slices $\pm1$, and $c_+$
is the conditional mean of $f_+$ in the original spatial Wilson vacuum
given the straight two-link coarse products on slice 1. Keep the subtraction
on slice **+1**. The reference $m_W$ is the normalized $B$-pinned mean
of $f_+-c_+$ under the inverse clover push at $\tau$.
Put $G=f_- - c_+ -m_W$ and abbreviate expectations by $P=P_\beta$.
Then, exactly,

$$
 P[B(f_+-f_-)S]=0,\qquad P[BS]=0,\qquad
 I_n(\beta):=\frac{P[BGS]}{P[B]}
 =\frac{P[(XB)(f_- - c_+)]}{P[B]} .
$$

For any differentiable path of probability densities starting at $P$
with density derivative $S$ relative to $P$, this is the first derivative
of its pinned exterior mean. Here $m_W$ is independent of the source
parameter. Define $r=n/(n+3)$ and $a=n(n-1)/((n+3)(n+4))$. We obtain

$$
 I_n(\beta)=
 \begin{cases}
 -a(a^3+r^6)\,\beta^4/512+O_n(\beta^5),& n\ge2,\\
 -\beta^5/1610612736+O(\beta^6),& n=1 .
 \end{cases}
$$

For each fixed $n$ the insertion is strictly negative for sufficiently
small positive $\beta$ and has **at most finitely many zeros on [1,2]**.
The exceptional set has not been located or shown empty. No uniformity
in $n$ or volume is asserted.

## Two reflections and a one-link evaluation

Time reflection through the sites at 0 and 8 exchanges the adjacent
plaquettes. It leaves the spatial field $X$, the pin, Haar and the Wilson
action invariant, hence $S$ is even. This proves the first cancellation.
In fact the conditional odd pairing vanishes even given the two fixed
boundary slices, by the same change of variables. The same argument
applies to every iterated adjoint mark $S_0=1$,
$S_{j+1}=S S_j-X S_j$. These are determined by repeated integration by
parts, $P[h S_j]=P[X^j h]$ for smooth tests, not automatically the
derivatives of an assigned source.

Independently reflect the first spatial coordinate about 1 modulo 16 and
globally conjugate by a matrix taking $H$ to $-H$. The target is fixed:
its two exceptional links are interchanged and their colors reversed.
The pin is invariant, also for reversed edges by invariance of the trace
under inversion and cyclic permutation. The two paths $A,D$ exchange
up to conjugation; $X$ and $S$ are odd. This proves $P[BS]=P[XB]=0$.
Equation (135) applied in the $q$ fibre now gives the displayed identity
for $I_n$: $X$ differentiates neither adjacent slice. No differentiation
of the coarse conditional mean is needed. Spatial reflection exchanges
the **right and left** plaquettes; it does not fix the one-sided readout.

For an exact evaluation of the marked link, first replace the gauge
average by its representative inside the full invariant integral
(change variables by the gauge transformation at slice 0, including
temporal links). This works for $XB$ by equivariance. Write the
representative pin as $B_{\rm rest} ((1+v\cdot q)/2)^n$ with $v=1$
on the marked link. Given all links except $q$, let $k$ be $\beta$
times the sum of its six oriented staples. Define

$$
 Z(k)=\sum_{j\ge0}\frac{(|k|^2/4)^j}{j!(j+1)!},\quad
 H_j=2^{-j}(1+\partial_v)^j Z,\quad
 W_n=\frac n2\big[(b\cdot v)H_{n-1}-\partial_b\partial_v H_{n-1}\big].
$$

The derivatives act on $k$, holding the staple vectors fixed. The Haar
moments on the three-sphere give $Z=\int e^{k\cdot q}\,dq$.
Differentiating under this compact integral inserts the indicated linear
coordinates. Since $X(v\cdot q)=v\cdot b-(v\cdot q)(b\cdot q)$, the result is

$$
 I_n=\frac{P_{\setminus q}[B_{\rm rest}(f_- - c_+)W_n/Z]}
 {P_{\setminus q}[B_{\rm rest}H_n/Z]} .
$$

Here the remaining marginal is the actual Wilson one; this deletion of
the **base** link is a second calculation, not a redefinition of the
terminal exterior. The formula is exact at every stated coupling but is
not a numerical evaluation of the outer average. In particular, taking
$b=v$ or $b=-v$ gives strictly opposite signs of $W_n$ by full support.

## Proof of the coupling coefficients

**Slab calculation.** Integrate all temporal connectors, independently
slab by slab, before expanding the spatial action. The compact one-slab
factor between spatial fields $U,V$ is

$$
 \int \exp\!\left(\beta\sum_{e=(i,j)}
 s(U_e h_j V_e^{-1}h_i^{-1})\right)\prod_i dh_i
 =d(\beta)+\frac{\beta^4}{64}\sum_p f_p(U) f_p(V)+O(\beta^6),
$$

where $d(0)=1$ collects spatially constant terms through order five.
Every Taylor multigraph has even degree at each vertex by $h_i\mapsto-h_i$.
On the bipartite spatial torus its total edge multiplicity is even.
A forest of distinct edges with repetitions contributes only a scalar:
integrate one leaf connector at a time. The only remaining graph through
order five is a simple elementary square. Invert traces to follow the
cycle. Successive Haar contractions
$\int s(Ah)s(h^{-1}B)\,dh=s(AB)/4$ give $4^{-3}$; the last conjugation
average gives the two normalized traces. The four distinct edges cancel
the Taylor factorial. Compactness gives a uniform Taylor remainder here.

At zero coupling the [spatial vacuum](../evidence/fixed-base-disintegration.md)
has density one. Its density derivative is the spatial plaquette sum:
the transfer has a half spatial weight on each side and zero first
temporal derivative. Differentiating the simple eigenpair at the constant
rank-one kernel gives half the spatial sum for the normalized eigenvector
and hence the full sum for its square. Thus $c_+(0)=0$ and
$c'_+(0)=1/4$ pointwise. Indeed the four edges of the readout are
coarse-unused and Haar-independent on each coarse fibre; only the same
plaquette survives pairing, with Haar second moment $1/4$.

With only scalar slab factors the base integral of $XB$ vanishes by
spatial reflection, even including the spatial action. Through degree
five at most one slab can have a nonconstant factor. It must touch the
base and the observed slice: otherwise one obtains a zero base integral
or an independent readout whose zeroth and first coefficients multiply
a Haar-mean-zero terminal plaquette. In particular the $c_+$ term cannot
contribute: it starts with a constant times $\beta$. Equivalently one
can subtract this constant everywhere because $P[XB]=0$ exactly.
For $f_-$ only the slab from slice 15 to 0 survives. Pairing its terminal
plaquette with $f_-$ gives $1/4$ for the same square and zero otherwise.
The first-order terminal spatial action gives zero: the Haar integral of
three elementary plaquette traces vanishes by edge-center parity. If two
squares coincide a single trace remains odd on an edge; distinct squares
share at most one edge, so the third cannot cover their symmetric difference.
Hence the net leading factor is $1/256$. At order five only the extra
**base** spatial action is relevant when the fourth coefficient vanishes.

**Pin moments.** In the representative pin at zero coupling the links
are independent. For a link $Y$ centered at unit $v$,

$$
 E Y=r v,\qquad E[4YY^T-I]=a(4vv^T-I).
$$

These follow from the Beta$(n+3/2,3/2)$ law of $(1+v\cdot Y)/2$.
For an independent product the two multipliers multiply: condition on
one factor and use orthogonality of quaternion multiplication, also for
inverted links. Thus $A,D$ have centers $H,-H$, multipliers $r^3,a^3$
and are independent of each other and $q$. Put $u=A\cdot q$, $w=D\cdot q$.
Since $H$ is perpendicular to the identity quaternion,

$$
 E[A\cdot D]=-r^6,\quad E u^2=(1-a^4)/4,\quad E[uw]=-r^6(1-a)/4.
$$

The normalized Haar integral of $(XB)u$ equals
$E[4(b\cdot q)u-b\cdot A]$ by $\operatorname{div}_H X=-3b\cdot q$.
It is $2E[u^2-uw]-(1-E[A\cdot D])/2=-a(a^3+r^6)/2$.
Multiplication by $1/256$ proves the first coefficient. Normalization
of the pinned expectation is harmless at its first nonzero order.

**The exceptional linear pin.** For $n=1$ the fourth coefficient is zero.
After dividing by the pin integral, the differentiated $q$ factor is
$v\cdot b-(v\cdot q)(b\cdot q)$ against uniform Haar. It is even in $q$,
so one further spatial action plaquette must contain $q$. For its staple
$C$, multiplying by $(A\cdot q)(C\cdot q)$ and using the second and fourth
sphere moments gives

$$
 \frac{5(v\cdot b)(A\cdot C)-(v\cdot A)(b\cdot C)
              -(v\cdot C)(b\cdot A)}{24}.
$$

For $C=A,D$ the expectation is zero: the first and second moments of
the distinct staples have means parallel to $H$ and isotropic second
moments, and $v\perp H$. The two other spatial staples are independent
of $A,D$ with mean $r^3v$. Each contributes
$r^3[4/8-(1+r^6)/2]/24=-r^9/48$. Thus the coefficient is
$-r^9/6144$ with $r=1/4$. The pin denominator cannot affect it because
all lower numerator coefficients vanish.

**Analyticity.** At fixed spatial volume the gauge-averaged transfer
is an analytic compact integral operator on continuous functions. At
each real coupling its strictly positive kernel has a simple isolated
top eigenvalue. Locally the resolvent Neumann series on a small isolating
circle gives an analytic rank-one projection, hence a locally analytic
positive eigenvector for real parameters. Fibre integration of its square
and division by a strictly positive continuous denominator on the compact
coarse space preserve local analyticity. The remaining finite integrals
are analytic, and $P[B]>0$. These neighborhoods cover the real segment
from zero through 2. A nonzero Taylor coefficient excludes an identically
zero function; infinitely many zeros in the compact interval would have
an accumulation point. This reasoning supplies no effective zero-free
interval inside [1,2].

## Where the finite-source conclusion stops

In the [118-page v4 manuscript](https://zenodo.org/records/21765806),
(55) and (61) retain all factors for a specified physical source.
Lemma 8.31 (pp.87–88) transports the marked score by conditional
expectation; (159)–(160) concern one stress insertion with other
observables. The contact hierarchy (162), p.89, is a continuum Ward
identity. None of these steps identifies a finite microscopic source path
at the chosen clover time. A complete vector field is not by itself a
law for the variable $J$.

The distinction is testable. The geometric push has second density
derivative $S^2-XS$ at zero relative to $P$, whereas the normalized
multiplicative tilt by $\exp(tS)$ has $S^2-P[S^2]$. Their difference
paired with $XS$ is $-\operatorname{Var}_P(XS)<0$, since $P[XS]=P[S^2]$
by (135). To see strictness set $A=H,D=-H$ and the other four staples
to the identity. Then $XS=4\beta+3$ at $q=1$ and $XS=0$ at $q=H$.
Continuity and full support suffice. Both paths are time-even and have
the same first mark. Neither is being assigned to Kirk, and this
separation concerns $XS$, not the desired scalar at the endpoint.

There is also an obstruction for the **specified odd scalar** if only
the initial mark is imposed. In the [reflected test](reflected-exterior.md)
take the interpolating law there and multiply it by the normalized
positive-side factor alone, $1-h+hH_+$. The first derivative is still
the forward mark for even order at least two. At the endpoint the past
mean is unchanged, while the future mean moves strictly with the tilt
by positive conditional variance. The odd pairing therefore need not
vanish. Using both factors instead preserves parity while changing the
exterior integral. These are information tests, not rival assignments
of a source admitted by the preprint.

Here is a smaller sufficient transport check. For a matched path with
$Q_0=P$ differentiable in total variation, write
$E_s[h]=Q'_s[h]-Q_s[Xh]$ and let $F_t$ be the flow of $X$. Assume
continuous differentiability on the segment. For each
$C=1,f_+-f_-,G$ the exact formula is

$$
 Q_\tau[BC]=P[(B\circ F_\tau)C]+
 \int_0^\tau E_s[(B\circ F_{\tau-s})C]\,ds .
$$

Differentiate $Q_s[(B\circ F_{\tau-s})C]$; $XC=0$.
For the odd test the first term vanishes by reflection. For the
exterior insertion the first term is the forward geometric quantity,
not the inverse reference. Three integrated residuals, or bounds on
their relevant combination, suffice. A matched tangent fixes $E_0$
but does not determine these integrals. Recombine all regular and
irregular labels on the [joint decorations](../evidence/pre-marginal-insertion.md)
before division. **The finite-source odd defect, exterior value and
comparison sign are open.** No continuum, physical-sector or mass-gap
conclusion follows.

[Exact arithmetic](../checks/microscopic_ward.py) checks the tube, radial
pin derivatives and the linear-pin exception by independent cubature.
[Lean](../checks/KirkMicroscopicWard.lean) checks scalar parity, contraction
algebra, coefficient signs and the residual ratio, not the full measure
or source matching.
