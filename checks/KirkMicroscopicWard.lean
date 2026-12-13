import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp

/- Scalar and contact algebra only. The measure, graph and analytic
   arguments are in the accompanying proof, not implicit hypotheses. -/
namespace KirkMicroscopicWard

theorem parityCancel (z : ℝ) (h : z = -z) : z = 0 := by linarith

theorem removeBaseline (a b c m : ℝ) (h : b = -b) :
    (a - m*b)/c = a/c := by rw [parityCancel b h, mul_zero, sub_zero]

theorem spatialOdd (p r : ℝ) (h : r = -p) : p = (p-r)/2 := by linarith

theorem transferTube :
    ((1:ℝ)/4)^3 * (1/4) = 1/256 := by norm_num

-- E[4(b.q)(A.q)-b.A], b=(A-D)/2.  The last three
-- hypotheses are moment identities proved by Haar symmetry in the note.
theorem fourth (u2 uv ad a r : ℝ)
    (hu : u2 = (1-a^4)/4) (hv : uv = -r^6*(1-a)/4) (hd : ad = -r^6) :
    (2*(u2-uv) - (1-ad)/2) / 256 = -a*(a^3+r^6)/512 := by
  rw [hu,hv,hd]
  ring

theorem pinRankTwo (n : ℝ) (hn : 2 ≤ n) :
    0 < n*(n-1)/((n+3)*(n+4)) := by
  have : 0 < n := by linarith
  have : 0 < n-1 := by linarith
  positivity

theorem fourthSign (a r : ℝ) (ha : 0 < a) :
    -a*(a^3+r^6)/512 < 0 := by
  have h : 0 < a*(a^3+r^6)/512 := by positivity
  linarith

-- Uniform S^3 second and fourth moment contractions for n=1.
theorem haarFourth (bv ac va bc vc ba : ℝ) :
    bv*ac/4 - (bv*ac+va*bc+vc*ba)/24 =
      (5*bv*ac-va*bc-vc*ba)/24 := by ring

theorem fifth (r : ℝ) :
    (2*(r^3*(4*(1/8)-(1+r^6)/2)/24))/256 = -r^9/6144 := by ring

theorem fifthSign : -((1:ℝ)/4)^9/6144 = -1/1610612736 ∧
    -((1:ℝ)/4)^9/6144 < 0 := by norm_num

-- Exact response comparison if the integrated transport errors are supplied.
theorem endpoint (a o b ea eo eb m : ℝ) (hb : b+eb ≠ 0) :
    ((a+ea)+(o+eo))/(b+eb)-m =
      ((a-m*b)+o+(ea-m*eb)+eo)/(b+eb) := by
  field_simp [hb]
  ring

theorem distinctJets (s2 mixed mu varXS : ℝ)
    (hvar : varXS = mixed - mu^2) (hpos : 0 < varXS) :
    (s2-mixed) - (s2-mu*mu) < 0 := by
  nlinarith

#print axioms parityCancel
#print axioms removeBaseline
#print axioms spatialOdd
#print axioms transferTube
#print axioms fourth
#print axioms pinRankTwo
#print axioms fourthSign
#print axioms haarFourth
#print axioms fifth
#print axioms fifthSign
#print axioms endpoint
#print axioms distinctJets
end KirkMicroscopicWard
