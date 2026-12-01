/-
An elementary, reusable zero-set bridge over the rational numbers.

This file deliberately concerns only a finite list of already supplied
residual values.  It does not construct residuals from a polynomial, decide
their zero set, or formalize a Diophantine representation.
-/
import Init.Data.Rat.Lemmas

namespace FiniteRationalSumSquares

/-- The exact sum of the squares of a finite rational list. -/
def squareSum : List Rat -> Rat
  | [] => 0
  | x :: xs => x * x + squareSum xs

private theorem square_nonneg (x : Rat) : 0 ≤ x * x := by
  rcases Rat.nonneg_total x with hx | hx
  · exact Rat.mul_nonneg hx hx
  · simpa only [Rat.neg_mul, Rat.mul_neg, Rat.neg_neg] using Rat.mul_nonneg hx hx

private theorem squareSum_nonneg : ∀ residuals : List Rat, 0 ≤ squareSum residuals
  | [] => by rfl
  | x :: xs => Rat.add_nonneg (square_nonneg x) (squareSum_nonneg xs)

/-- A finite sum of rational squares vanishes exactly when every residual vanishes. -/
theorem squareSum_eq_zero_iff (residuals : List Rat) :
    squareSum residuals = 0 ↔ ∀ residual ∈ residuals, residual = 0 := by
  constructor
  · induction residuals with
    | nil =>
        intro _ residual hmem
        nomatch hmem
    | cons head tail ih =>
        intro hsum residual hmem
        have hhead_nonneg : 0 ≤ head * head := square_nonneg head
        have htail_nonneg : 0 ≤ squareSum tail := squareSum_nonneg tail
        have hhead_le_zero : head * head ≤ 0 := by
          apply (Rat.add_le_add_right (c := squareSum tail)).mp
          calc
            head * head + squareSum tail = 0 := hsum
            _ ≤ 0 + squareSum tail := by simpa [Rat.zero_add] using htail_nonneg
        have htail_le_zero : squareSum tail ≤ 0 := by
          apply (Rat.add_le_add_left (c := head * head)).mp
          calc
            head * head + squareSum tail = 0 := hsum
            _ ≤ head * head + 0 := by simpa [Rat.add_zero] using hhead_nonneg
        have hhead_square_zero : head * head = 0 :=
          Rat.le_antisymm hhead_le_zero hhead_nonneg
        have htail_sum_zero : squareSum tail = 0 :=
          Rat.le_antisymm htail_le_zero htail_nonneg
        rcases List.mem_cons.mp hmem with rfl | hmem
        · rcases Rat.mul_eq_zero.mp hhead_square_zero with hzero | hzero
          · exact hzero
          · exact hzero
        · exact ih htail_sum_zero residual hmem
  · induction residuals with
    | nil => simp [squareSum]
    | cons head tail ih =>
        intro hall
        have hhead : head = 0 := hall head List.mem_cons_self
        have htail : ∀ residual ∈ tail, residual = 0 := by
          intro residual hmem
          exact hall residual (List.mem_cons_of_mem head hmem)
        simpa [squareSum, hhead, ih htail] using (Rat.add_zero (0 : Rat))

end FiniteRationalSumSquares
