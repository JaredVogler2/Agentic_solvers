import Mathlib

/-!
Formal core of the y-elimination used in the dual-phosphorylation hexagon.
This deliberately formalizes the elementary exact step first; coercivity and
strict-convexity uniqueness are separate proof obligations.
-/

namespace DPHexagon

open Real

/-- Exact AM-GM elimination: for positive A,C,y, A/y + C*y is bounded
below by 2*sqrt(A*C). -/
theorem eliminate_y_lower_bound
    (A C y : ℝ) (hA : 0 < A) (hC : 0 < C) (hy : 0 < y) :
    2 * Real.sqrt (A * C) ≤ A / y + C * y := by
  have hAy : 0 ≤ A / y := le_of_lt (div_pos hA hy)
  have hCy : 0 ≤ C * y := le_of_lt (mul_pos hC hy)
  have hmul : (A / y) * (C * y) = A * C := by
    field_simp
  calc
    2 * Real.sqrt (A * C) = 2 * Real.sqrt ((A / y) * (C * y)) := by rw [hmul]
    _ ≤ A / y + C * y := by
      nlinarith [sq_nonneg (Real.sqrt (A / y) - Real.sqrt (C * y)),
        Real.sq_sqrt hAy, Real.sq_sqrt hCy,
        Real.sqrt_mul hAy (C * y)]

/-- The lower bound is attained at y=sqrt(A/C). -/
theorem eliminate_y_attained
    (A C : ℝ) (hA : 0 < A) (hC : 0 < C) :
    let y := Real.sqrt (A / C)
    A / y + C * y = 2 * Real.sqrt (A * C) := by
  dsimp
  have hAC : 0 < A / C := div_pos hA hC
  have hs : 0 < Real.sqrt (A / C) := Real.sqrt_pos.2 hAC
  have hs2 : (Real.sqrt (A / C))^2 = A / C := Real.sq_sqrt (le_of_lt hAC)
  have hC0 : C ≠ 0 := ne_of_gt hC
  have hs0 : Real.sqrt (A / C) ≠ 0 := ne_of_gt hs
  -- Normalize both sides through the positive square-root relation.
  rw [div_eq_iff hs0]
  field_simp [hC0] at hs2 ⊢
  nlinarith [Real.sq_sqrt (mul_nonneg (le_of_lt hA) (le_of_lt hC))]

end DPHexagon
