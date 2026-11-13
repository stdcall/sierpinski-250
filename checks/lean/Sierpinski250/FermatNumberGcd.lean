import Mathlib.Algebra.Field.ZMod
import Mathlib.Data.Nat.Totient
import Mathlib.Data.Nat.Factorization.Induction
import Mathlib.GroupTheory.OrderOfElement
import Mathlib.Tactic.LinearCombination

/-!
# Solution 44 а): `(n, 2^(2^n) + 1) = 1` for `n = 1, 2, …`

Section II «Взаимно простые числа», problem 44 а) (printed p. 19) and its solution а)
(p. 51).  Notation: `F_n = 2^(2^n) + 1` is written `2 ^ 2 ^ n + 1` (`^` associates to the right);
`(a, b)` is `Nat.gcd a b`; the book's natural numbers are `1, 2, …`, here `n k : ℕ` with explicit
hypotheses `1 ≤ n`, `0 < k`.  For `n = 0` the claim is false: `(0, 3) = 3`.

The solution cites (Sierpiński, *Elementary theory of numbers*, 1964, p. 343, theorem 5) that
every divisor `> 1` of `F_n`, `n ⩾ 2`, has the form `2^(n+2) k + 1` with natural `k`.  The book
does not prove it; it is proved here (`two_pow_dvd_prime_sub_one`, `modEq_one_of_dvd`,
`divisor_form`) by the classical argument: for a prime `p ∣ F_n` the order of `2` modulo `p` is
`2^(n+1)`, and `2` is a square modulo `p`, `2 = (x³ - x)²` for `x = 2^(2^(n-2))`, so the order
divides `(p - 1)/2`.

* `pow_sub_one_eq_one`: Fermat's little theorem in `ZMod p`, `p` prime;
* `two_pow_dvd_prime_sub_one`: for `n ⩾ 2` and a prime `p ∣ F_n`, `2^(n+2) ∣ p - 1`;
* `modEq_one_of_dvd`: for `n ⩾ 2`, every divisor `d` of `F_n` satisfies `d ≡ 1 (mod 2^(n+2))`;
* `divisor_form`: the cited theorem as the book states it: for `n ⩾ 2`, every divisor `d > 1` of
  `F_n` is `2^(n+2) k + 1` with `k ⩾ 1`;
* `two_pow_mul_add_one_gt`: the inequality of the solution, `2^(n+2) k + 1 ⩾ 2^(n+2) + 1 > n` for
  natural `k`;
* `lt_of_dvd`: hence every divisor `> 1` of `F_n`, `n ⩾ 2`, is greater than `n`;
* `gcd_eq_one`: the claim а): `(n, F_n) = 1` for every `n ⩾ 1` (for `n = 1` «очевидно»:
  `(1, 5) = 1`).

Not covered: part б) of problem 44 (`(n, 2ⁿ - 1) > 1` for infinitely many `n`, the least is 6).
-/

namespace Sierpinski250.FermatNumberGcd

theorem pow_sub_one_eq_one {p : ℕ} [Fact p.Prime] {a : ZMod p} (ha : a ≠ 0) :
    a ^ (p - 1) = 1 := by
  have hcard : Fintype.card (ZMod p)ˣ = p - 1 := (Nat.prime_iff_card_units p).mp Fact.out
  have h := pow_card_eq_one (x := Units.mk0 a ha)
  rw [hcard] at h
  simpa using congrArg Units.val h

theorem two_pow_dvd_prime_sub_one {n p : ℕ} [hp : Fact p.Prime] (hn : 2 ≤ n)
    (hpF : p ∣ 2 ^ 2 ^ n + 1) : 2 ^ (n + 2) ∣ p - 1 := by
  obtain ⟨m, rfl⟩ : ∃ m, n = m + 2 := ⟨n - 2, by omega⟩
  have hF : (2 : ZMod p) ^ 2 ^ (m + 2) = -1 := by
    have h0 := (ZMod.natCast_eq_zero_iff (2 ^ 2 ^ (m + 2) + 1) p).mpr hpF
    push_cast at h0
    exact eq_neg_of_add_eq_zero_left h0
  have hp2 : p ≠ 2 := by
    rintro rfl
    have h2F : 2 ∣ 2 ^ 2 ^ (m + 2) := dvd_pow_self 2 (Nat.two_pow_pos _).ne'
    have : 2 ∣ 1 := (Nat.dvd_add_right h2F).mp hpF
    omega
  have hodd : p % 2 = 1 := hp.out.eq_two_or_odd.resolve_left hp2
  have : Fact (2 < p) := ⟨by have := hp.out.two_le; omega⟩
  -- The order of `2` modulo `p` is `2^(n+1)`.
  have hord : orderOf (2 : ZMod p) = 2 ^ (m + 2 + 1) := by
    apply orderOf_eq_prime_pow
    · rw [hF]
      exact ZMod.neg_one_ne_one
    · rw [pow_succ, pow_mul, hF]
      norm_num
  -- `2 = y²` with `y = x³ - x`, `x = 2^(2^(n-2))`.
  set x : ZMod p := (2 : ZMod p) ^ 2 ^ m with hx
  have hx4 : x ^ 4 = -1 := by
    rw [hx, ← pow_mul, ← hF]
    congr 1
    ring
  have hy : (x ^ 3 - x) ^ 2 = 2 := by
    linear_combination (x ^ 2 - 2) * hx4
  have h2 : (2 : ZMod p) ≠ 0 := by
    intro h
    rw [h, zero_pow (Nat.two_pow_pos _).ne'] at hF
    have : (1 : ZMod p) = 0 := by
      have := congrArg Neg.neg hF
      simpa using this.symm
    exact one_ne_zero this
  have hy0 : x ^ 3 - x ≠ 0 := by
    intro h
    rw [h] at hy
    exact h2 (by simpa using hy.symm)
  have hhalf : (2 : ZMod p) ^ ((p - 1) / 2) = 1 := by
    rw [← hy, ← pow_mul]
    have e : 2 * ((p - 1) / 2) = p - 1 := by omega
    rw [e]
    exact pow_sub_one_eq_one hy0
  have hdvd : 2 ^ (m + 2 + 1) ∣ (p - 1) / 2 := by
    rw [← hord]
    exact orderOf_dvd_of_pow_eq_one hhalf
  have e : p - 1 = (p - 1) / 2 * 2 := by omega
  rw [e, pow_succ]
  exact Nat.mul_dvd_mul_right hdvd 2

theorem modEq_one_of_dvd {n d : ℕ} (hn : 2 ≤ n) (hd : d ∣ 2 ^ 2 ^ n + 1) :
    d ≡ 1 [MOD 2 ^ (n + 2)] := by
  induction d using induction_on_primes with
  | zero =>
    rw [zero_dvd_iff] at hd
    exact absurd hd (Nat.succ_ne_zero _)
  | one => rfl
  | prime_mul p a hp ih =>
    have := Fact.mk hp
    have hpF : p ∣ 2 ^ 2 ^ n + 1 := (dvd_mul_right p a).trans hd
    have haF : a ∣ 2 ^ 2 ^ n + 1 := (dvd_mul_left a p).trans hd
    have h1 : p ≡ 1 [MOD 2 ^ (n + 2)] :=
      ((Nat.modEq_iff_dvd' hp.one_le).mpr (two_pow_dvd_prime_sub_one hn hpF)).symm
    simpa using h1.mul (ih haF)

theorem divisor_form {n d : ℕ} (hn : 2 ≤ n) (hd : d ∣ 2 ^ 2 ^ n + 1) (h1 : 1 < d) :
    ∃ k, 0 < k ∧ d = 2 ^ (n + 2) * k + 1 := by
  obtain ⟨k, hk⟩ := (Nat.modEq_iff_dvd' h1.le).mp (modEq_one_of_dvd hn hd).symm
  refine ⟨k, Nat.pos_of_ne_zero ?_, by omega⟩
  rintro rfl
  simp at hk
  omega

theorem two_pow_mul_add_one_gt (n : ℕ) {k : ℕ} (hk : 0 < k) :
    2 ^ (n + 2) + 1 ≤ 2 ^ (n + 2) * k + 1 ∧ n < 2 ^ (n + 2) + 1 := by
  constructor
  · have := Nat.le_mul_of_pos_right (2 ^ (n + 2)) hk
    omega
  · have h1 : n < 2 ^ n := n.lt_two_pow_self
    have h2 : 2 ^ n ≤ 2 ^ (n + 2) := Nat.pow_le_pow_right (by norm_num) (by omega)
    omega

theorem lt_of_dvd {n d : ℕ} (hn : 2 ≤ n) (hd : d ∣ 2 ^ 2 ^ n + 1) (h1 : 1 < d) : n < d := by
  obtain ⟨k, hk, rfl⟩ := divisor_form hn hd h1
  have := two_pow_mul_add_one_gt n hk
  omega

theorem gcd_eq_one {n : ℕ} (hn : 1 ≤ n) : Nat.gcd n (2 ^ 2 ^ n + 1) = 1 := by
  rcases Nat.lt_or_ge n 2 with h | h
  · obtain rfl : n = 1 := by omega
    simp
  · have hg0 : 0 < Nat.gcd n (2 ^ 2 ^ n + 1) := Nat.gcd_pos_of_pos_left _ (by omega)
    have hle : Nat.gcd n (2 ^ 2 ^ n + 1) ≤ n := Nat.le_of_dvd (by omega) (Nat.gcd_dvd_left _ _)
    by_contra hne
    have := lt_of_dvd h (Nat.gcd_dvd_right n _) (by omega)
    omega

end Sierpinski250.FermatNumberGcd

#print axioms Sierpinski250.FermatNumberGcd.pow_sub_one_eq_one
#print axioms Sierpinski250.FermatNumberGcd.two_pow_dvd_prime_sub_one
#print axioms Sierpinski250.FermatNumberGcd.modEq_one_of_dvd
#print axioms Sierpinski250.FermatNumberGcd.divisor_form
#print axioms Sierpinski250.FermatNumberGcd.two_pow_mul_add_one_gt
#print axioms Sierpinski250.FermatNumberGcd.lt_of_dvd
#print axioms Sierpinski250.FermatNumberGcd.gcd_eq_one
