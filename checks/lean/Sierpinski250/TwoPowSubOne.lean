import Mathlib.Algebra.Field.ZMod
import Mathlib.Data.Nat.Totient
import Mathlib.GroupTheory.OrderOfElement

/-!
# Problem 25: no `n > 1` divides `2ⁿ - 1`

Section I «Делимость чисел», problem 25 (printed p. 17) and its solution, the proof of
A. Schinzel (p. 45).  Notation: `n : ℕ` with `1 < n`; `2 ^ n - 1` is natural subtraction, exact
since `1 ≤ 2 ^ n`; `p` is the least prime divisor of `n`, `Nat.minFac n`; the book's
«показатель, которому принадлежит число 2 по модулю `p`» `δ` is `orderOf (2 : ZMod p)`.

* `pow_sub_one_eq_one`: Fermat's little theorem `a ^ (p - 1) = 1` for `a ≠ 0` in `ZMod p`,
  `p` prime (from the order `p - 1` of the group of units), used by the solution as
  `p ∣ 2^(p-1) - 1`;
* `orderOf_two_spec`: the steps of the solution for a prime `p ∣ 2ⁿ - 1` with `n ⩾ 1`: `2` is
  invertible modulo `p` (the book: `p` is odd), `δ ∣ p - 1`, `δ ∣ n` and `δ > 1` (since
  `p ∤ 2¹ - 1 = 1`);
* `not_dvd_two_pow_sub_one`: the claim of problem 25: for `n > 1`, `¬ n ∣ 2ⁿ - 1`, by the
  book's argument: `δ` is a divisor of `n` with `1 < δ < p`, so the least prime factor of `n`
  is at most `δ < p`, a contradiction.

Not covered: nothing else is claimed in the problem.
-/

namespace Sierpinski250.TwoPowSubOne

theorem pow_sub_one_eq_one {p : ℕ} [Fact p.Prime] {a : ZMod p} (ha : a ≠ 0) :
    a ^ (p - 1) = 1 := by
  have hcard : Fintype.card (ZMod p)ˣ = p - 1 := (Nat.prime_iff_card_units p).mp Fact.out
  have h := pow_card_eq_one (x := Units.mk0 a ha)
  rw [hcard] at h
  simpa using congrArg Units.val h

theorem orderOf_two_spec {n p : ℕ} [Fact p.Prime] (hn : 1 ≤ n) (hp : p ∣ 2 ^ n - 1) :
    (2 : ZMod p) ≠ 0 ∧ orderOf (2 : ZMod p) ∣ p - 1 ∧ orderOf (2 : ZMod p) ∣ n ∧
      1 < orderOf (2 : ZMod p) := by
  have h1 : 1 ≤ 2 ^ n := Nat.one_le_two_pow
  have hpow : (2 : ZMod p) ^ n = 1 := by
    have h0 := (ZMod.natCast_eq_zero_iff (2 ^ n - 1) p).mpr hp
    rw [Nat.cast_sub h1] at h0
    push_cast at h0
    exact sub_eq_zero.mp h0
  have h2 : (2 : ZMod p) ≠ 0 := by
    intro h
    rw [h, zero_pow (by omega)] at hpow
    exact zero_ne_one hpow
  have hdn : orderOf (2 : ZMod p) ∣ n := orderOf_dvd_of_pow_eq_one hpow
  have hdp : orderOf (2 : ZMod p) ∣ p - 1 := orderOf_dvd_of_pow_eq_one (pow_sub_one_eq_one h2)
  have hpos : 0 < orderOf (2 : ZMod p) := Nat.pos_of_dvd_of_pos hdn (by omega)
  have hne : orderOf (2 : ZMod p) ≠ 1 := by
    intro h
    have h21 : (2 : ZMod p) = 1 := orderOf_eq_one_iff.mp h
    have e : (2 : ZMod p) = 1 + 1 := by norm_num
    rw [e] at h21
    simp at h21
  exact ⟨h2, hdp, hdn, by omega⟩

theorem not_dvd_two_pow_sub_one {n : ℕ} (hn : 1 < n) : ¬ n ∣ 2 ^ n - 1 := by
  intro hdvd
  have hp : n.minFac.Prime := Nat.minFac_prime (by omega)
  have := Fact.mk hp
  obtain ⟨-, hdp, hdn, hgt⟩ :=
    orderOf_two_spec (p := n.minFac) (by omega) ((Nat.minFac_dvd n).trans hdvd)
  have hlt : orderOf (2 : ZMod n.minFac) < n.minFac := by
    have := Nat.le_of_dvd (by have := hp.two_le; omega) hdp
    omega
  have hle : n.minFac ≤ orderOf (2 : ZMod n.minFac) := Nat.minFac_le_of_dvd hgt hdn
  omega

end Sierpinski250.TwoPowSubOne

#print axioms Sierpinski250.TwoPowSubOne.pow_sub_one_eq_one
#print axioms Sierpinski250.TwoPowSubOne.orderOf_two_spec
#print axioms Sierpinski250.TwoPowSubOne.not_dvd_two_pow_sub_one
