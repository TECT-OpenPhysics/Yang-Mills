import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/- Scalar proof obligations only; no source or continuum assumptions. -/
namespace KirkReflectedExterior

theorem signedDecomposition (p m c w b : ℝ) (hb : 0 < b) :
    (p - c) / b - w = (m - c - b*w) / b + (p - m) / b := by
  field_simp [hb.ne']
  ring

theorem reflectedPair (p m c w b : ℝ) (hb : 0 < b) (him : p - m = 0) :
    (p - c) / b - w = (m - c - b*w) / b := by
  rw [signedDecomposition p m c w b hb, him, zero_div, add_zero]

-- Positive and negative parts of the marginal difference have mass d.
-- rem is the f-integral on a deleted submeasure, ins on its replacement.
theorem trimmedInterval (a rem ins lo hi d : ℝ)
    (hr : lo ≤ rem ∧ rem ≤ hi) (hi' : -d ≤ ins ∧ ins ≤ d) :
    a - d - hi ≤ a + ins - rem ∧ a + ins - rem ≤ a + d - lo := by
  rcases hr with ⟨h₁,h₂⟩
  rcases hi' with ⟨h₃,h₄⟩
  constructor <;> linarith

theorem strictSigns (a rem ins lo hi d : ℝ)
    (hr : lo ≤ rem ∧ rem ≤ hi) (hi' : -d ≤ ins ∧ ins ≤ d) :
    (d + hi < a → 0 < a + ins - rem) ∧
    (a < lo - d → a + ins - rem < 0) := by
  obtain ⟨hl, hu⟩ := trimmedInterval a rem ins lo hi d hr hi'
  constructor <;> intro h <;> linarith

-- Pointwise exchange at a lower quantile: r is retained for removal,
-- s is the bottom-tail selector. Their total masses agree after integration.
theorem tailExchange (x q r s : ℝ) (hr : 0 ≤ r ∧ r ≤ 1)
    (hlo : x < q → s = 1) (hhi : q < x → s = 0) :
    0 ≤ (x-q)*(r-s) := by
  rcases lt_trichotomy x q with h|h|h
  · rw [hlo h]
    exact mul_nonneg_of_nonpos_of_nonpos (sub_nonpos.mpr h.le) (sub_nonpos.mpr hr.2)
  · simp [h]
  · rw [hhi h, sub_zero]
    exact mul_nonneg (sub_nonneg.mpr h.le) hr.1

theorem oppositeShift (a b c m : ℝ) (ha : 0 < a) (hb : 0 < b) :
    ((m-a)-c)-(m-c) < 0 ∧ 0 < ((m+b)-c)-(m-c) := by
  constructor <;> linarith

theorem conditionalProduct (u v h : ℝ) (hu : u = 1) (hv : v = 1) :
    (1-h+h*u)*(1-h+h*v) = 1 := by
  rw [hu,hv]
  ring

-- For two positive-side probes, a mixture of two conditional squares
-- has nonnegative 2 by 2 Gram determinant.
theorem mixtureGram (p q a b c d : ℝ) (hp : 0 ≤ p) (hq : 0 ≤ q) :
    0 ≤ (p*a^2+q*c^2)*(p*b^2+q*d^2)-(p*a*b+q*c*d)^2 := by
  have eq : (p*a^2+q*c^2)*(p*b^2+q*d^2)-(p*a*b+q*c*d)^2 =
      (p*q)*(a*d-b*c)^2 := by ring
  rw [eq]
  exact mul_nonneg (mul_nonneg hp hq) (sq_nonneg _)

#print axioms signedDecomposition
#print axioms reflectedPair
#print axioms trimmedInterval
#print axioms strictSigns
#print axioms tailExchange
#print axioms oppositeShift
#print axioms conditionalProduct
#print axioms mixtureGram
end KirkReflectedExterior
