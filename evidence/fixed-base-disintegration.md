# The finite periodic Wilson law conditioned on a base slice

18 November 2026. The public derivation keeps the full temporal return kernel; its limit is only at fixed spatial volume. The flow convention is from pp. 82–83 of [Kirk's v4 preprint](https://zenodo.org/records/21765806).

## Carrier, mark and readout

Use normalized product Haar m on the 3·16³ spatial SU(2) links of an
untwisted periodic pure d=4 Wilson lattice, a_s=a_t=1, beta in [1,2].
Write s(P)=ReTr(P)/2. Kirk v4 p.3, §1.1 and Proposition 1.2 use
w=c_rho(1-s) for the fundamental representation and exponent -sum w/u.
Set the *bare* u=c_rho/beta. This identifies the microscopic finite Gibbs
densities; it does not establish membership in the weak RG trajectory.
Use period N=16 first, then increasing integer temporal periods at the
same spatial L and beta. The endpoint row is one slab. The parent
two-step physical clock 2 a_t and the original coarse L/2 stay fixed.

Keep exactly the XPL-1463 profile at x=(1,1,1), e=(x,2) at time 0,
and g_p=(I-E_C)s(P_{+1,2}(x)), with the vacuum conditional-centering
version fixed once, including in finite-period tests. It is bounded,
gauge invariant and nonzero. X=Xcl in (126) acts only on the base
spatial link. It leaves both adjacent temporal transports and the
terminal readout unchanged. Write phi_t for its complete flow,
tau=log 2, H=diag(i,-i); U0 has only the two nonidentity spectator
links H and -H specified in the parent contract. Uplus=phi_tau U0
and Uminus=phi_(-tau) U0 have e values (4I±3H)/5. The flow parameter
has no physical time dimension here.

## Original joint law and its conditional row

Let b(u) be the spatial half-plaquette Boltzmann weight,
k(u,w)=exp(beta sum_e s(u_e w_e^-1)). The Wilson transfer kernel
T(u,v)=b(u)b(v) int k(u,h.v) dh is separately gauge invariant,
symmetric, strictly positive and continuous. T_n denotes its n-fold
kernel with respect to m. Glue the N-1 return slabs, leaving the
outgoing temporal links h and the next raw spatial configuration v
unintegrated. The resulting density with respect to dm(u)dh dm(v) is

    b(u)b(v) k(u,h.v) T_(N-1)(v,u) / Tr(T^N).

Put w=h.v. This is an invertible Haar-preserving substitution at fixed h.
Both b and the return kernel lose their h dependence. The u marginal is
T_N(u,u)/Tr(T^N), and conditioning on u gives the normalized density

    D_N(u,w) = b(u)b(w) k(u,w) T_(N-1)(w,u) / T_N(u,u).       (1)

Indeed integrating the numerator in w restores the Haar projection next
to the separately invariant return kernel and produces T_N(u,u).
This is the transported endpoint w, as in the original fixed-base sigma.
For the GI g_p, g_p(h.v)=g_p(v). The displayed version is continuous
and its denominator is positive at every base, including U0.
The finite periodic response uses D_16 in both integrals.

Let lambda, Omega>0 be the simple Perron pair of the finite-volume
transfer, normalized by ||Omega||_2=1, P=|Omega><Omega|, A=T/lambda,
gamma=||A-P||<1 at each fixed L,beta. For f_x=T(x,.)/lambda, n>=3,

    lambda^(-n) T_n(x,y) = <f_x,A^(n-2) f_y>,
    <f_x,P f_y> = Omega(x)Omega(y).

The kernel error is at most sup_x ||f_x||_2² gamma^(n-2). Compactness and
min Omega>0 allow division in (1), uniformly in the two endpoints. Hence

    D_N(u,w) -> d sigma_u/dm(w)
             = b(u)b(w) k(u,w) Omega(w)/(lambda Omega(u)).      (2)

This proves temporal-vacuum convergence for these conditioned adjacent
slices, including the specified points. It uses the fixed-regulator
spectral separation already proved for T. No estimate uniform in spatial
size, weak coupling, or removed lattice spacing enters this argument.

## The finite geometric after-law

Let F_t act by phi_t on the marked base and by the identity on all
other independent microscopic links. The finite geometric continuation
is Q_t=(F_t)_*P_N. In original coordinates its full likelihood ratio is

    exp[Phi(omega)-Phi(F_-t omega)] Jac_H(F_-t)(omega).

Its tangent is exactly X Phi-div_H X, Kirk (135). In (u,w) coordinates
the before-law is h_N(u)D_N(u,w), h_N=T_N(u,u)/Tr(T^N). The after-law
density is h_N(phi_-t u) Jac_H(phi_-t)(u) D_N(phi_-t u,w).
Both the base weight and the Jacobian cancel upon conditioning at the
same new base u. Thus the after-row is **D_N(phi_-t u,w)**. Taking (2)
gives the after-row sigma_(phi_-t u) with the same forward orientation.

Let m_g(u)=int g_p d sigma_u. At fixed U0 the geometric forward shift is
m_g(Uminus)-m_g(U0), while the original APP comparison is
m_g(Uplus)-m_g(U0). At fixed Uplus, the forward push instead gives
m_g(U0)-m_g(Uplus), exactly the negative of the APP response. An inverse
push at fixed U0 gives exactly the APP response. Following the transported
base *along with the measure* keeps the conditional expectation constant.
The identical formulas hold before temporal removal with m_g replaced by
int g_p D_N dm; the two oriented comparisons must use the same period.

More explicitly let A_w=s(w_e^-1), B_w=s(H w_e^-1) and write E0 for
expectation under sigma_U0. Set ell_±=exp(beta[-A_w/5 ± 3 B_w/5]).
The geometric forward and APP shifts at fixed U0 are respectively

    Delta_-=Cov_0(g_p,ell_-)/E0 ell_-,   Delta_+=Cov_0(g_p,ell_+)/E0 ell_+.

The full endpoint densities are different: the minus/plus likelihood
ratio is proportional to exp(-6 beta B_w/5), nonconstant on open sets
of positive mass. This does not decide their pairing with this one g_p.
For that observable the exact remaining difference is
E0[g_p(ell_-/E0 ell_- - ell_+/E0 ell_+)]. No sign or value is available.
The previously computed 3/5 changes a configuration value.

A symmetry check does not remove the last pairing: reflection in the
1-coordinate through x accompanied by constant conjugation taking H to
-H interchanges the displaced configurations but also interchanges the
two neighboring plaquettes. They are different probes: varying only the
coarse-unused outer 2-link of the positive plaquette changes its trace
without changing the other trace or the coarse centering. Conjugation
alone preserves traces and cannot exchange these endpoints, whose marked
positive plaquette traces are +3/5 and -3/5. No numerical scalar mismatch
is inferred from these tests.

At first order the source Ward insertion S=X Phi-div_H X has a definite
interpretation. Differentiating Q_t at zero on the finite compact manifold
and conditioning the score gives

    Cov_(P_N)(g_p(w),S |u) = -X_u int g_p(w) D_N(u,w) dm(w).

Indeed the derivative of the normalized conditional density is the
derivative of the joint density minus its conditional normalization,
equivalently -X_u D_N. For the limit the endpoint derivative also
converges: replace one f_x in the sandwich by X_x f_x, bounded in L² at
fixed volume by smoothness on the compact group; differentiate both slots
on the diagonal. This gives at U0 the value -Cov_0(g_p,beta B_w).
This is an identity of first variations, valid without assuming a finite
source exponentiation. Its sign corresponds to the forward active push.

These formulas determine the geometric Wilson laws, not the finite physical-source law in the manuscript. The pairing with the original centered plaquette is not inferred from density non-equivalence alone.
