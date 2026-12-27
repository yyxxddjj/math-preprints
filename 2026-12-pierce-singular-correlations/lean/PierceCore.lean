import Init

/-! Selected algebraic identities and order implications only. The matrix argument and induction remain in the paper. -/
open Lean.Grind Std
namespace PierceCore
set_option maxHeartbeats 2000000
variable {R : Type} [CommRing R]

/-- Write a = -b + i c, p = P^2 and q = Q^2. -/
theorem gram (P Q b c β x : R) :
    (x-β*P^2)*(x-β*Q^2) -
      ((β*P*Q-b*(1-x))^2+c^2*(1-x)^2) =
    (1-2*x)*(β*(P^2+Q^2)-x) -
      (1-x)*(β*(P^2+Q^2)-x+(b^2+c^2)*(1-x)-2*β*P*Q*b) := by grind

/-- The crossed weights Q Xij - P Xji. -/
theorem swapped (P Q b β x : R) :
    Q^2*(x-β*Q^2)+P^2*(x-β*P^2)-2*P*Q*(-β*P*Q+b*(1-x)) =
      P^2+Q^2-β*(P^2-Q^2)^2-(P^2+Q^2+2*P*Q*b)*(1-x) := by grind

/-- Linear term in the single-deletion comparison. -/
theorem oneSlot (z y B : R) :
    (1-y)*(1-B*y)-(1-2*y)*(1-z*y) = y*(1+z-2*z*y-(1-y)*B) := by grind

/-- Order four, opposite edges. -/
theorem threePairs (a b c : R) :
    2*((a^2+b^2+c^2)-(a*b+b*c+c*a)) =
    (a-b)^2+(b-c)^2+(c-a)^2 := by grind

theorem row (p β : R) :
    2*β*p*(1-p)-(1-2*β*p)*p=p*(2*β-1) := by grind

theorem diff (P β : R) :
    -P + 2*β*P*(1-P^2) = -P*(1-2*β*(1-P^2)) := by grind

theorem switch (y M Q : R) :
    2*(1-y*(M+Q))-(M+Q)*(1-y)+2*y*M*Q =
    2-(1+y)*(M+Q)+2*y*M*Q := by grind

theorem reference (M Q : R) :
    2*(M+Q)-4*M*Q-(M-Q)^2=(M+Q)*(2-(M+Q)) := by grind

theorem almostCentered (M y : R) :
    2*M*y*(1-y)-2*M*y*(1-M*y)=2*M*(M-1)*y^2 := by grind

/-- Multiply the chord estimate by M-1. -/
theorem chord (M h y A C : R) :
    (M-1)*((1-h-y*(M-h))*A+C)=
      ((1-h)-y*(M-h))*((M-1)*A) + (M-1)*C := by grind

variable [LE R] [LT R] [IsLinearOrder R] [LawfulOrderLT R] [OrderedRing R]

/-- Two consequences of the Gram determinant estimate. -/
theorem residual (x δ Z : R) (hx' : 0 < 1-2*x)
    (hz : 0 ≤ Z) (h : (1-x)*Z ≤ (1-2*x)*δ) :
    0 ≤ δ ∧ x*Z ≤ (1-2*x)*(δ-Z) := by
  have hz' : 0 ≤ (1-x)*Z := OrderedRing.mul_nonneg (by grind) hz
  have ha : 0 ≤ (1-2*x)*δ := by grind
  have hd : 0 ≤ δ := by
    by_cases hn : 0 ≤ δ
    · exact hn
    have hi : 0 < (1-2*x)*(-δ) := OrderedRing.mul_pos hx' (by grind)
    grind
  constructor <;> grind

theorem closure (M h y A C B : R) (hM : 1 < M)
    (hc : (1-h-y*(M-h))*A+C<B)
    (hrow : (M-1)*B ≤ ((1-h)-y*(M-h))*((M-1)*A) + (M-1)*C) :
    False := by
  rw [←chord] at hrow
  have g : 0 < (M-1)*(B-((1-h-y*(M-h))*A+C)) :=
    OrderedRing.mul_pos (by grind) (by grind)
  grind

end PierceCore
#print axioms PierceCore.gram
#print axioms PierceCore.swapped
#print axioms PierceCore.oneSlot
#print axioms PierceCore.threePairs
#print axioms PierceCore.row
#print axioms PierceCore.residual
#print axioms PierceCore.reference
#print axioms PierceCore.closure
