# Bounds on the discarded terms of a Wilson block-Schur form

12 November 2026. This is an operator derivation **conditional on the Wilson covariance and kernel bounds explicitly stated below**. All estimates are on the regulated law. The nonnegative off-block form has not itself been bounded here.

## Scope and admitted inputs

Keep pure d=4 SU(2), fundamental Wilson ReTr/2, normalized Haar, every
ordinary periodic spatial L=16m, m>=1, coarse L/2, beta in [1,2],
a_s=a_t=1 and physical time 2*a_t. Retain all independent product-block
directions with w_e=exp(6*pi*beta*k)/3, k=1,2, and wmax=exp(12*pi*beta)/3.
No cutoff, volume or reconstruction limit is removed.

Use the actual nu=Omega^2 Haar, q=b Omega, r=Omega/b and
sigma_U(dV)=K_1(U,V)q(V)dV/(lambda_bar r(U)). Mtilde is the full reversible
positive semidefinite Markov lift; M is its gauge-invariant restriction.
Write Mvec for the componentwise full lift. The original input is every
g in GI cap ker E_C, with E2(g)=||g||^2-||Mg||^2. No Q/M commutation,
physical retiming or replacement of the Perron law is assumed.

Let Y=sqrt(W) grad log q and C(U)=Cov_(sigma_U)(Y). All frames are the
fixed left-link unit-S3 frames. XPL-1459 proves, on every original volume,

    0<=Mtilde C<=cI,            c=34 beta wmax,
    C-Fraw<=18 beta W,
    (Fraw)_xx<=3 beta^2 wmax I.                           (S1)

Here Fraw is the RAW temporal-score covariance, not sqrt(C). A source block
x has three outgoing links, each with a three-dimensional adjoint tangent
space, hence block size 9. Its temporal score has squared norm at most
3 beta^2. With source-block pinching Dcal, S1 gives

    0<=Dcal C<=kI,             k=(18 beta+3 beta^2)wmax.   (S2)

Only hash-pinned local proofs XPL-1459 and XPL-1461 are used as premises.
No new external source theorem is admitted.

## Field pinching and bounded multiplication transport

Set F(U)=sqrt(C(U)), Ds=Dcal F and O=F-Ds. We distinguish the matrix
field Mtilde C from operator composition on vector fields. In products
below, F, Ds and O mean multiplication operators, while Mvec acts on the
configuration variable. At each fixed L these are bounded operators:
C is a bounded continuous positive field and its square root is continuous.
No derivative of sqrt(C), inverse covariance, or uniform spectral floor is
needed.

For the constant source-block projections P_x,

    P_x F^2 P_x-(P_x F P_x)^2=P_x F(I-P_x)F P_x>=0.

Summing the diagonal blocks proves

    0<=Ds^2<=Dcal C<=kI,            ||Ds||<=sqrt(k).       (S3)

The other key estimate is

    ||Mvec F||=||F Mvec||<=sqrt(c).                       (S4)

For a fixed output vector a, row Cauchy-Schwarz gives

    |a* Mvec(Fp)(U)|^2
       <=(a*(Mtilde C)(U)a) Mtilde(||p||^2)(U)
       <=c||a||^2 Mtilde(||p||^2)(U).

Taking the supremum over unit a and integrating by stationarity proves the
first norm bound. Adjointness gives the other one. This permits arbitrary
complex adaptive p and incurs no trace, number of links or source-block
count. Independently, row matrix Jensen followed by reversibility proves
||F Mvec p||^2<=int p*(Mtilde C)p dnu. Neither proof claims F itself is
uniformly bounded.

## Exact positive remainder and explicit constants

Define self-adjoint operators on the full vector L2 space by

    A=F Mvec F,             Poff=O Mvec O,
    Bswap(U,V)=sigma_U(dV) F(V)F(U),
    Kcomm=A-Bswap.

Poff is NOT the coarse conditional projection Q_nu. The reversible edge
measure d pi=dnu(U)sigma_U(dV) makes Bswap self-adjoint. XPL-1461 proves
||Bswap||<=c and identifies Kcomm with the quadratic form whose kernel is
[F(U),F(V)]. Positivity of Mvec gives A,Poff,Ds Mvec Ds>=0.

The exact noncommutative identity is

    A-Poff=F Mvec Ds+Ds Mvec F-Ds Mvec Ds.                (S5)

S3-S4 bound the two mixed terms by sqrt(c k), and
0<=Ds Mvec Ds<=kI. Write r0=2 sqrt(c k). Therefore

    -(r0+k)I<=A-Poff<=r0 I,
    Poff-(c+r0+k)I<=Kcomm<=Poff+(c+r0)I.                 (S6)

In particular,

    ||Kcomm-Poff||<=h,       h=c+2sqrt(c k)+k,
    Kcomm>=-cI.                                             (S7)

These are actual all-volume bounds for the remainder DIFFERENCE, not bounds
on Poff or Kcomm separately. All constants are independent of L. On the
retained coupling interval, AM-GM gives the explicit envelope

    h<=(104 beta+6 beta^2)wmax(beta)<=232 wmax(2).         (S8)

Uniform upper boundedness of the strong Kcomm form is equivalent, up to
these constants, to uniform upper boundedness of Poff. Namely

    Poff<=q0 I  implies Kcomm<=(q0+c+r0)I,
    Kcomm<=d0 I implies Poff<=(d0+c+r0+k)I.               (S9)

The equivalence is ONLY between these stronger Schur operator conditions.
It is not an equivalence with the original J/E2 or R_(1/2)J/E2 target.
Even a divergent Poff sequence would not alone be an admissible divergence
of the original observable quotient.
