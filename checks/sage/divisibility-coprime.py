"""Exact checks of sections I and II: problems and solutions 1-53 (Sage).

Run: sage -python checks/sage/divisibility-coprime.py (plain asserts; do not
use -O).  The last line of the output is "ok divisibility-coprime: N checks".

Book: W. Sierpinski, 250 problems in elementary number theory, Russian
translation (Moscow, Prosveshchenie, 1968).  Pages are the printed pages of
that edition: problems 1-43 on pp. 16-18, problems 44-53 on p. 19,
solutions 1-43 on pp. 38-50, solutions 44-53 on pp. 51-55.  Expected values
are the book's, written below as literals read off the printed text (lists of
solutions, residues, factorizations, greedy sequences, examples); our Typst
source is not parsed.  Where the book is wrong the printed reading is kept as
a refuted check (`refuted`: the printed reading must fail) next to the
corrected one.

What is checked, by solution (page of the solution):

 1 (38)  n + 1 | n^2 + 1 only for n = 1, n <= 10^4; the identity used.
 2 (38)  the sixteen x with x - 3 | x^3 - 3, |x| <= 10^4; the identity
         (t+3)^3 - 3 = t(t^2+9t+27) + 24 in Z[t].
 3, 36, 37 (38, 48)  quadratic residues mod 7 and cubes mod 9, exhaustive
         over residues (this is the whole proof).
 4-7, 11 (38-39)  every printed congruence; 4 and 6 for k up to the bounds
         below (both depend only on a residue, so the residue check is
         complete).
 5, 9, 10, 20 (38-42)  the identities of the induction steps in Z[X, ...];
         the divisibilities for n, k, m up to the bounds below.
 8 (39)  F_n | 2^F_n - 2 and each link of the chain for n <= 12; the remark:
         341 = 11 * 31 is the least composite m with m | 2^m - 2.
12, 13 (40)  identity (1) of solution 12 in Z[a] for m <= 40 and the gcd
         formula for a, m <= 80; the sums of cubes and fifth powers by
         telescoping in Q[n] (a complete proof of both formulas).
14 (40-41)  the answer (all odd n > 1) for n <= 1500; the corrected Euler
         congruence k^(2^(s-1)) = 1 (mod 2^s), the printed 2^(k^(s-1))
         refuted; the remark: primes satisfy the Giuga divisibility, no
         composite n <= 1500 does (Giuga's conjecture itself is open).
15 (41)  the printed residues of a_n, b_n mod 5 in the four cases, n <= 400.
16, 17 (41-42)  the towers for n <= 30; -1 is not a square mod p for
         p = 3 (mod 4), p < 2000.
18, 19 (42)  n <= 300, n <= 30.
20 (42)  3^m | 2^(3^m) + 1, m <= 12; 513 | 2^513 + 1; 3 is the only
         prime p < 10^5 with p | 2^p + 1.
21 (43-44)  no odd n in (1, 2*10^5) with n | 3^n + 1; Reutter's lemma for
         a <= 60, k <= 5, and the factorization (1) in Z[b] for p <= 31.
22, 23 (44-45)  the lemmas on examples, the chain 2, 6, 66, 2^66 + 2,
         Bindschedler's 946 = 2 * 11 * 43 and the list of n <= 2000 with
         n | 2^n + 2.
24-26 (45)  residues mod 10 and mod 6 (complete); no n in (1, 10^5)
         with n | 2^n - 1.
27 (45)  n = (p-1)(kp+1) for p < 100, k <= 20; Cullen numbers n*2^n + 1
         composite for 1 < n < 141, prime for n = 141 (proved prime).
28 (45)  the construction for n <= 40 and the three printed examples.
29 (46)  the printed factorizations of n^2 - 3, n <= 27, and that 27 is the
         least n; the progression 27 + 121k.  Schinzel's remark: an a for
         each m <= 15; the polynomial statement refuted for the constant
         polynomial 1 and illustrated (Hensel lifting) for non-constant ones.
30 (46)  phi(n) | n! for n <= 300 with the decomposition used; odd
         n | 2^(n!) - 1 for n <= 200; printed q_1 - 1 < q_2 - 2 refuted.
31 (46)  the twelve printed residues of 2^n - 3 mod 65 and the period 12.
32, 33, 34 (47-48)  341, 561, 645, 1105 are the four least composite
         n | 2^n - 2; every printed congruence mod 31, 43, 5, 13, 17;
         561, 1105 the two least with also n | 3^n - 3; 341 and 6 least in
         33 and 34; the remark: 2701 = 37 * 73 is the least n with
         n | 2^n - 2, n | 3^n - 3, n does not divide 5^n - 5.
35 (48)  the printed n for each a <= 200; 561 is the least composite n with
         n | a^n - a for all a; Schinzel's pairs p, q > 10 for |a| <= 10;
         the least even n > 2 with n | 2^n - 2 (161038); the Rotkiewicz
         paragraph: printed n | a^n - 1 refuted (a = 2; s = 1), corrected
         n | a^(n-1) - 1 illustrated for s = 2, 3.
38 (49)  15^2 + 20^2 = 5^4; coprime x < y < 500 with x^2 + y^2 = z^4 have
         7 | xy; printed "m and n have equal residues" refuted (m = 4, n = 3),
         corrected "m^2 and n^2" exhaustive mod 7.
39 (49)  the family in Z[k]; the least pair (14, 20) exhaustive (the
         conditions depend on y mod x(x+1)); printed (14, 35) refuted.
40 (49)  n_s for s <= 25 (brute force) and n_100 (breadth-first search over
         residue and digit sum); printed n_20 = 9920 refuted.
41 (49)  the number n of the solution for s <= 60.
42 (49-50)  a) for n <= 5000; the printed count g + h refuted for m = 9,
         q = 3; the corrected counts g + h - h', h + g - g' for m <= 1500
         and primes q = 3 (mod 4), q < 50; b), c) for n <= 30.
43 (50)  exhaustive over residues for 4 <= n <= 12.
44 (51)  a) (n, F_n) = 1 for n <= 1000; every prime divisor of F_n has the
         form 2^(n+2) k + 1 for 2 <= n <= 6, false for n = 1 (F_1 = 5);
         b) printed gcds and (6k, 2^(6k) - 1) >= 3 for k <= 200.
45-47 (51-52)  identities in Z[k]; gcds for |k| <= 2000; greedy sequences
         t_1, t_2, t_4, t_13, t_22 and T_1, T_2, T_5, T_17; 47 for
         -8 <= a < b <= 8.
48 (52-53)  the construction of the solution run on all 286 triples of
         distinct integers in [-6, 6].
49-51 (53-54)  the printed decompositions for n <= 10^4; 17 has none
         (exhaustive); printed d | 4 refuted (the difference is 6).
52 (54)  the construction for m <= 300, k <= 20.
53 (55)  (U_m, U_n) = U_(m,n) for m, n <= 120; U_(p_k) for the first 40
         primes and U_(2^(2^k)+1) for k <= 4 pairwise coprime.

What these checks do NOT establish.  Identities in polynomial rings hold for
all values of the variables; checks over complete residue systems (solutions
3, 4, 6, 24, 26, 36, 37, 38 mod 7, 39 for x < 14, 43 for n <= 12) are complete
for what they state.  Everything else is a finite computation over the
stated ranges and does not prove the general statements, which rest on the
book's proofs (read for every problem).  Results quoted by the book from the
literature (Schinzel, Rotkiewicz, Cipolla, Reutter) are only illustrated.
Nothing here compares our text with the printed book.
"""
from collections import deque
from itertools import combinations, product
from math import gcd, isqrt

from sage.all import (
    QQ, ZZ, PolynomialRing, crt, divisors, euler_phi, factor, factorial,
    fibonacci, is_prime, next_prime, nth_prime, prime_divisors, prime_range,
)

COUNT = [0]


def check(condition, label):
    """The book's statement (or our corrected reading) holds."""
    assert bool(condition), label
    COUNT[0] += 1


def refuted(condition, label):
    """The printed reading must fail: it is kept as a refuted check."""
    assert not bool(condition), 'printed reading unexpectedly holds: ' + label
    COUNT[0] += 1


def pw(base, exponent, modulus):
    """Modular power on Python integers (Sage integers converted)."""
    return pow(int(base), int(exponent), int(modulus))


def is_composite(n):
    return n > 3 and not is_prime(n)


def digit_sum(n):
    return sum(int(c) for c in str(n))


def squarefree_sieve(limit):
    flags = [True] * (limit + 1)
    for p in range(2, isqrt(limit) + 1):
        for j in range(p * p, limit + 1, p * p):
            flags[j] = False
    return flags


# ---------------------------------------------------------------------------
# I. Divisibility: solutions 1-43
# ---------------------------------------------------------------------------

def solutions_1_to_4():
    R = PolynomialRing(ZZ, 'n')
    n = R.gen()
    # 1 (p. 38): n^2 + 1 = n(n+1) - (n-1); only n = 1.
    check(n**2 + 1 == n * (n + 1) - (n - 1), '1: identity')
    check([m for m in range(1, 10**4 + 1) if (m * m + 1) % (m + 1) == 0]
          == [1], '1: only n = 1 (n <= 10^4)')

    # 2 (p. 38): t | (t+3)^3 - 3 iff t | 24; the printed list of x.
    T = PolynomialRing(ZZ, 't')
    t = T.gen()
    check((t + 3)**3 - 3 == t * (t**2 + 9 * t + 27) + 24, '2: identity')
    check(3**3 - 3 == 24, '2: 3^3 - 3 = 24')
    printed = [-21, -9, -5, -3, -1, 0, 1, 2, 4, 5, 6, 7, 9, 11, 15, 27]
    check(sorted([3 + d for d in divisors(24)]
                 + [3 - d for d in divisors(24)]) == printed,
          '2: x = 3 + t for the sixteen divisors t of 24')
    found = [x for x in range(-10**4, 10**4 + 1)
             if x != 3 and (x**3 - 3) % (x - 3) == 0]
    check(found == printed, '2: complete list for |x| <= 10^4')

    # 3 (p. 38): residues of squares mod 7 and of their sums.
    squares = {r * r % 7 for r in range(1, 7)}
    check(squares == {1, 2, 4}, '3: squares of non-multiples of 7')
    check({(a + b) % 7 for a in squares for b in squares}
          == {1, 2, 3, 4, 5, 6}, '3: sums of two give 1, ..., 6')
    check(all(a % 7 == 0 and b % 7 == 0 for a in range(7) for b in range(7)
              if (a * a + b * b) % 7 == 0), '3: exhaustive mod 7')

    # 4 (p. 38): n = 65k + 56.
    check(56 % 5 == 1 and 56 % 13 == 4, '4: 56 = 1 (5), 56 = 4 (13)')
    check((4 * 1 + 1) % 5 == 0 and (4 * 16 + 1) % 13 == 0,
          '4: 4n^2 + 1 = 0 mod 5 and mod 13')
    check(all((4 * (65 * k + 56)**2 + 1) % 65 == 0 for k in range(1000)),
          '4: 65 | 4n^2 + 1, k < 1000')


def solutions_5_to_11():
    R = PolynomialRing(ZZ, 'X, n')
    X, n = R.gens()
    # 5 (p. 38): X = 3^(3n+3); the difference of consecutive terms.
    check(3**6 - 26 - 27 == 676 == 4 * 169, '5: n = 1 gives 676 = 4*169')
    check((27 * X - 26 * (n + 1) - 27) - (X - 26 * n - 27) == 26 * (X - 1),
          '5: difference = 26(3^(3n+3) - 1)')
    check((3**3 - 1) % 13 == 0, '5: 13 | 3^3 - 1')
    check(all((3**(3 * m + 3) - 26 * m - 27) % 169 == 0
              for m in range(1, 301)), '5: n <= 300')

    # 6 (pp. 38-39).
    check(2**6 == 64 and 64 % 9 == 1, '6: 2^6 = 64 = 1 (mod 9)')
    check(all(2**(6 * k + 2) % 18 == 4 for k in range(60)),
          '6: 2^(6k+2) = 4 (mod 18)')
    check(pw(2, 18, 19) == 1 and (2**4 + 3) % 19 == 0, '6: 2^18, 2^4 + 3')
    check(all((pw(2, 2**(6 * k + 2), 19) + 3) % 19 == 0 for k in range(40)),
          '6: 19 | 2^(2^(6k+2)) + 3, k < 40')

    # 7 (p. 39): Kraitchik.
    check(pw(2, 12, 13) == 1 and pw(2, 60, 13) == 1, '7: 2^12, 2^60')
    check(2**5 % 13 == 6 and 2**10 % 13 == 13 - 3, '7: 2^5 = 6, 2^10 = -3')
    check(pw(2, 70, 13) == 13 - 3, '7: 2^70 = -3')
    check(3**3 % 13 == 1 and pw(3, 69, 13) == 1 and pw(3, 70, 13) == 3,
          '7: 3^3, 3^69, 3^70')
    check((2**70 + 3**70) % 13 == 0, '7: 13 | 2^70 + 3^70')

    # 8 (p. 39): F_n | 2^F_n - 2 and the chain of divisibilities.
    check(all(2**m >= m + 1 for m in range(1, 200)), '8: 2^n >= n + 1')
    for m in range(1, 13):
        F = 2**(2**m) + 1
        check((2**(2**(m + 1)) - 1) % F == 0, f'8: F_{m} | 2^(2^(n+1)) - 1')
        check(2**(2**m) % 2**(m + 1) == 0, f'8: 2^(n+1) | 2^(2^n), n = {m}')
        check((pw(2, 2**(2**m), 2**(2**(m + 1)) - 1) - 1)
              % (2**(2**(m + 1)) - 1) == 0,
              f'8: 2^(2^(n+1)) - 1 | 2^(2^(2^n)) - 1, n = {m}')
        check((pw(2, F, F) - 2) % F == 0, f'8: F_{m} | 2^F - 2')
    # Remark: 341 = 11 * 31 is the least composite m with m | 2^m - 2.
    check(341 == 11 * 31 and (pw(2, 341, 341) - 2) % 341 == 0,
          '8: 341 | 2^341 - 2')
    check([m for m in range(2, 342) if is_composite(m)
           and (pw(2, m, m) - 2) % m == 0] == [341],
          '8: no composite m < 341 with m | 2^m - 2')

    # 9 (p. 39): 3^k | 2^(3^k) + 1.
    P = PolynomialRing(ZZ, 'Y')
    Y = P.gen()
    check(Y**3 + 1 == (Y + 1) * (Y**2 - Y + 1), '9: X^3 + 1')
    check(Y**2 - Y + 1 == Y**2 + 2 - (Y + 1), '9: second factor')
    check(all(pw(4, 3**k, 3) == 1 for k in range(1, 30)), '9: 4^(3^k) = 1')
    check(all((pw(2, 3**k, 3**k) + 1) % 3**k == 0 for k in range(1, 16)),
          '9: 3^k | 2^(3^k) + 1, k <= 15')

    # 10 (p. 39): A = 2^n, (4At + 1)^2 = 8A(2At^2 + t) + 1.
    S = PolynomialRing(ZZ, 'A, t')
    A, t = S.gens()
    check((4 * A * t + 1)**2 == 16 * A**2 * t**2 + 8 * A * t + 1
          == 8 * A * (2 * A * t**2 + t) + 1, '10: induction step')
    check(all(k * k % 8 == 1 for k in range(1, 400, 2)), '10: n = 1')
    check(all(pw(k, 2**m, 2**(m + 2)) == 1 for k in range(1, 200, 2)
              for m in range(1, 13)), '10: odd k < 200, n <= 12')

    # 11 (p. 39).
    check(2**5 % 11 == 10 and 10 % 11 == 10 and 10**5 % 11 == 10,
          '11: 2^5 = 10 = -1, 10^5 = -1 (mod 11)')
    check(20**5 % 11 == 1 and pw(20, 15, 11) == 1, '11: 20^5, 20^15 mod 11')
    check(20 % 31 == 31 - 11 and 20**2 % 31 == 121 % 31 == 31 - 3,
          '11: 20 = -11, 20^2 = 121 = -3 (mod 31)')
    check(20**3 % 31 == 33 % 31 == 2 and pw(20, 15, 31) == 2**5 % 31 == 1,
          '11: 20^3 = 33 = 2, 20^15 = 2^5 = 1 (mod 31)')
    check(3**4 % 61 == 20 and pw(3, 60, 61) == 1 and pw(20, 15, 61) == 1,
          '11: 3^4 = 20 (mod 61), 20^15 = 3^60 = 1')
    check((20**15 - 1) % (11 * 31 * 61) == 0, '11: 11*31*61 | 20^15 - 1')


def power_sum_mod(n, e):
    return sum(pw(k, e, n) for k in range(1, n)) % n


def solutions_12_to_15():
    # 12 (p. 40): identity (1) and the gcd formula.
    R = PolynomialRing(ZZ, 'a')
    a = R.gen()
    for m in range(1, 41):
        check(sum(a**i for i in range(m))
              == sum(a**k - 1 for k in range(1, m)) + m,
              f'12: identity (1), m = {m}')
    check(all(gcd((b**m - 1) // (b - 1), b - 1) == gcd(b - 1, m)
              for b in range(2, 81) for m in range(1, 81)),
          '12: ((a^m-1)/(a-1), a-1) = (a-1, m), a, m <= 80')

    # 13 (p. 40): the two sums by telescoping, and their quotient.
    Q = PolynomialRing(QQ, 'n')
    n = Q.gen()
    S3 = n**2 * (n + 1)**2 / 4
    S5 = n**2 * (n + 1)**2 * (2 * n**2 + 2 * n - 1) / 12
    check(S3 - S3(n - 1) == n**3 and S3(0) == 0, '13: sum of cubes')
    check(S5 - S5(n - 1) == n**5 and S5(0) == 0, '13: sum of fifth powers')
    check(3 * S5 == (2 * n**2 + 2 * n - 1) * S3, '13: quotient 2n^2+2n-1')

    # 14 (pp. 40-41): n | 1^n + ... + (n-1)^n iff n is odd.
    sums = {m: power_sum_mod(m, m) for m in range(2, 1501)}
    check([m for m in sums if sums[m] == 0] == list(range(3, 1501, 2)),
          '14: answer = odd n > 1, n <= 1500')
    # The printed congruence 2^(k^(s-1)) = 1 (mod 2^s) and the corrected one.
    refuted(pw(2, 3**(2 - 1), 2**2) == 1,
            '14: printed 2^(k^(s-1)) = 1 (mod 2^s), k = 3, s = 2')
    check(all(pw(k, 2**(s - 1), 2**s) == 1 for k in range(1, 200, 2)
              for s in range(1, 13)),
          '14: corrected k^(2^(s-1)) = 1 (mod 2^s), odd k < 200, s <= 12')
    for m in range(2, 1501, 2):
        s = ZZ(m).valuation(2)
        odd = sum(pw(k, m, 2**s) for k in range(1, m, 2))
        if (odd - m // 2) % 2**s != 0 or (sums[m] - m // 2) % 2**s != 0:
            check(False, f'14: sum = n/2 (mod 2^s), n = {m}')
    check(True, '14: both sums = n/2 (mod 2^s) for even n <= 1500')
    # Remark (Giuga): primes satisfy it, no composite n <= 1500 does.
    giuga = [m for m in range(2, 1501)
             if (power_sum_mod(m, m - 1) + 1) % m == 0]
    check(giuga == list(prime_range(2, 1501)),
          '14: remark, n | 1^(n-1) + ... + (n-1)^(n-1) + 1 iff n prime')

    # 15 (p. 41): residues of a_n, b_n mod 5 in the four printed cases.
    check([2 - 2 + 1, 2 + 2 + 1, 8 - 4 + 1, 8 + 4 + 1, 2 - 8 + 1, 2 + 8 + 1,
           8 - 1 + 1, 8 + 1 + 1] == [1, 5, 5, 13, -5, 11, 8, 10],
          '15: printed sums')
    a_res = {0: 1, 1: 0, 2: 0, 3: 3}
    b_res = {0: 0, 1: 3, 2: 1, 3: 0}
    for k in range(60):
        check([pw(2, e, 5) for e in (8 * k + 1, 4 * k + 1, 8 * k + 3,
               4 * k + 2, 8 * k + 5, 4 * k + 3, 8 * k + 7, 4 * k + 4)]
              == [2, 2, 3, 4, 2, 3, 3, 1], f'15: powers of 2 mod 5, k = {k}')
    for m in range(1, 401):
        an = 2**(2 * m + 1) - 2**(m + 1) + 1
        bn = 2**(2 * m + 1) + 2**(m + 1) + 1
        check(an % 5 == a_res[m % 4] and bn % 5 == b_res[m % 4],
              f'15: residues, n = {m}')
        check((an % 5 == 0) != (bn % 5 == 0), f'15: exactly one, n = {m}')


def solutions_16_to_20():
    # 16 (p. 41): x = 2n - 1; the first three terms; exponents are odd.
    for m in range(1, 31):
        x = 2 * m - 1
        for e in (1, x, x**x):
            check((pw(x, e, m) + 1) % m == 0, f'16: n = {m}')
        check(x % 2 == 1 and x**x % 2 == 1, f'16: odd exponents, n = {m}')

    # 17 (pp. 41-42): -1 is not a square mod p = 4k + 3.
    for p in prime_range(3, 2000):
        if p % 4 == 3:
            check(all(y * y % p != p - 1 for y in range(p)),
                  f'17: -1 non-residue mod {p}')
    for p in (3, 7, 11, 19, 23):
        for x in range(2, 50, 2):
            check((pw(x, x, p) + 1) % p != 0
                  and (pw(x, x**x, p) + 1) % p != 0, f'17: p = {p}, x = {x}')

    # 18 (p. 42): n^2 | (n+1)^n - 1.
    check(all((pw(m + 1, m, m * m) - 1) % (m * m) == 0
              for m in range(1, 301)), '18: n <= 300')
    check(all(ZZ(m).binomial(1) * m == m * m
              and all(ZZ(m).binomial(k) * m**k % (m * m) == 0
                      for k in range(2, m + 1)) for m in range(2, 61)),
          '18: second term n^2, later terms divisible by n^2, n <= 60')

    # 19 (p. 42).
    check(all((pw(2, (2**m - 1) * m, (2**m - 1)**2) - 1) % (2**m - 1)**2
              == 0 for m in range(1, 31)), '19: n <= 30')

    # 20 (p. 42).
    S = PolynomialRing(ZZ, 'A, k')
    A, k = S.gens()
    check((A * k - 1)**3
          == A**3 * k**3 - 3 * A**2 * k**2 + 3 * A * k - 1,
          '20: (3^m k - 1)^3')
    check(all((pw(2, 3**m, 3**m) + 1) % 3**m == 0 for m in range(1, 13)),
          '20: 3^m | 2^(3^m) + 1, m <= 12')
    check((2**9 + 1) % 9 == 0 and 2**9 + 1 == 513
          and (pw(2, 513, 513) + 1) % 513 == 0, '20: 9 -> 513')
    check([p for p in prime_range(2, 10**5) if (pw(2, p, p) + 1) % p == 0]
          == [3], '20: only prime p = 3, p < 10^5')


def solutions_21_to_23():
    # 21 (pp. 43-44): no odd n > 1 with n | 3^n + 1.
    check([m for m in range(1, 2 * 10**5, 2) if (pw(3, m, m) + 1) % m == 0]
          == [1], '21: only n = 1 among odd n < 2*10^5')
    # Reutter's theorem: the lemma and its induction.
    B = PolynomialRing(ZZ, 'b')
    b = B.gen()
    for p in prime_range(3, 32):
        alt = sum((-b)**i for i in range(p))
        check(b**p + 1 == (b + 1) * alt, f'21: formula (1), p = {p}')
        check(alt(-1) == p, f'21: second factor = p at b = -1, p = {p}')
    check([a for a in range(1, 40) if (a + 1) & a == 0] == [1, 3, 7, 15, 31],
          '21: a + 1 a power of 2 for a = 1, 3, 7, 15, 31')
    for a in range(2, 61):
        if (a + 1) & a == 0:
            continue
        p = min(q for q in prime_divisors(a + 1) if q > 2)
        for k in range(0, 6):
            check((pw(a, p**k, p**(k + 1)) + 1) % p**(k + 1) == 0,
                  f'21: p^(k+1) | a^(p^k) + 1, a = {a}, k = {k}')

    # 22 (p. 44): odd a > 1; s = 2 and the next term of the lemma.
    for a in range(3, 100, 2):
        check((a * a + 1) % 4 == 2 and a * a % 8 == 1, f'22: a = {a}, s = 2')
        s1 = a**2 + 1
        check(s1 % 4 == 2 and (pw(a, s1, 4) + 1) % 4 == 2
              and (pw(a, s1, s1) + 1) % s1 == 0 and s1 > 2,
              f'22: s_1 = a^2 + 1, a = {a}')
        check(((a**2 + 1) // 2) % 2 == 1, f'22: m = (a^2+1)/2 odd, a = {a}')
    s1 = 3**2 + 1
    m1 = (3**s1 + 1) // s1
    check((3**s1 + 1) % s1 == 0 and m1 % 2 == 1, '22: a = 3, m odd for s_1')
    s2 = 3**s1 + 1
    check(s2 % 4 == 2 and (pw(3, s2, s2) + 1) % s2 == 0,
          '22: a = 3, s_2 = 3^10 + 1')

    # 23 (pp. 44-45): the chain 2, 6, 66, 2^66 + 2.
    chain = [2]
    for _ in range(3):
        chain.append(2**chain[-1] + 2)
    check(chain == [2, 6, 66, 2**66 + 2], '23: printed chain')
    for m in chain:
        check((pw(2, m, m) + 2) % m == 0
              and (pw(2, m, m - 1) + 1) % (m - 1) == 0,
              f'23: n | 2^n + 2, n - 1 | 2^n + 1, n = {m}')
    for m in chain[:3]:
        check(((2**m + 2) // m) % 2 == 1 and ((2**m + 1) // (m - 1)) % 2 == 1,
              f'23: k and m odd, n = {m}')
    check(946 == 2 * 11 * 43 and 2**5 + 1 == 33 and 945 == 5 * 189,
          '23: 946 = 2*11*43, 945 = 5*189')
    check(2**7 == 128 == 3 * 43 - 1 and 945 == 7 * 135, '23: 2^7 = 3*43 - 1')
    check((pw(2, 945, 11 * 43) + 1) % (11 * 43) == 0
          and (pw(2, 946, 946) + 2) % 946 == 0, '23: 946 | 2^946 + 2')
    check([m for m in range(1, 2001) if (pw(2, m, m) + 2) % m == 0]
          == [1, 2, 6, 66, 946], '23: all n <= 2000; 946 not in the chain')


def solutions_24_to_28():
    # 24 (p. 45).
    check([r for r in range(10) if (r**10 + 1) % 10 == 0] == [3, 7],
          '24: residues mod 10')
    check([a for a in range(1, 1001) if (a**10 + 1) % 10 == 0]
          == [a for a in range(1, 1001) if a % 10 in (3, 7)], '24: a <= 1000')

    # 25 (p. 45).
    check(all(pw(2, m, m) != 1 for m in range(2, 10**5)),
          '25: no n in (1, 10^5) with n | 2^n - 1')

    # 26 (p. 45): residues mod 6 (complete).
    check([r for r in range(1, 7) if (r * 2**r + 1) % 3 == 0] == [1, 2],
          '26: n = 1, 2 (mod 6)')
    check(all(((m * pw(2, m, 3) + 1) % 3 == 0) == (m % 6 in (1, 2))
              for m in range(1, 6001)), '26: n <= 6000')

    # 27 (p. 45): n = (p-1)(kp+1).
    for p in prime_range(3, 100):
        for k in range(21):
            m = (p - 1) * (k * p + 1)
            check(m % p == p - 1 and m % (p - 1) == 0
                  and (m * pw(2, m, p) + 1) % p == 0,
                  f'27: p = {p}, k = {k}')
    # Remark: Cullen numbers.
    check(all(not is_prime(m * 2**m + 1) for m in range(2, 141)),
          '27: n*2^n + 1 composite for 1 < n < 141')
    check(is_prime(141 * 2**141 + 1), '27: 141*2^141 + 1 is prime')

    # 28 (p. 45): x = 2^k, y = 2p, p > 2^(k-1) k.
    for m in range(1, 41):
        k = 2
        while 2**k <= m:
            k += 1
        p = next_prime(2**(k - 1) * k)
        x, y = 2**k, 2 * p
        check(x > m and y % x != 0 and pw(y, y, x**x) == 0
              and 2 * p > 2**k * k, f'28: n = {m}')
    for x, y in ((4, 10), (8, 12), (9, 21)):
        check(y**y % x**x == 0 and y % x != 0, f'28: {x}^{x} | {y}^{y}')


def solutions_29_to_31():
    # 29 (p. 46): the printed factorizations of n^2 - 3.
    printed = {
        1: -2, 2: 1, 3: [2, 3], 4: [13], 5: [2, 11], 6: [3, 11], 7: [2, 23],
        8: [61], 9: [2, 3, 13], 10: [97], 11: [2, 59], 12: [3, 47],
        13: [2, 83], 14: [193], 15: [2, 3, 37], 16: [11, 23],
        17: [2, 11, 13], 18: [3, 107], 19: [2, 179], 20: [397],
        21: [2, 3, 73], 22: [13, 37], 23: [2, 263], 24: [3, 191],
        25: [2, 311], 26: [673], 27: [2, 3, 11, 11],
    }
    for m, f in printed.items():
        if isinstance(f, list):
            prod = 1
            for q in f:
                check(is_prime(q), f'29: {q} prime')
                prod *= q
            check(m * m - 3 == prod, f'29: {m}^2 - 3')
        else:
            check(m * m - 3 == f, f'29: {m}^2 - 3 = {f}')
    check([m for m in range(1, 28) if not ZZ(m * m - 3).is_squarefree()]
          == [27], '29: least n with a square divisor is 27')
    K = PolynomialRing(ZZ, 'k')
    k = K.gen()
    check((27 + 121 * k)**2 - 3 == 121 * (6 + 54 * k + 121 * k**2),
          '29: 11^2 | (27 + 121k)^2 - 3')
    # Schinzel's remark, first statement: an a for each m <= 15.
    sf = squarefree_sieve(10**5 + 300)
    for m in range(1, 16):
        a = next(a for a in range(0, 10**5)
                 if all(sf[i * i + a] for i in range(1, m + 1)))
        check(all(ZZ(i * i + a).is_squarefree() for i in range(1, m + 1)),
              f'29: remark, m = {m}, a = {a}')
    # Second statement: false for the constant polynomial 1 (printed
    # without "non-constant"); for non-constant f, a prime p with a simple
    # root mod p lifts to a root mod p^2 (Hensel), illustrated.
    refuted(any(ZZ(1) % (d * d) == 0 for d in range(2, 10)),
            '29: remark as printed, f(x) = 1 has a square divisor > 1')
    X = PolynomialRing(ZZ, 'x').gen()
    for f in (X, 2 * X + 1, X**2 + 1, X**2 + X + 1, X**2 - 3, X**3 + 2,
              X**4 + X + 1):
        hits = [x for x in range(1, 3001)
                if not ZZ(f(x)).is_squarefree()]
        check(len(hits) > 100, f'29: remark, {f}: square divisors often')
        p = next(p for p in prime_range(3, 200)
                 if f.discriminant() % p != 0 and f.leading_coefficient() % p
                 and any(f(r) % p == 0 for r in range(p))) \
            if f.degree() > 1 else 3
        r = next(r for r in range(p * p) if f(r) % (p * p) == 0)
        check(all(f(r + j * p * p) % (p * p) == 0 for j in range(20)),
              f'29: remark, {f}: p^2 | f(x) on a progression, p = {p}')

    # 30 (p. 46): phi(n) | n! and odd n | 2^(n!) - 1.
    for m in range(1, 301):
        check(factorial(m) % euler_phi(m) == 0, f'30: phi({m}) | {m}!')
        if m > 1:
            fac = list(factor(m))
            part1 = 1
            part2 = 1
            for q, e in fac:
                part1 *= q**(e - 1)
                part2 *= q - 1
            check(euler_phi(m) == part1 * part2 and m % part1 == 0
                  and factorial(m - 1) % part2 == 0,
                  f'30: decomposition of phi({m})')
    check(all(pw(2, factorial(m), m) == 1 % m for m in range(1, 201, 2)),
          '30: odd n | 2^(n!) - 1, n <= 200')
    refuted(2 - 1 < 3 - 2, '30: printed q_1 - 1 < q_2 - 2 for q_1 = 2, q_2 = 3')
    check(2 - 1 < 3 - 1, '30: corrected q_1 - 1 < q_2 - 1')

    # 31 (p. 46).
    check(pw(2, 4, 5) == 1 and pw(2, 12, 13) == 1, '31: Fermat')
    check(2**3 % 5 == 3 and 2**4 % 13 == 3, '31: 2^3 = 3 (5), 2^4 = 3 (13)')
    check(all((2**(4 * k + 3) - 3) % 5 == 0 and (2**(12 * k + 4) - 3) % 13
              == 0 for k in range(100)), '31: k < 100')
    check(2**6 % 65 == 64 and 2**12 % 65 == 1, '31: 2^6 = -1, 2^12 = 1')
    check([(2**m - 3) % 65 for m in range(2, 14)]
          == [1, 5, 13, 29, 61, 60, 58, 54, 46, 30, 63, 64],
          '31: printed residues')
    check(all((2**m - 3) % 65 != 0 for m in range(2, 2000)), '31: n < 2000')


def solutions_32_to_35():
    # 32 (pp. 47-48).
    psp2 = [m for m in range(2, 1106) if is_composite(m)
            and (pw(2, m, m) - 2) % m == 0]
    check(psp2 == [341, 561, 645, 1105], '32: four least composite n')
    check(pw(3, 30, 31) == 1 and pw(3, 330, 31) == 1
          and pw(3, 341, 31) == pw(3, 11, 31), '32: 3^341 = 3^11 (31)')
    check(3**3 % 31 == 31 - 4 and 3**9 % 31 == (-64) % 31 == 31 - 2,
          '32: 3^3 = -4, 3^9 = -64 = -2 (mod 31)')
    check(3**11 % 31 == 31 - 18 and (3**341 - 3) % 31 == (-21) % 31,
          '32: 3^11 = -18, 3^341 - 3 = -21 (mod 31)')
    check(561 == 3 * 11 * 17 and (3**10 - 1) % 11 == 0 and 340 == 10 * 34
          and (3**16 - 1) % 17 == 0 and 560 == 16 * 35, '32: 561')
    check((pw(3, 561, 561) - 3) % 561 == 0, '32: 561 | 3^561 - 3')
    check(645 == 3 * 5 * 43 and pw(3, 42, 43) == 1 and 630 == 42 * 15
          and pw(3, 645, 43) == pw(3, 15, 43), '32: 645, 3^645 = 3^15')
    check(3**4 % 43 == 43 - 5 and 3**6 % 43 == (-45) % 43 == 43 - 2
          and 3**12 % 43 == 4 and 3**15 % 43 == 108 % 43 == 22,
          '32: 3^4 = -5, 3^6 = -2, 3^12 = 4, 3^15 = 22 (mod 43)')
    check((3**645 - 3) % 43 == 19, '32: 3^645 - 3 = 19 (mod 43)')
    check(1105 == 5 * 13 * 17 and 3**4 % 5 == 1 and 3**12 % 13 == 1
          and 3**16 % 17 == 1 and 1104 == 16 * 69 and 1104 % 4 == 0
          and 1104 % 12 == 0, '32: 1105')
    check([m for m in psp2 if (pw(3, m, m) - 3) % m == 0] == [561, 1105],
          '32: two least composite n | 2^n - 2, n | 3^n - 3')

    # 33 (p. 48).
    check(next(m for m in range(1, 10**4) if (pw(2, m, m) - 2) % m == 0
               and (pw(3, m, m) - 3) % m != 0) == 341, '33: least n is 341')
    check(next(m for m in range(1, 10**4) if (pw(2, m, m) - 2) % m == 0
               and (pw(3, m, m) - 3) % m == 0
               and (pw(5, m, m) - 5) % m != 0) == 2701 == 37 * 73,
          '33: remark, least n is 37*73')

    # 34 (p. 48).
    check(3**4 - 3 == 78 and 78 % 4 != 0 and 2**6 - 2 == 62 and 62 % 6 != 0
          and (3**6 - 3) % 6 == 0, '34: 4, 6')
    check(next(m for m in range(1, 100) if (pw(2, m, m) - 2) % m != 0
               and (pw(3, m, m) - 3) % m == 0) == 6, '34: least n is 6')

    # 35 (p. 48): the printed n for each a.
    for a in range(1, 201):
        if a == 1:
            m = 4
        elif a == 2:
            m = 341
        elif is_prime(a):
            m = 2 * a
        else:
            m = a
        check(is_composite(m) and (pw(a, m, m) - a) % m == 0,
              f'35: a = {a}, n = {m}')
    check(2**10 - 1 == 1023 and 1023 % 11 == 0 and 31 == 2**5 - 1
          and 340 % 10 == 0 and 340 % 5 == 0, '35: 341 | 2^341 - 2')
    # Remark: 561 is the least composite n with n | a^n - a for every a
    # (a mod n suffices).
    least = next(m for m in range(4, 10**4) if is_composite(m)
                 and all((pw(a, m, m) - a) % m == 0 for a in range(m)))
    check(least == 561, '35: remark, least such composite n is 561')
    # Schinzel: distinct primes p, q > m with pq | a^(pq) - a (m = 10).
    ps = list(prime_range(11, 400))
    for a in range(-10, 11):
        pair = next(((p, q) for p, q in combinations(ps, 2)
                     if (pw(a, p * q, p * q) - a) % (p * q) == 0), None)
        check(pair is not None, f'35: remark, Schinzel pair for a = {a}')
    # Rotkiewicz (pp. 341-342): even n > 2 with n | 2^n - 2; least 161038.
    check(next(m for m in range(4, 200000, 2) if (pw(2, m, m) - 2) % m == 0)
          == 161038 == 2 * 73 * 1103, '35: remark, least even n > 2, a = 2')
    # Rotkiewicz (pp. 115-116).  Printed: n | a^n - 1 for products of s
    # distinct primes.  For a = 2 there is no n > 1 at all (solution 25);
    # for s = 1 only primes dividing a - 1 occur.
    for a in range(2, 21):
        check([p for p in prime_range(2, 1000) if pw(a, p, p) == 1 % p]
              == [p for p in prime_range(2, 1000) if (a - 1) % p == 0],
              f'35: remark, printed reading fails for s = 1, a = {a}')
    refuted(any(pw(2, m, m) == 1 for m in range(2, 10**4)),
            '35: remark, printed n | 2^n - 1 for some n > 1')
    # Corrected: n | a^(n-1) - 1; products of 2 and 3 distinct primes occur.
    for a in (2, 3, 5, 7):
        kinds = set()
        for m in range(4, 20000):
            if pw(a, m - 1, m) == 1 and is_composite(m):
                f = factor(m)
                if all(e == 1 for _, e in f):
                    kinds.add(len(f))
        check({2, 3} <= kinds, f'35: remark, corrected reading, a = {a}')


def solutions_36_to_43():
    # 36, 37 (p. 48): cubes mod 9.
    check({r**3 % 9 for r in range(9) if r % 3} == {1, 8}, '36: cubes')
    check(all((s1 + s2 + s3) % 9 for s1 in (1, -1) for s2 in (1, -1)
              for s3 in (1, -1)), '36: +-1 +-1 +-1')
    check(all(a * b * c % 3 == 0 for a, b, c in product(range(9), repeat=3)
              if (a**3 + b**3 + c**3) % 9 == 0), '36: exhaustive mod 9')
    check(all(sum(s) % 9 for s in product((1, -1), repeat=5)), '37: signs')
    check(all(a1 * a2 * a3 * a4 * a5 % 3 == 0
              for a1, a2, a3, a4, a5 in product(range(9), repeat=5)
              if (a1**3 + a2**3 + a3**3 + a4**3 + a5**3) % 9 == 0),
          '37: exhaustive mod 9')

    # 38 (p. 49).
    check(15**2 + 20**2 == 5**4 and (15 * 20) % 7 != 0, '38: 15, 20, 5')
    found = 0
    for x in range(1, 500):
        for y in range(x + 1, 500):
            s = x * x + y * y
            r = isqrt(s)
            if r * r == s and isqrt(r)**2 == r and gcd(x, y) == 1:
                found += 1
                check(x * y % 7 == 0, f'38: 7 | xy for ({x}, {y})')
    check(found > 0, '38: solutions exist below 500')
    check(7**2 + 24**2 == 5**4, '38: m = 4, n = 3: x = 7, y = 24, z = 5')
    refuted(4 % 7 == 3 % 7, '38: printed "m and n have equal residues"')
    check(16 % 7 == 9 % 7 == 2, '38: corrected, m^2 = n^2 = 2 (mod 7)')
    sq7 = {r * r % 7 for r in range(7)}
    check(all((m * m - n * n) % 7 == 0 for m in range(1, 7)
              for n in range(1, 7) if (m * m + n * n) % 7 in sq7),
          '38: exhaustive mod 7')

    # 39 (p. 49).
    K = PolynomialRing(ZZ, 'k')
    k = K.gen()
    x = 36 * k + 14
    y = (12 * k + 5) * (18 * k + 7)
    check(x * (x + 1) == 6 * y and y + 1 == 6 * (36 * k**2 + 29 * k + 6),
          '39: x(x+1) = 6y, 6 | y + 1')

    def good(x, y):
        return (y * (y + 1) % (x * (x + 1)) == 0 and y % x and y % (x + 1)
                and (y + 1) % x and (y + 1) % (x + 1))

    for kk in range(101):
        xv, yv = 36 * kk + 14, (12 * kk + 5) * (18 * kk + 7)
        check(good(xv, yv) and yv % 2 == 1 and yv % 3 != 0,
              f'39: family, k = {kk}')
    check(not any(good(xv, yv) for xv in range(1, 14)
                  for yv in range(1, xv * (xv + 1) + 1)),
          '39: no pair with x < 14 (complete residue systems)')
    check([yv for yv in range(1, 36) if good(14, yv)] == [20, 35],
          '39: for x = 14 the least y is 20')
    check(not any(good(xv, yv) for yv in range(1, 20)
                  for xv in range(1, yv + 1)), '39: no pair with y < 20')
    refuted(not good(14, 20), '39: printed "14, 35 is the least pair"')

    # 40 (p. 49): n_s.
    printed = {10: 190, 11: 209, 12: 48, 13: 247, 14: 266, 15: 195,
               16: 448, 17: 476, 18: 198, 19: 874, 20: 3980, 21: 399,
               22: 2398, 23: 1679, 24: 888, 25: 4975}
    for s in range(1, 26):
        m = s
        while digit_sum(m) != s:
            m += s
        check(m == (s if s < 10 else printed[s]), f'40: n_{s}')
    refuted(next(m for m in range(20, 10**4, 20) if digit_sum(m) == 20)
            == 9920, '40: printed n_20 = 9920')
    check(9920 % 20 == 0 and digit_sum(9920) == 20 and 3980 < 9920,
          '40: 9920 qualifies but is not the least')

    def least_multiple(s):
        # Breadth-first search over (residue, digit sum); the first visit of
        # a state is by the least number reaching it.
        start = (0, 0)
        parent = {start: None}
        queue = deque()
        for d in range(1, 10):
            st = (d % s, d)
            if d <= s and st not in parent:
                parent[st] = (start, d)
                queue.append(st)
        while queue:
            st = queue.popleft()
            if st == (0, s):
                digits = []
                while parent[st] is not None:
                    st, d = parent[st]
                    digits.append(d)
                return int(''.join(map(str, reversed(digits))))
            r, t = st
            for d in range(10):
                nxt = ((10 * r + d) % s, t + d)
                if t + d <= s and nxt not in parent:
                    parent[nxt] = (st, d)
                    queue.append(nxt)
        return None

    check(all(least_multiple(s) == (s if s < 10 else printed[s])
              for s in range(1, 26)), '40: search agrees for s <= 25')
    check(least_multiple(100) == 19999999999900, '40: n_100')
    check(digit_sum(199999999999) == 100, '40: digit sum of 199 999 999 999')

    # 41 (p. 49).
    for s in range(1, 61):
        al, be = ZZ(s).valuation(2), ZZ(s).valuation(5)
        t = s // (2**al * 5**be)
        ph = euler_phi(t)
        check(pw(10, ph, t) == 1 % t, f'41: 10^phi(t) = 1 (mod t), s = {s}')
        m = 10**(al + be) * sum(10**(i * ph) for i in range(1, s + 1))
        check(m % s == 0 and digit_sum(m) == s, f'41: s = {s}')

    # 42 (pp. 49-50).
    def counts(m):
        ds = divisors(m)
        return (sum(1 for d in ds if d % 4 == 1),
                sum(1 for d in ds if d % 4 == 3))

    check(all(g >= h for g, h in map(counts, range(1, 5001))),
          '42: a) n <= 5000')
    g, h = counts(9)
    refuted(counts(27)[0] == g + h,
            '42: printed "g + h divisors 4k+1 of mq", m = 9, q = 3')
    for q in prime_range(3, 50):
        if q % 4 != 3:
            continue
        for m in range(1, 1501):
            g, h = counts(m)
            g1, h1 = counts(m // q) if m % q == 0 else (0, 0)
            c1, c3 = counts(m * q)
            check(c1 == g + h - h1 and c3 == h + g - g1 and g1 >= h1,
                  f'42: corrected counts, m = {m}, q = {q}')
    for m in range(1, 31):
        check(counts(3**(2 * m - 1)) == (m, m), f'42: b) 3^(2n-1), n = {m}')
        check(sorted(d for d in divisors(3**(2 * m - 1)) if d % 4 == 1)
              == [3**(2 * i) for i in range(m)], f'42: b) list, n = {m}')
        check(counts(3**(2 * m)) == (m + 1, m), f'42: c) 3^(2n), n = {m}')
        check(counts(5**m) == (m + 1, 0), f'42: c) 5^n, n = {m}')

    # 43 (p. 50): exhaustive over residues.
    for n in range(4, 13):
        for a, b, c in product(range(n), repeat=3):
            r = next(r for r in range(n)
                     if r not in ((-a) % n, (-b) % n, (-c) % n))
            check((r + a) % n and (r + b) % n and (r + c) % n,
                  f'43: n = {n}, ({a}, {b}, {c})')
    check(all(any((k + a) % 3 == 0 for a in (0, 1, 2)) for k in range(3)),
          '43: n > 3 is needed (a, b, c = 0, 1, 2, n = 3)')


# ---------------------------------------------------------------------------
# II. Coprime numbers: solutions 44-53
# ---------------------------------------------------------------------------

def solutions_44_to_47():
    # 44 a) (p. 51).
    check(all(gcd(m, (pw(2, 2**m, m) + 1) % m) == 1 for m in range(1, 1001)),
          '44: a) (n, F_n) = 1, n <= 1000')
    refuted(5 % 2**(1 + 2) == 1,
            '44: a) printed form 2^(n+2) k + 1 for n = 1 (F_1 = 5)')
    check(5 % 2**(1 + 1) == 1, '44: a) for n = 1 only 2^(n+1) k + 1')
    for m in range(2, 7):
        F = 2**(2**m) + 1
        check(all(p % 2**(m + 2) == 1 for p in prime_divisors(F)),
              f'44: a) prime divisors of F_{m} are 2^(n+2) k + 1')
    check(all(2**(m + 2) + 1 > m for m in range(1, 200)), '44: a) bound')
    # 44 b).
    check([gcd(m, 2**m - 1) for m in range(1, 7)] == [1, 1, 1, 1, 1, 3],
          '44: b) printed gcds, least n = 6')
    check(all(gcd(6 * k, 2**(6 * k) - 1) >= 3 for k in range(1, 201)),
          '44: b) k <= 200')

    # 45 (p. 51).
    K = PolynomialRing(ZZ, 'k')
    k = K.gen()
    check(9 * (2 * k + 1) - 2 * (9 * k + 4) == 1, '45: identity')
    check(9 * k + 4 == 4 * (2 * k - 1) + (k + 8)
          and 2 * k - 1 == 2 * (k + 8) - 17, '45: Euclid steps')
    check(all(gcd(2 * kk + 1, 9 * kk + 4) == 1
              and gcd(9 * kk + 4, 2 * kk - 1)
              == (17 if kk % 17 == 9 else 1) for kk in range(-2000, 2001)),
          '45: |k| <= 2000')

    # 46 (pp. 51-52).
    A = PolynomialRing(QQ, 'a')
    a = A.gen()
    check((2 * a + 1) * (2 * a + 2) / 2 == (a + 1) * (2 * a + 1),
          '46: t_(2a+1) = (a+1)(2a+1)')
    check((6 * a + 1) * (6 * a + 2) * (6 * a + 3) / 6
          == (6 * a + 1) * (3 * a + 1) * (2 * a + 1), '46: T_(6a+1)')
    check(((a + 1) * (2 * a + 1) - 1) % a == 0
          and ((6 * a + 1) * (3 * a + 1) * (2 * a + 1) - 1) % a == 0,
          '46: both are 1 (mod a)')

    def greedy(term, count):
        idx, seq, j = [], [], 1
        while len(idx) < count:
            v = term(j)
            if (not seq or v > seq[-1]) and all(gcd(v, u) == 1 for u in seq):
                idx.append(j)
                seq.append(v)
            j += 1
        return idx, seq

    check(greedy(lambda j: j * (j + 1) // 2, 5)
          == ([1, 2, 4, 13, 22], [1, 3, 10, 91, 253]),
          '46: a) t_1, t_2, t_4, t_13, t_22')
    check(greedy(lambda j: j * (j + 1) * (j + 2) // 6, 4)
          == ([1, 2, 5, 17], [1, 4, 35, 969]), '46: b) T_1, T_2, T_5, T_17')
    seq = [1]
    for _ in range(5):
        p = 1
        for u in seq:
            p *= u
        seq.append((p + 1) * (2 * p + 1))
    check(all(gcd(u, v) == 1 for u, v in combinations(seq, 2))
          and seq == sorted(set(seq)), '46: a) construction, 6 terms')

    # 47 (p. 52).
    for aa in range(-8, 9):
        for bb in range(aa + 1, 9):
            for kk in range(1, 31):
                n = (bb - aa) * kk + 1 - aa
                if n < 1:
                    continue
                check(aa + n == (bb - aa) * kk + 1
                      and bb + n == (bb - aa) * (kk + 1) + 1
                      and aa + n >= 1 and gcd(aa + n, bb + n) == 1,
                      f'47: a = {aa}, b = {bb}, k = {kk}')


def solutions_48_to_53():
    # 48 (pp. 52-53): the construction on all triples in [-6, 6].
    for a, b, c in combinations(range(-6, 7), 3):
        h = (a - b) * (a - c) * (b - c)
        check(h not in (0, 1, -1), f'48: h for ({a}, {b}, {c})')
        r = 1 if sum(v % 2 == 0 for v in (a, b, c)) >= 2 else 0
        check(sum((v + r) % 2 for v in (a, b, c)) >= 2, '48: r')
        res = [v % 3 for v in (a, b, c)]
        if len(set(res)) == 3:
            r0 = 0
        else:
            rho = next(x for x in res if res.count(x) >= 2)
            r0 = 1 - rho
        check(sum((v + r0) % 3 != 0 for v in (a, b, c)) >= 2, '48: r_0')
        qs = [q for q in prime_divisors(abs(h)) if q > 3]
        rs = [next(x for x in range(q) if all((v + x) % q
                                              for v in (a, b, c)))
              for q in qs]
        mods = [2, 3] + qs
        n0 = crt([r, r0] + rs, mods)
        M = 1
        for q in mods:
            M *= q
        for j in range(5):
            n = n0 % M + j * M + M
            check(all(gcd(u + n, v + n) == 1
                      for u, v in combinations((a, b, c), 2)),
                  f'48: ({a}, {b}, {c}), n = {n}')

    # 49 (p. 53).
    check(all(gcd(1 + n, 3 + n) > 1 if n % 2 else gcd(2 + n, 4 + n) > 1
              for n in range(1, 1001)), '49: 1, 2, 3, 4')

    # 50 (p. 53).
    for n in range(7, 10**4 + 1):
        if n % 2:
            u, v = 2, n - 2
        elif n % 4 == 0:
            u, v = 2 * (n // 4) - 1, 2 * (n // 4) + 1
        else:
            kk = (n - 2) // 4
            u, v = 2 * kk + 3, 2 * kk - 1
        if not (u > 1 and v > 1 and u + v == n and gcd(u, v) == 1):
            check(False, f'50: n = {n}')
    check(True, '50: printed decompositions, 7 <= n <= 10^4')

    # 51 (pp. 53-54).
    K = PolynomialRing(ZZ, 'k')
    k = K.gen()
    forms = {
        (6, 0): (2, 3, 6 * (k - 1) + 1), (6, 2): (3, 4, 6 * (k - 1) + 1),
        (6, 4): (2, 3, 6 * k - 1),
        (12, 1): (6 * (k - 1) - 1, 6 * (k - 1) + 5, 9),
        (12, 3): (6 * k - 1, 6 * k + 1, 3), (12, 5): (6 * k - 5, 6 * k + 1, 9),
        (12, 7): (6 * k + 5, 6 * k - 1, 3), (12, 9): (6 * k - 1, 6 * k + 1, 9),
        (12, 11): (6 * (k + 1) - 5, 6 * (k + 1) + 1, 3),
    }
    for (mod, rem), parts in forms.items():
        check(sum(parts) == mod * k + rem, f'51: {mod}k + {rem} identity')
    refuted((6 * (k - 1) + 5) - (6 * (k - 1) - 1) == 4,
            '51: printed d | 4 (the difference of the two numbers)')
    check((6 * (k - 1) + 5) - (6 * (k - 1) - 1) == 6, '51: corrected d | 6')
    for n in range(10, 10**4 + 1):
        if n % 2 == 0:
            mod = 6
        elif n > 17:
            mod = 12
        else:
            continue
        rem = n % mod
        kk = (n - rem) // mod
        parts = [ZZ(p(kk)) if hasattr(p, 'subs') else ZZ(p)
                 for p in forms[(mod, rem)]]
        if not (sum(parts) == n and all(p > 1 for p in parts)
                and all(gcd(u, v) == 1 for u, v in combinations(parts, 2))):
            check(False, f'51: n = {n}')
    check(True, '51: printed decompositions, even n > 8, odd n > 17')
    check(not any(gcd(a, b) == gcd(a, c) == gcd(b, c) == 1
                  for a in range(2, 18) for b in range(a + 1, 18)
                  for c in [17 - a - b] if c > b),
          '51: 17 is not such a sum')
    check([(a, b, 17 - a - b) for a in range(2, 18) for b in range(a + 1, 18)
           if 17 - a - b > b and a % 2 and b % 2] == [(3, 5, 9)],
          '51: the only odd distinct triple, 3 + 5 + 9, is not coprime')

    # 52 (p. 54).
    for q in prime_range(2, 100):
        check(all(not ((2 * kk + 1) % q == 0 and (2 * kk - 1) % q == 0)
                  for kk in range(1, 200)), f'52: q = {q}')
    for m in range(1, 301):
        qs = prime_divisors(m)
        for kk in range(1, 21):
            xs = [next(x for x in range(q) if (x * (x + 2 * kk)) % q)
                  for q in qs]
            M = 1
            for q in qs:
                M *= q
            x0 = crt(xs, qs) % M if qs else 0
            x0 = x0 if x0 > 0 else x0 + M
            aa, bb = x0 + 2 * kk, x0
            check(bb >= 1 and aa - bb == 2 * kk and gcd(aa, m) == 1
                  and gcd(bb, m) == 1 and gcd(aa + m, m) == 1,
                  f'52: m = {m}, k = {kk}')

    # 53 (p. 55).
    check(fibonacci(1) == fibonacci(2) == 1, '53: U_1 = U_2 = 1')
    U = [fibonacci(i) for i in range(0, 122)]
    check(all(gcd(U[m], U[n]) == U[gcd(m, n)] for m in range(1, 121)
              for n in range(1, 121)), '53: (U_m, U_n) = U_(m,n)')
    ps = [nth_prime(i) for i in range(1, 41)]
    us = [fibonacci(p) for p in ps]
    check(us == sorted(set(us)) and all(gcd(u, v) == 1
                                        for u, v in combinations(us, 2)),
          '53: U_(p_k), first 40 primes')
    idx = [2**(2**i) + 1 for i in range(5)]
    us = [fibonacci(i) for i in idx]
    check(us == sorted(set(us)) and all(gcd(u, v) == 1
                                        for u, v in combinations(us, 2)),
          '53: U_(2^(2^k)+1), k <= 4')
    check(all(gcd(2**(2**i) + 1, 2**(2**j) + 1) == 1
              for i, j in combinations(range(12), 2)), '53: Fermat numbers')


def main():
    solutions_1_to_4()
    solutions_5_to_11()
    solutions_12_to_15()
    solutions_16_to_20()
    solutions_21_to_23()
    solutions_24_to_28()
    solutions_29_to_31()
    solutions_32_to_35()
    solutions_36_to_43()
    solutions_44_to_47()
    solutions_48_to_53()
    print(f'ok divisibility-coprime: {COUNT[0]} checks')


if __name__ == '__main__':
    main()
