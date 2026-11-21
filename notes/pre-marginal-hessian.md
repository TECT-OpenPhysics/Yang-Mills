# Which mixed Hessian terms survive the Haar-pivot integrations?

21 November 2026. Same finite target as the [mixed Taylor analysis](mixed-taylor-bound.md): pure Euclidean SU(2), fundamental Wilson action on the untwisted periodic \(L=N=16\) lattice, normalized Haar, \(a_s=a_t=1\), \(1\le\beta\le2\), fixed orbit pin \(B=H_n([U_0],u)\), and the original vacuum-coarse-centered probe \(g_p\) on the next slice. No volume, spacing, or pin limit. Set \(F=B(g_p-m_W)\), with \(m_W\) the finite Wilson comparator's pin-normalized mean. This is a derivative identity for a specified source and a check of what cancels; **the value or sign for the actual finite Kirk source remains undetermined**.

We use equations (55) and (61) and Lemma 6.26 of [Kirk v4](https://zenodo.org/records/21765806), printed pp. 63, 65–66. Assume the source \(J(t)\), the matching map, and the original readout have been matched on a common carrier, and the integrals and two derivatives below exist with sufficient domination along \([0,\tau]\), \(\tau=\log 2\). Dots are total \(t\) derivatives at fixed integration coordinates; a curved \(J(t)\) includes \(J''(t)\). These assumptions are not implied by the mere choice of a clover direction.

At (55), with \(d\eta_{55}=d\gamma_{\rm opt}(\zeta)dH(W)\), the numerator is \(\int e^{-V_{J(t)}(W,\zeta)}F_{55,t}(W,\zeta)\,d\eta_{55}\), where \(F_{55,t}\) is the original insertion averaged only over the original histories above \((W,\zeta)\). Its second derivative **before** log normalization has integrand

$$
 e^{-V_{J(t)}}\big[\ddot F_{55,t}-2\dot V_{J(t)}\dot F_{55,t}
        +((\dot V_{J(t)})^2-\ddot V_{J(t)})F_{55,t}\big].
$$

This follows by the product rule on a fixed reference (otherwise include its derivatives in the unnormalized density). The denominator uses the same rule with \(F_{55,t}=1\). In particular, replacing derivatives of the conditional test by derivatives of \(V_J\) alone would lose information. Below we resolve the derivatives in the private-factor representation of the same decorated integral, not by multiplying separately averaged observables.

## 1. The private variables of (61)

Let \(r\) consist of the live matching pivots \(U_P\), the full optical field \(\zeta\), and the nonpivot hybrid coordinates. Do not fix an active path's product in addition to its pivot; (52)–(53) keep active-path links live. For each pivot let

$$
 A_p=\sum_{I_P(F_J)=\{p\}}F_J,\quad
 w_p=\int_{Y_p}e^{-A_p}\,d\lambda_p,\quad h_p=-\log w_p,\quad
 K_p(dy)=e^{-A_p}d\lambda_p/w_p .
$$

Here \(F_J\) denotes a reported physical factor in the paper, not the readout \(F\). At fixed \(r\), \(K=\bigotimes_p K_p\) integrates just the disjoint private variables of Lemma 6.26. Condition on a joint variable if its factor is shared; neither conditional independence nor a separate private kernel applies to a missed shared variable. Let \(G_t(r,y)\) be the lifted mixed readout before this private integration. If all earlier raw variables are still live in a fixed chart, \(G_t=F\); if earlier Karcher variables were lost in forming (55), \(G_t\) is the **joint** conditional readout and may have its own two derivatives. Write \(f=KG_t\).

Define \(s_p=-\dot A_p,\ b_p=-\ddot A_p,\ \mu_p=K_p s_p,\ \xi_p=s_p-\mu_p,\ v_p=K_p(\xi_p^2)\). Direct differentiation at retained \(r\) gives

$$
 -\dot h_p=\mu_p,\qquad -\ddot h_p=K_p b_p+v_p,\qquad
 d_p=b_p-K_p b_p+\xi_p^2-v_p .
$$

For the density of \(K_p\), the first derivative relative to the density is \(\xi_p\), the second is \(d_p\). Consequently

$$
 \dot f=K\dot G+\sum_p K[G_t\xi_p],\qquad
 \ddot f=K\ddot G+2\sum_p K[\dot G\,\xi_p]
 +\sum_p K[G_t d_p]+2\sum_{p<q}K[G_t\xi_p\xi_q].
$$

The last term is a **two-private-pivot contact**. Zero mean of each \(\xi_p\) and independence give \(K(\xi_p\xi_q)=0\), not \(K(G_t\xi_p\xi_q)=0\). Even an insertion which factors into a pin on one pivot and a plaquette on another can have this contact. Both conditional score variances can be positive while the decorated contact has either sign.

The split into **physical species** is different from the cutoff split. In any recombined exponent \(A_p=\sum_\alpha A_{p,\alpha}\) with reference, regular and irregular pieces, write \(\xi_{p,\alpha}\) for each centered first score under the **common** \(K_p\). Then the singleton \(d_p\) itself contains a regular–irregular term

$$
 2\left(\xi_{p,\mathrm{reg}}\xi_{p,\mathrm{irr}}
       -K_p[\xi_{p,\mathrm{reg}}\xi_{p,\mathrm{irr}}]\right).
$$

This is centered but generally nonzero; at fixed \(r\) its insertion is twice a covariance with \(G_p\). The two species live on the same \(Y_p\). Orthogonality of different private-variable projections cannot cancel this same-pivot term. The same caution applies to species which enter the retained score \(S\).

## 2. The retained part and the one/two-variable test

Let \(\nu\) be the normalized retained law, before the remaining compact and optical integrations, with unnormalized density \(e^{-H_0-V_{\ge2}}\prod_p w_p\) relative to the retained measures. Its score and log-density acceleration are

$$
 S=-\dot H_0-\dot V_{\ge2}+\sum_p\mu_p,\qquad
 A=-\ddot H_0-\ddot V_{\ge2}+\sum_p(K_pb_p+v_p).
$$

Equation (61) writes each \(w_p\,dm_G\) as \(Z_{p,J}\nu_{p,\zeta,J}\). At fixed exterior, \((\log Z_p)'=\mathbb E_{\nu_p}\mu_p\) and \((\log Z_p)''=\mathbb E_{\nu_p}(K_pb_p+v_p)+\operatorname{Var}_{\nu_p}\mu_p\), obtained by integrating the \(w_p\) jets over the live pivot. They cancel the opposite normalization derivatives inside \(\nu_p\) only **in that product**. Dropping \(Z_p\) alone would remove a function of the retained data, not a global constant. Similarly a zero-pivot factor in \(H_0\) need not be constant over the retained variables.

For \(D(t)=\mathbb E_\nu f\) and \(c=S-\mathbb E_\nu S\), the full normalized Hessian is

$$
 \ddot D=\mathbb E_\nu[\ddot f]+2\operatorname{Cov}_\nu(\dot f,S)
            +\operatorname{Cov}_\nu(f,A+c^2).
$$

This follows by differentiating the normalized retained density, or by expanding the raw score before any private integration. The part of the first two terms involving \(G_t\) but not its derivatives is exactly \(\mathbb E_\nu K[G_t\,\mathcal K]\), where

$$
 \mathcal K=\sum_p(d_p+2c\xi_p)+2\sum_{p<q}\xi_p\xi_q.
$$

The other terms are \(\mathbb E_\nu K[\ddot G+2\dot G(c+\sum_p\xi_p)]\) and the retained covariance above. At each \(r\) decompose \(G_t\) by its private variables. The relevant projections are \(G_p=\mathbb E_K[G_t\mid Y_p]-f\) and \(G_{pq}=\mathbb E_K[G_t\mid Y_p,Y_q]-G_p-G_q-f\). Then

$$
 K[G_t\,\mathcal K]
 =\sum_p \langle G_p,d_p+2c\xi_p\rangle_K
  +2\sum_{p<q}\langle G_{pq},\xi_p\xi_q\rangle_K .
$$

All constant and higher-than-two projections cancel here **exactly**. Distinct singletons and distinct unordered pairs on the product private law are orthogonal, by conditioning on an unused centered coordinate. Thus

$$
 |K[G_t\,\mathcal K]|
 \le
 \left(\sum_p\|G_p\|_K^2+\sum_{p<q}\|G_{pq}\|_K^2\right)^{1/2}
 \left(\sum_p\|d_p+2c\xi_p\|_K^2+4\sum_{p<q}v_pv_q\right)^{1/2}.
$$

This is a finite conditional certificate, without a triangle bound for each pair separately. In particular, proving that the relevant first- and second-order projections vanish would kill this packet. There is no established such support or orthogonality property for the actual two-slice readout. The formula does not discard derivatives of its earlier conditional lift.

## 3. Regular/irregular recombination and the signed boundary

The inner, curvature, collar and outer cutoffs on p. 12 sum to one on the original configuration; pp. 57–58 (HT1–HT2) place the regular and irregular contributions in one law before taking the logarithm. On common raw coordinates write a contribution as \(\chi_\ell M\), with \(M\) the same decorated density. Then

$$
 \sum_\ell(\chi_\ell M)''=M''+2M'\sum_\ell\chi_\ell'+M\sum_\ell\chi_\ell''=M''.
$$

On fixed source-independent raw coordinates even the individual cutoff \(t\)-derivatives are zero. In moving charts first transport all terms to a common measure, with Jacobians and readouts, before using this identity. It is not a cancellation between physical score terms. If positive branch densities \(w_\ell\) are genuinely summed at fixed coordinates, \((\log\sum w_\ell)''\) includes the branch-weighted log accelerations **plus the variance of branch log slopes**. Signed activity terms have no probability or branch log of their own.

The bounds (44)–(46) and HT5 are absolute activity rows on their stated domains; (62)–(63) are at \(J=0\). Lemma 6.27 raises fixed derivative order for admitted source species. The vacuum/color-trace cancellations (128)–(130) and the constant-profile division (150) do not identify the mixed readout with an orthogonal private mode. None of those estimates, as instantiated in the inspected text, evaluates the conditional pairings above or furnishes their quantitative bound over this specific \(J(t)\) and original probe up to \(\tau\). The clover Ward identity (135) only fixes the original tangent. Hence neither the private projections nor the full physical Hessian have a proved sign over that interval.

As a check of that limitation, on the **same finite Wilson carrier** take the middle comparator path of the [previous Taylor note](mixed-taylor-bound.md), which hits the inverse-push Wilson endpoint. Call it \(Q^0_t\). Its exterior keeps the terminal coarse-unused axis-1 link's Wilson heat bath. Let \(K_*=s(P_p)-\mathbb E[s(P_p)\mid z^c]\) at this link. The real positive laws with weight \(1\pm\delta t^j(1-\cos(\omega t))K_*\) relative to \(Q^0_t\), for integer \(j\ge3\), \(0<\delta\le1/8\), have the same entire terminal exterior law, initial jets through at least order \(j+1\) **with each other and the middle path**, and remain within \(4\delta\) of unit relative weight on \([0,\tau]\). They preserve the original spatial mark's score (the residual is independent of that original link). They are not claimed to be Kirk-admitted.

Their mixed changes are exactly \(\pm\delta(1-\cos(\omega t))\,C(t)\), with \(C(t)=t^j\mathbb E_{Q^0_t}[B\,\operatorname{Var}(s(P_p)\mid z^c)]>0\) at \(t>0\). Choose \(\omega\tau=(2m+1)\pi\). At \(\tau\) the offsets are \(\pm2\delta C(\tau)\), and the curvature changes are \(\pm\delta(2C''(\tau)-\omega^2 C(\tau))\). Thus small real weight changes can preserve the same exterior and arbitrarily many initial jets while producing unbounded opposite curvatures at the endpoint, and opposite signs of the integrated remainder relative to the Wilson equality threshold. This does not preserve a fixed quantitative complex norm as \(\omega\) increases. It does not show which behavior an admitted source has. Nor has this raw heat-bath variable been identified with a particular Kirk private block \(Y_p\).

For the actual comparison, suppose \([N_-(t),N_+(t)]\) encloses the sum of the retained and earlier-lift terms, and \(M(t)\) bounds the retained expectation of the displayed product of private norms. Then the full remainder lies in

$$
 \left[\int_0^\tau(\tau-t)(N_-(t)-M(t))\,dt,\;
       \int_0^\tau(\tau-t)(N_+(t)+M(t))\,dt\right].
$$

If this interval is separated from \(-D(0)-\tau D'(0)\), its side gives the sign of the finite comparison. It is sufficient to bound these conditional pairings instead of recovering the full source density, but no source-specific values or separating interval are obtained here. No continuum or mass-gap conclusion follows.

[Exact replay](../checks/pivot_hessian.py) and [Lean cross-check](../checks/KirkPivotHessian.lean) test the expansions and cancellations, not the source admission.
