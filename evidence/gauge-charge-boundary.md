# Gauge-variant contraction and a gauge-invariant counterexample to charge domination

7–14 October 2026. Here GI means gauge-invariant. The symbol Omega denotes the normalized positive finite-volume transfer eigenfunction. Set b to the spatial half-Wilson weight and K_1 to the normalized product temporal Wilson kernel. Q_nu denotes the kernel of conditional expectation E_C on the coarse straight two-link products under nu. These conventions are used throughout the two derivations.

## Model and precise sector distinction

Keep pure d=4 SU(2) fundamental Wilson, ReTr/2, normalized Haar, all ordinary
periodic L=16m with m>=1 and coarse L/2, beta in [1,2], a_s=a_t=1 and the
original physical time 2*a_t. The disjoint product blocks have k=1,2 and
original weights w_e=exp(6*pi*beta*k)/3. No regulator or volume limit is removed.

Use the actual positive normalized Omega, b, q=b Omega, r=Omega/b,
K_1 q=lambda_bar r, and nu=Omega^2 m. The full
ungauged Markov lift is

    Mtilde f(U)=int K_1(U,V)q(V)f(V)dm(V)/(lambda_bar r(U)).

It is self-adjoint, positive semidefinite and Markov in L2(nu). Its GI
restriction is the original M. The target is still

    ||Bg||^2<=K(beta)<g,(I-M^2)g>_nu, g in GI Q_nu,

with K independent of L and bounded on [1,2]. The theorem below instead
concerns the gauge-variant complement. These are different spaces.

For each spatial vertex x, let G_x(h) be the gauge action supported at x,
and P_x f(U)=int_SU2 f(G_x(h)U)dh. The actual nu is gauge invariant, so P_x
is an orthogonal Markov projection on L2(nu). Actions at different vertices
commute, including the left/right actions on a shared link. All P_x commute,
and P_G=product_x P_x is the full GI projection. This is not the coarse
conditional expectation E_C. Mtilde commutes with every P_x because b,Omega
and q are GI and K_1 is invariant under simultaneous gauge transformations.

## Actual local kernel minorization

A vertex has six incident oriented spatial links. Only these six temporal
factors change under V -> G_x(h)V. Each fundamental trace lies in [-1,1],
so, with every normalization retained,

    exp(-12 beta)<=K_1(U,G_x(h)V)/K_1(U,V)<=exp(12 beta).   (G1)

Gauge invariance gives q(G_x(h)V)=q(V), and Haar measure is unchanged.
Average the upper bound in G1 over h. With

    delta=exp(-12 beta), rho=1-delta,

the actual row kernels satisfy

    Mtilde(U,dV)>=delta (Mtilde P_x)(U,dV).                (G2)

G2 is an entrywise kernel inequality. It is not directly used as Loewner
order. Instead define

    R_x=(Mtilde-delta Mtilde P_x)/(1-delta).                (G3)

Its kernel is nonnegative and each row integrates to one. It is self-adjoint
because Mtilde and P_x commute and are self-adjoint. Thus it preserves nu;
conditional Jensen proves contraction in each Lp(nu), 1<=p<=infinity.
It commutes with P_x. On ker P_x, Mtilde=rho R_x, hence

    ||Mtilde^n f||_p<=rho^n||f||_p,  P_x f=0.             (G4)

This includes L infinity for ONE specified null sector. It uses no global
density ratio, independent-link replacement or unknown Perron lower bound.

## Full non GI contraction in L2

For each subset S of the finite vertex set define the mutually orthogonal
joint projections

    E_S=product_(x in S)(I-P_x) product_(x notin S)P_x.

They sum to I, commute with Mtilde, and E_empty=P_G. For nonempty S choose
any x in S; Ran E_S lies in ker P_x, so G4 applies. Orthogonality of the
output sectors then gives, with NO number-of-sectors factor,

    ||Mtilde(I-P_G)||_(2->2)<=rho=1-exp(-12 beta).          (G5)

In particular, delta>=exp(-24) on the requested coupling interval. It follows
by the norm-convergent Neumann series on ker P_G that

    ||(I-Mtilde)^(-1)|_(ker P_G)||<=delta^(-1)=exp(12 beta). (G6)

G5-G6 are gauge-VARIANT statements. They establish nothing about contraction
on centered GI observables. The full orthogonal direct-sum argument is L2;
no L infinity direct-sum estimate is inferred from it.

## Actual admissible witness against charge domination

Use the existing coarse map C_i(y)=U_i(2y)U_i(2y+e_i). Let f(U) be the
fundamental trace of the fine (1,2) plaquette based at (1,1,1), and put

    g=Q_nu f=f-E_C f.                                    (C3)

All four fine links of that plaquette have odd transverse third coordinate,
so none occurs in a retained coarse two-link path. For each fixed coarse
configuration the actual conditional density is smooth and strictly positive
with respect to product residual Haar. Varying one unused plaquette link
changes f continuously from 1 to -1 while keeping C fixed. Positive open
neighborhoods, not single points, imply Var(f|C)>0 and hence g!=0.

The actual law is GI and C is gauge equivariant, so E_C commutes with the
gauge action. Thus g is GI, centered and belongs to the ORIGINAL Q_nu.
No Haar replacement or uncomputed approximate centering is used.

The previously proved finite transfer injectivity applies: every Wilson
Peter-Weyl multiplier is strictly positive for beta>0, and multiplication
by positive b and Omega preserves injectivity. Hence Mg cannot be constant:
its mean is zero, and Mg=0 would imply g=0. The actual compact smooth kernel
makes Mg smooth. The configuration manifold is connected, every retained
weight is positive, and the full tangent frame spans it. Therefore

    ||Bg||^2>0,                 N_G Mg=0.                (C4)

Consequently no finite constant D, even depending on L, can give
||Bh||^2<=D||N_G^(1/2)Mh||^2 for all original GI Q_nu inputs. This rules out
the charge-count replacement already on the actual law. It does NOT make
E2(g) zero or show that ||Bg||^2/E2(g) diverges. C4 is not a refutation of
the original uniform observable inequality.
