import Mathlib

namespace ThreeLevelElimination

open Real

/-- Core one-coordinate elimination inequality. -/
theorem lower
    (A C y : ℝ) (hA : 0 < A) (hC : 0 < C) (hy : 0 < y) :
    2 * Real.sqrt (A * C) ≤ A / y + C * y := by
  have hAy : 0 ≤ A / y := le_of_lt (div_pos hA hy)
  have hCy : 0 ≤ C * y := le_of_lt (mul_pos hC hy)
  have hmul : (A / y) * (C * y) = A * C := by field_simp
  calc
    2 * Real.sqrt (A*C) = 2 * Real.sqrt ((A/y)*(C*y)) := by rw [hmul]
    _ ≤ A/y+C*y := by
      nlinarith [sq_nonneg (Real.sqrt (A/y)-Real.sqrt (C*y)),
        Real.sq_sqrt hAy, Real.sq_sqrt hCy, Real.sqrt_mul hAy (C*y)]

/-- Pointwise threshold equivalence: a fixed-u three-level expression is
nonnegative for every positive y iff its eliminated threshold is nonnegative. -/
theorem forall_y_nonneg_iff
    (A B C d : ℝ) (hA : 0 < A) (hC : 0 < C) :
    (∀ y : ℝ, 0 < y → 0 ≤ A / y + B + C*y - d) ↔
      0 ≤ B + 2*Real.sqrt (A*C) - d := by
  constructor
  · intro h
    let y := Real.sqrt (A/C)
    have hAC : 0 < A/C := div_pos hA hC
    have hy : 0 < y := Real.sqrt_pos.2 hAC
    have H := h y hy
    have hs0 : y ≠ 0 := ne_of_gt hy
    have hs2 : y^2=A/C := by
      dsimp [y]
      exact Real.sq_sqrt (le_of_lt hAC)
    have hAs : A=C*y^2 := by rw [hs2]; field_simp
    have hprod : 0 ≤ A*C := mul_nonneg (le_of_lt hA) (le_of_lt hC)
    have hcy : C*y=Real.sqrt (A*C) := by
      have h1 : (C*y)^2=A*C := by nlinarith [hAs]
      have h2 : (Real.sqrt (A*C))^2=A*C := Real.sq_sqrt hprod
      have hcyn : 0 ≤ C*y := le_of_lt (mul_pos hC hy)
      have hr : 0 ≤ Real.sqrt (A*C) := Real.sqrt_nonneg _
      nlinarith
    have hdiv : A/y=C*y := by
      apply (div_eq_iff hs0).2
      nlinarith [hAs]
    rw [hdiv,hcy] at H
    nlinarith
  · intro h y hy
    have L := lower A C y hA hC hy
    nlinarith

end ThreeLevelElimination
