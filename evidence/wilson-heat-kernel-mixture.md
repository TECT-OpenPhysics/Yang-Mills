# The Wilson temporal kernel as a positive heat-kernel mixture

29 September 2026. One link in the fundamental SU(2) Wilson law, normalized Haar and beta in [1,2]. The auxiliary heat parameter is not the physical time step. The input is the positive Hartman–Watson density and Bessel transform in [Matsumoto–Yor, equations (2.8) and (2.10)](https://doi.org/10.1214/154957805100000159): its Laplace transform at mu squared over two is I_|mu|(r). The derivation below does not numerically evaluate the density.

## 2. Exact positive mixture, not a heat-kernel substitution

Let u(z)=ReTr(z)/2 and let h_s be the SU(2) heat kernel of exp(s Delta),
where Delta chi_n=-n(n+2)chi_n (unit-S^3 metric, not Delta/2).
Define

    pi_beta(ds) = 2 exp(-s) theta(beta,2s) ds / I_1(beta).

The substitution t=2s in the source transform gives, for every a>=0,

    int exp(-a*s) pi_beta(ds) = I_sqrt(1+a)(beta)/I_1(beta).       (H1)

At a=0 this is 1; pi_beta is a probability on strictly positive times.
At a=n(n+2), it equals q_n=I_(n+1)/I_1, precisely the pinned original
Wilson convolution eigenvalue. Thus, for every z in SU(2),

    kappa_beta(z) = exp(beta*u(z))/Z_beta
                 = int h_s(z) pi_beta(ds),
    Z_beta = 2 I_1(beta)/beta.                                (H2)

For completeness, pointwise interchange follows from |chi_n|<=n+1 and
sum_(n>=0) (n+1)^2 I_(n+1)(beta)/I_1(beta)<infinity. The positive Bessel
series gives factorial domination, uniformly for beta in [1,2].
The resulting absolutely uniformly convergent character series agrees
with the Wilson coefficients and hence the continuous Wilson kernel.

A positive mixture of heat times is not a claim of one deterministic heat time.
Neither s nor its mean is physical time.
No retiming, product-Haar substitution or alteration of M is made.

## 3. A new quantitative theorem at every endpoint

For every beta in [1,2] and z in SU(2), let the posterior mark have law
h_s(z) pi_beta(ds)/kappa_beta(z). Then

    E[1/S | z] <= 14 exp(5) < 3402.                           (H3)

This is a continuous, all-endpoint bound, not a finite sample observation.

Proof. Set k=n+1>=1. Tonelli, using nonnegative integrands, gives

    E_pi[S^-1 exp(-(k^2-1)S)]
      = int_(k^2-1)^infinity I_sqrt(1+a)(beta)/I_1(beta) da
      = (2/I_1(beta)) int_k^infinity v I_v(beta) dv
      = (beta/I_1(beta)) int_(k-1)^(k+1) I_v(beta) dv.          (H4)

The last equality uses I_(v-1)-I_(v+1)=2v I_v/beta. Integrate first
over a finite interval [k,R]; the residual integral over [R-1,R+1]
vanishes by the factorial bound below. No unproved cancellation of
infinite, divergent integrals is used.

For v in [j,j+1], j>=0, Euler's integral implies

    Gamma(v+1) >= int_1^infinity x^j exp(-x) dx
               = exp(-1) j! sum_(l=0)^j 1/l! >= exp(-1) j!.

The positive Bessel series and Gamma(v+l+1)>=Gamma(v+1) for integer
l>=0 and v>=0 (by its finite product recursion, not global monotonicity)
then give

    I_v(beta) <= exp(beta^2/4)(beta/2)^v / Gamma(v+1)
              <= exp(2)/j!,        beta in [1,2].              (H5)

This also controls v near zero, where assuming Gamma is increasing would
be wrong. The recurrence used in H4 only encounters v>=1.

The central heat kernel satisfies 0<=h_s(z)<=h_s(1). Its diagonal
expansion, Tonelli and H4 therefore imply

    E[S^-1 | z]
      <= kappa_beta(z)^-1 sum_(k>=1) k^2
                       E_pi[S^-1 exp(-(k^2-1)S)]
       = 2 exp(-beta*u(z)) sum_(k>=1) k^2
                              int_(k-1)^(k+1) I_v(beta) dv.   (H6)

The beta/I_1 factors cancel EXACTLY with Wilson normalization; losing
this cancellation needlessly enlarges the constant.
Each open bin (j,j+1) belongs to the windows k=j and k=j+1;
the missing k=0 window has zero weight. Hence the sum in H6 is bounded by

    exp(2) sum_(j>=0) [j^2+(j+1)^2]/j!
      = exp(2) [2 exp(1)+4 exp(1)+exp(1)] = 7 exp(3).

Since u(z)>=-1 and beta<=2, H3 follows. The strict numerical bound uses
exp(1)<3: 14*3^5=3402. Positivity, not evaluation of theta, justifies
all Tonelli steps. Off-diagonal heat series are dominated by their
positive diagonal sum. This completes the scoped analytic proof.

## 4. Retain the ACTUAL tilted row and vacuum

Use the previously pinned ungauged realization, q=b*Omega and

    sigma_U(dV) = product_e kappa_beta(U_e V_e^-1)
                  q(V) dm(V) / Ztilde(U).

At each finite L, q is the actual positive smooth compact-space function,
and the normalizer is finite and positive. No numerical evaluation of
Omega or replacement by a constant is used. Augment this law by

    sigmahat_U(dV,dS) =
       q(V)/Ztilde(U) product_e
       [h_(S_e)(U_e V_e^-1) pi_beta(dS_e)] dm(V).              (H7)

Its V marginal is EXACTLY sigma_U, which agrees with M on GI g and |g|^2.
Given BOTH endpoints U,V the marks factor, and q(V) cancels from their
conditional law. Consequently, H3 holds for every link, all U,V and L.
For any nonnegative endpoint-measurable coefficients a_e(U,V),

    E[sum_e a_e/S_e | U,V] <= 3402 sum_e a_e.                 (H8)

Clock-dependent arbitrary coefficients are not covered. Conditioning
only on U does not give independent clocks. If a gauge-averaged
realization is used, retain the gauge mark when asserting factorization;
the per-link bound survives its further averaging.

H3/H8 are independent of volume but are not estimates on the full B.
An inverse-time moment is not automatically a fixed-endpoint heat-score
second-moment bound. A Bismut/reverse-Poincare application under q requires
its own valid variance/conditioning proof.

The positive vacuum factor q in the conditional row is part of the original Wilson law. The mixture does not prove a bound on a gauge-invariant derivative form or a mass gap.
