import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace KirkWilsonInterval

theorem paired_staples (x : ℝ) (hx : 0 ≤ x) :
    (1-x^2)*(4+2*x) ≤ 17/4 := by
  have h : 0 ≤ x*x^2 := mul_nonneg hx (sq_nonneg x)
  nlinarith [sq_nonneg (x-1/4)]

theorem ward_variance_coefficient (beta : ℝ) (hb : beta ≤ 2) :
    (17/4)*beta+3 ≤ 23/2 := by linarith

theorem logarithm_variance_envelope (t : ℝ) (ht0 : 0 ≤ t) (ht : t ≤ 25/36) :
    1+(23/2)*t^2 < ((64:ℝ)/25)^2 := by
  have h : 0 ≤ (25/36-t)*(25/36+t) :=
    mul_nonneg (sub_nonneg.mpr ht) (by linarith)
  nlinarith

theorem comparison_interval (b T D R : ℝ)
    (hT : -(28096/3125)*b ≤ T ∧ T ≤ (28096/3125)*b)
    (hD : -(1817/500)*b ≤ D ∧ D ≤ (1817/500)*b)
    (h : R = T+D) :
    -(157809/12500)*b ≤ R ∧ R ≤ (157809/12500)*b := by
  rcases hT with ⟨ht0,ht1⟩
  rcases hD with ⟨hd0,hd1⟩
  constructor <;> linarith

theorem attainable_interval_contains (p m : ℝ) (hp : 0 < p)
    (hm0 : -(439/500) < m) (hm1 : m < 439/500) :
    p*(-1-m) < -(61/500)*p ∧ (61/500)*p < p*(1-m) := by
  have hl : 0 < p*(m+439/500) := mul_pos hp (by linarith)
  have hu : 0 < p*(439/500-m) := mul_pos hp (by linarith)
  constructor <;> nlinarith

#print axioms paired_staples
#print axioms ward_variance_coefficient
#print axioms logarithm_variance_envelope
#print axioms comparison_interval
#print axioms attainable_interval_contains
end KirkWilsonInterval
