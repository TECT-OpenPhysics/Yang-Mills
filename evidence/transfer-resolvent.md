# From a uniform transfer contraction to a finite-regulator gap

Derived on 20 August 2026 (EVT-0026). This proves an implication, not its Yang–Mills hypotheses.

Let $T_{a,L}$ be a positive self-adjoint contraction on a physical Hilbert
space after gauge projection, with normalized vacuum $\Omega$ and
$T_{a,L}\Omega=\Omega$. Write $P$ for the vacuum projection and let
$\mathcal H_+=(\ker T_{a,L})^\perp$. If $T_{a,L}$ is injective then
$\mathcal H_+$ is the original Hilbert space. Otherwise the Hamiltonian
below is defined on $\mathcal H_+$, not by treating infinity as an
ordinary eigenvalue on the kernel.

Assume that for the physical time step $\tau>0$ (possibly depending on
the regulator), $\|T_{a,L}(I-P)\|\le e^{-\tau\Delta_*}$, with a single
$\Delta_*>0$ for the required regulators and volumes.
Because $P$ reduces $T_{a,L}$, the spectral measure on the centered
subspace has support in $[0,e^{-\tau\Delta_*}]$. On $\mathcal H_+$
the spectral projection at zero vanishes, so the Borel function
$-\tau^{-1}\log s$ defines a densely defined self-adjoint $H_{a,L}$.
On $\mathcal H_+\ominus\mathbb C\Omega$ its spectrum lies in
$[\Delta_*,\infty)$ by the spectral mapping of Borel projections. Thus,
for real $z<\Delta_*$,

$$
\left\|(H_{a,L}|_{\mathcal H_+\ominus\mathbb C\Omega}-z)^{-1}\right\|
\le (\Delta_*-z)^{-1}.
$$

This is the **restricted** resolvent, including at $z=0$, not an
inverse acting on the vacuum. For integers $n\ge1$, $T_{a,L}^n-P$
is the power of the centered restriction extended by zero on the
vacuum, of norm at most $e^{-n\tau\Delta_*}$. Cauchy–Schwarz gives the
same decay for matrix elements of any pair of centered vectors.

The uniform contraction premise is not established by transfer
positivity or a finite list of decaying correlators. Passage to the
continuum requires a compatible reconstruction and spectral stability.

*Public clarification of the August note: the logarithm uses the positive
spectral subspace, and the resolvent at vacuum energy is restricted to its
centered part.*
