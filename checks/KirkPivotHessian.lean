import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

namespace KirkPivotHessian

/-- Two normalized product factors: the two distinct hits occur twice. -/
theorem product_contact (k0 k1 m0 m1 s0 s1 d0 d1 : ℝ) :
    (k0*d0)*k1 + 2*(k0*s0)*(k1*s1) + k0*(k1*d1)
      + 2*(m0-m1)*((k0*s0)*k1 + k0*(k1*s1)) =
    k0*k1*((d0+2*(m0-m1)*s0)+(d1+2*(m0-m1)*s1)+2*s0*s1) := by
  ring

/-- Centering a summed score does not remove the same-pivot species contact. -/
theorem species_contact (x y mx my mxx mxy myy : ℝ) :
    ((x-mx)+(y-my))^2-(mxx+2*mxy+myy) =
    ((x-mx)^2-mxx)+((y-my)^2-myy)+2*((x-mx)*(y-my)-mxy) := by ring

/-- The cutoff cancellation takes place with the same underlying insertion. -/
theorem cutoff_sum {ι : Type*} (l : Finset ι)
    (a b c : ι → ℝ) (m m' m'' : ℝ)
    (ha : ∑ i ∈ l, a i = 1) (hb : ∑ i ∈ l, b i = 0)
    (hc : ∑ i ∈ l, c i = 0) :
    ∑ i ∈ l, (a i*m''+b i*(2*m')+c i*m) = m'' := by
  simp only [Finset.sum_add_distrib, ← Finset.sum_mul, ha, hb, hc, one_mul,
    zero_mul, add_zero]

/-- Low-order orthogonal slots: use the vanishing first moments of both
    factors, and of both singleton vectors. -/
theorem centered_pair_norm (a2 b2 s2 t2 ma mb ms mt x y : ℝ)
    (ha : ma = 0) (hb : mb = 0) (hs : ms = 0) (ht : mt = 0) :
    a2+b2+4*s2*t2+2*ma*mb+4*x*mt+4*y*ms = a2+b2+4*s2*t2 := by
  rw [ha,hb,hs,ht]
  ring

#print axioms product_contact
#print axioms species_contact
#print axioms cutoff_sum
#print axioms centered_pair_norm
end KirkPivotHessian
