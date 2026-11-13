import Mathlib.Data.Nat.Multiplicity
import Mathlib.Data.Nat.Factorization.Basic

/-!
# Appendix, theorem 1: the exponent of a prime `p` in `n!`

The appendix «Доказательство постулата Бертрана (теоремы Чебышева)», theorem 1 with
formula (1) and its proof (printed p. 147), and the example after it, the exponents of 2 and 5
in `100!` (p. 148).  Notation: `n p : ℕ`, `p` prime; the exponent `α` of `p` in the
factorization of `n!` is `(n !).factorization p`; `[n/p^k]` is the natural division
`n / p ^ k`.  The book's series `[n/p] + [n/p²] + …` has only finitely many nonzero terms; it is
the finite sum over `1 ≤ k < b` for any `b` with `n < p^b`.

This is a correspondence with mathlib's Legendre formula `Nat.Prime.emultiplicity_factorial`
(stated with `emultiplicity` and `log p n < b`): the declarations below restate it in the
book's terms, the proof of the formula itself is mathlib's.

* `div_pow_eq_zero`: the terms with `p^k > n` vanish, so the series is a finite sum;
* `card_multiples`: the count of the proof: among `1, 2, …, n` exactly `[n/m]` numbers are
  divisible by `m` (here for `m = p^k`);
* `factorization_factorial`: formula (1), `α = Σ_{1 ≤ k < b} [n/p^k]` for every `b` with
  `n < p^b`;
* `factorization_factorial_le`: the same sum with the bound `b = n + 1` (`k = 1, …, n`), which
  works for all `n`;
* `factorization_factorial_100_two`, `factorization_factorial_100_five`: the example, `97` and `24`
  (by formula (1) and evaluation of the sums);
* `ten_pow_dvd_factorial_100`: `100!` ends with exactly 24 zeros: `10^24 ∣ 100!`, `10^25 ∤ 100!`.

Not covered: the rest of the appendix (the lemmas and theorems of the proof of Bertrand's
postulate); the proof of formula (1) is mathlib's, not the book's counting argument (only its
counting step is `card_multiples`).
-/

namespace Sierpinski250.FactorialExponent

open Finset Nat

theorem div_pow_eq_zero {n p k : ℕ} (h : n < p ^ k) : n / p ^ k = 0 :=
  Nat.div_eq_of_lt h

theorem card_multiples (n m : ℕ) : #{i ∈ Ioc 0 n | m ∣ i} = n / m :=
  Nat.Ioc_filter_dvd_card_eq_div n m

theorem factorization_factorial {n p b : ℕ} (hp : p.Prime) (hb : n < p ^ b) :
    (n !).factorization p = ∑ k ∈ Ico 1 b, n / p ^ k := by
  rcases Nat.eq_zero_or_pos n with rfl | hn
  · simp
  have h := hp.emultiplicity_factorial (Nat.log_lt_of_lt_pow hn.ne' hb)
  have hfin : FiniteMultiplicity p n ! :=
    Nat.finiteMultiplicity_iff.mpr ⟨hp.ne_one, Nat.factorial_pos n⟩
  rw [hfin.emultiplicity_eq_multiplicity, Nat.multiplicity_eq_factorization hp] at h
  exact_mod_cast h

theorem factorization_factorial_le {n p : ℕ} (hp : p.Prime) :
    (n !).factorization p = ∑ k ∈ Ico 1 (n + 1), n / p ^ k := by
  apply factorization_factorial hp
  calc n < 2 ^ n := n.lt_two_pow_self
    _ ≤ p ^ n := Nat.pow_le_pow_left hp.two_le n
    _ ≤ p ^ (n + 1) := Nat.pow_le_pow_right hp.pos (Nat.le_succ n)

theorem factorization_factorial_100_two : (100 !).factorization 2 = 97 := by
  rw [factorization_factorial (b := 7) Nat.prime_two (by norm_num)]
  decide

theorem factorization_factorial_100_five : (100 !).factorization 5 = 24 := by
  rw [factorization_factorial (b := 3) Nat.prime_five (by norm_num)]
  decide

theorem ten_pow_dvd_factorial_100 : 10 ^ 24 ∣ 100 ! ∧ ¬ 10 ^ 25 ∣ 100 ! := by
  have h0 : 100 ! ≠ 0 := (Nat.factorial_pos 100).ne'
  have h2 := factorization_factorial_100_two
  have h5 := factorization_factorial_100_five
  have e24 : (10 : ℕ) ^ 24 = 2 ^ 24 * 5 ^ 24 := by norm_num
  have e25 : (10 : ℕ) ^ 25 = 2 ^ 25 * 5 ^ 25 := by norm_num
  constructor
  · rw [e24]
    apply Nat.Coprime.mul_dvd_of_dvd_of_dvd (Nat.Coprime.pow 24 24 (by decide))
    · exact (Nat.prime_two.pow_dvd_iff_le_factorization h0).mpr (by omega)
    · exact (Nat.prime_five.pow_dvd_iff_le_factorization h0).mpr (by omega)
  · rw [e25]
    intro h
    have h' := (dvd_mul_left _ _).trans h
    have := (Nat.prime_five.pow_dvd_iff_le_factorization h0).mp h'
    omega

end Sierpinski250.FactorialExponent

#print axioms Sierpinski250.FactorialExponent.div_pow_eq_zero
#print axioms Sierpinski250.FactorialExponent.card_multiples
#print axioms Sierpinski250.FactorialExponent.factorization_factorial
#print axioms Sierpinski250.FactorialExponent.factorization_factorial_le
#print axioms Sierpinski250.FactorialExponent.factorization_factorial_100_two
#print axioms Sierpinski250.FactorialExponent.factorization_factorial_100_five
#print axioms Sierpinski250.FactorialExponent.ten_pow_dvd_factorial_100
