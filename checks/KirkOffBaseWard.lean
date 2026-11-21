import Mathlib.Topology.Instances.Real.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace KirkOffBaseWard
open Filter Topology

/-- The topological step of the one-link argument, not the existence of the flow. -/
theorem orbit_value {M : Type*} [TopologicalSpace M] (g : M → ℝ)
    {pole q : M} (xs : ℕ → M) (hc : ContinuousAt g pole)
    (hx : Tendsto xs atTop (𝓝 pole)) (hi : ∀ k, g (xs k) = g q) :
    g q = g pole := by
  have h : Tendsto (fun _ : ℕ => g q) atTop (𝓝 (g pole)) := by
    simpa only [Function.comp_def, hi] using hc.tendsto.comp hx
  exact tendsto_nhds_unique tendsto_const_nhds h

/-- Differentiate the one-link projection of b onto the tangent at q. -/
theorem height_velocity (b a : ℝ) : b - (b*a)*a = b*(1-a^2) := by ring

theorem signatures (beta tau : ℝ) (hb : 0 < beta) (ht : (3:ℝ)/5 < tau) :
    -(3*beta/5) < 3*beta/5 ∧ 3*beta/5 < beta*tau := by
  constructor
  · linarith
  · nlinarith [mul_pos hb (sub_pos.mpr ht)]

/-- Necessary signed Taylor remainder at an endpoint hit. -/
theorem endpoint_remainder (beta tau rem : ℝ)
    (h : beta*tau + rem = -(3*beta/5)) :
    rem = -beta*(tau+3/5) := by linarith

#print axioms orbit_value
#print axioms height_velocity
#print axioms signatures
#print axioms endpoint_remainder
end KirkOffBaseWard
