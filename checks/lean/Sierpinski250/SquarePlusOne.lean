import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Algebra.Ring.Int.Defs
import Mathlib.Data.Int.GCD

/-!
# Problem 1: `n + 1 ∣ n² + 1` only for `n = 1`

Section I «Делимость чисел», problem 1 (printed p. 16) and its solution (p. 38).  The book's
natural numbers are `1, 2, …`: here `n : ℕ` with the hypothesis `1 ≤ n` (for `n = 0` the
divisibility `1 ∣ 1` holds, so the hypothesis is needed).  The solution's subtraction is taken
in `ℤ`.

* `sq_add_one_eq`: the identity `n² + 1 = n(n + 1) - (n - 1)` of the solution;
* `dvd_sub_one`: `n + 1 ∣ n² + 1` implies `n + 1 ∣ n - 1`;
* `eq_one_of_dvd_sub_one`: for natural `n`, `n + 1 ∣ n - 1` only if `n - 1 = 0`, i.e. `n = 1`;
* `dvd_iff_eq_one`: the answer, for natural `n ⩾ 1`: `n + 1 ∣ n² + 1` if and only if `n = 1`
  (the converse `2 ∣ 2` is the check the book leaves to the reader).

Not covered: nothing else is claimed in the problem.
-/

namespace Sierpinski250.SquarePlusOne

theorem sq_add_one_eq (n : ℤ) : n ^ 2 + 1 = n * (n + 1) - (n - 1) := by
  ring

theorem dvd_sub_one {n : ℤ} (h : n + 1 ∣ n ^ 2 + 1) : n + 1 ∣ n - 1 := by
  have h' : n + 1 ∣ n * (n + 1) - (n ^ 2 + 1) := Int.dvd_sub (dvd_mul_left _ _) h
  have e : n * (n + 1) - (n ^ 2 + 1) = n - 1 := by
    rw [sq_add_one_eq]
    ring
  rwa [e] at h'

theorem eq_one_of_dvd_sub_one {n : ℕ} (hn : 1 ≤ n) (h : (n : ℤ) + 1 ∣ (n : ℤ) - 1) : n = 1 := by
  have h0 : (0 : ℤ) ≤ (n : ℤ) - 1 := by
    have : (1 : ℤ) ≤ n := by exact_mod_cast hn
    linarith
  have hlt : (n : ℤ) - 1 < (n : ℤ) + 1 := by linarith
  have hz : (n : ℤ) - 1 = 0 := Int.eq_zero_of_dvd_of_nonneg_of_lt h0 hlt h
  have : (n : ℤ) = 1 := by linarith
  exact_mod_cast this

theorem dvd_iff_eq_one {n : ℕ} (hn : 1 ≤ n) : n + 1 ∣ n ^ 2 + 1 ↔ n = 1 := by
  constructor
  · intro h
    have hz : (n : ℤ) + 1 ∣ (n : ℤ) ^ 2 + 1 := by exact_mod_cast h
    exact eq_one_of_dvd_sub_one hn (dvd_sub_one hz)
  · rintro rfl
    exact dvd_refl 2

end Sierpinski250.SquarePlusOne

#print axioms Sierpinski250.SquarePlusOne.sq_add_one_eq
#print axioms Sierpinski250.SquarePlusOne.dvd_sub_one
#print axioms Sierpinski250.SquarePlusOne.eq_one_of_dvd_sub_one
#print axioms Sierpinski250.SquarePlusOne.dvd_iff_eq_one
