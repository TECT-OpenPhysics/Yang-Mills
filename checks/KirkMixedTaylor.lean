import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace KirkMixedTaylor

/-- Direct reduction of the normalized second derivative under a varying
    conditional readout; u, v are the first two derivatives of the partition
    function at a point where its value is normalized to 1. -/
theorem variable_readout_hessian (d u v p q r a b : ℝ) :
    (r + 2*b + a) - d*v - 2*u*((q+p)-d*u) =
      r + 2*(b-u*q) + (a-2*u*p+u^2*d - d*(v-u^2)) := by ring

/-- The subtracted coarse mean and reference expectation are exterior constants. -/
theorem heat_bath_centering (f2 f c : ℝ) :
    f2 - (f+c)*f + c*f = f2-f^2 := by ring

theorem exterior_mass (z gain : ℝ) :
    z + gain*0 = z ∧ z - gain*0 = z := by simp

theorem high_order_switch (t h r p : ℝ) (k : ℕ) :
    (1-t^(2*k)*h)*p + t^(2*k)*h*(p+t*r) - p =
      t^(2*k+1)*(h*r) := by rw [pow_succ]; ring

/-- After matching the same initial jets, the three endpoint signs
    impose strictly different signs of the remainder minus its threshold. -/
theorem centered_remainder_signs (d slope t r0 rPlus rMinus gain var : ℝ)
    (hg : 0 < gain) (hv : 0 < var)
    (e0 : d + t*slope + r0 = 0)
    (ep : d + t*slope + rPlus = gain * var)
    (em : d + t*slope + rMinus = -(gain * var)) :
    rMinus < (-d-t*slope) ∧ r0 = (-d-t*slope) ∧ (-d-t*slope) < rPlus := by
  have h := mul_pos hg hv
  exact ⟨by linarith, by linarith, by linarith⟩

#print axioms variable_readout_hessian
#print axioms heat_bath_centering
#print axioms exterior_mass
#print axioms high_order_switch
#print axioms centered_remainder_signs
end KirkMixedTaylor
