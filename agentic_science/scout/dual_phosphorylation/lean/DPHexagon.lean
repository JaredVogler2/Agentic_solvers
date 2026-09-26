import Mathlib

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
  let s : ℝ := Real.sqrt (A / C)
  have hAC : 0 < A / C := div_pos hA hC
  have hs : 0 < s := Real.sqrt_pos.2 hAC
  have hs0 : s ≠ 0 := ne_of_gt hs
  have hC0 : C ≠ 0 := ne_of_gt hC
  have hs2 : s ^ 2 = A / C := by
    dsimp [s]
    exact Real.sq_sqrt (le_of_lt hAC)
  have hAs : A = C * s ^ 2 := by
    rw [hs2]
    field_simp
  have hcs_nonneg : 0 ≤ C * s := le_of_lt (mul_pos hC hs)
  have hprod_nonneg : 0 ≤ A * C := mul_nonneg (le_of_lt hA) (le_of_lt hC)
  have hcs2 : (C * s) ^ 2 = A * C := by
    nlinarith [hAs]
  have hroot2 : (Real.sqrt (A * C)) ^ 2 = A * C :=
    Real.sq_sqrt hprod_nonneg
  have hcsroot : C * s = Real.sqrt (A * C) := by
    have hrnonneg : 0 ≤ Real.sqrt (A * C) := Real.sqrt_nonneg _
    nlinarith
  have hdiv : A / s = C * s := by
    apply (div_eq_iff hs0).2
    nlinarith [hAs]
  change A / s + C * s = 2 * Real.sqrt (A * C)
  rw [hdiv, hcsroot]
  ring


/-- Global nonnegativity in the eliminated positive variable is exactly
equivalent to the reduced scalar inequality. -/
theorem eliminate_y_nonnegative_iff
    (A B C d : ℝ) (hA : 0 < A) (hC : 0 < C) :
    (∀ y : ℝ, 0 < y → 0 ≤ A / y + B + C * y - d) ↔
      0 ≤ B + 2 * Real.sqrt (A * C) - d := by
  constructor
  · intro hall
    let y0 : ℝ := Real.sqrt (A / C)
    have hy0 : 0 < y0 := Real.sqrt_pos.2 (div_pos hA hC)
    have hatt := eliminate_y_attained A C hA hC
    dsimp at hatt
    have hz := hall y0 hy0
    dsimp [y0] at hz
    rw [hatt] at hz
    linarith
  · intro hred y hy
    have hlb := eliminate_y_lower_bound A C y hA hC hy
    linarith

end DPHexagon
