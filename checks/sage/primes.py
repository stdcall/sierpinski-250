"""Exact checks of section IV: problems and solutions 76-141 (Sage).

Run: sage -python checks/sage/primes.py (plain asserts; do not use -O).
The last line of the output is "ok primes: N checks".

Book: W. Sierpinski, 250 problems in elementary number theory, Russian
translation (Moscow, Prosveshchenie, 1968).  Pages are the printed pages of
that edition: problems 76-141 on pp. 21-26, solutions 76-141 on pp. 64-87.
Expected values are the book's, written below as literals read off the
printed text (answers, factorizations, congruences, identities, examples);
our Typst source is not parsed.  Where the book is wrong the printed reading
is kept as a refuted check (`refuted`: the printed reading must fail) next
to the corrected one.  Primality is proved (`is_prime`, Lucas-Lehmer,
Proth); compositeness by a factor or by a failed probable-prime test.

What is checked, by solution (page of the solution):

 76, 77 (64)  even n <= 10^4; primes both sum and difference, r < 2000.
 78 (64)  the m-part: decades without primes 20, 32, 51, 53, 62, ...
          (printed 20, 51, 62 refuted; 321, 323, 327, 329 factored); the
          n-part: literally "no prime between n and n + 10" gives 113, 114,
          115 (printed 113, 139, 181 refuted for this reading); the printed
          answer is the three least primes n followed by a gap >= 10.
 79, 80 (64)  the identities in Z[a, b], Z[x]; the printed examples.
 81 (64-65)  squares of primes mod 8 (complete parity cases); no solution
          with all five primes < 200.
 82 (65)  2q = (k+1)[(k-1)(n-q) - 1] in Z[k, n, q]; all solutions with
          p, q < 2000: (2, 2, 3), (5, 3, 6), (3, 5, 6).
 83 (66)  the identity in Z[n]; 127, 3697, 5227 (printed 5527 and 29n + 4
          refuted); the least odd prime n with 29n + 14, 41n + 20 prime is 61
          (printed "least n = 127" refuted), then 103, 127.
 84-87 (66-68)  n = 4 (n <= 10^5); k = 1 and the four-prime examples
          (k <= 10^5); k = 1 with 26 primes, the period-210 counts 16, 6, 3
          (complete), k <= 10^5; the hundreds 1, 3, 4, 5, 10, 11 and the
          lemma (>= 76 numbers divisible by 2, 3, 5, 7, 11, complete mod 2310).
 88-90 (68-69)  p < 10^5; the 21-number lemma (complete mod 30), x <= 10^5;
          p = 5 (p < 10^6, residues mod 5 complete).
 91-97 (69-70)  identities in Z[X], Z[n]; the translator's pair 75, 1215;
          lists for n <= 10^4; s <= 6 in 94; n <= 2000 in 96; k <= 10^4 in 97.
 98, 99, 101 (70-72)  the five least n and every printed factorization.
100 (71-72)  a) n <= 10^5 (n = 7 is the exception), 3^s - 2^m = 1 and
          2^m - 3^s = 1 for s, m <= 200; b) the corrected "> 6" for every
          block starting at 7, ..., 3 * 10^4 and the printed ">= 6" refuted
          (6, ..., 29); the sequence 30, 42, 66, 78, 102, ... (gaps 12, 24).
102 (72-73)  n, n + 1 prime powers for n <= 10^6; 2^m - 1 not a perfect power
          (m <= 300); the count 29 = 23 + 5 + 1 (Lucas-Lehmer for all p <= 2300
          and for the six larger exponents up to 11213; that there is no
          other Mersenne prime between 2281 and 11213 is not checked).
103 (73)  the printed factorizations and the list 4, 9, 11 (n <= 19); the
          remark: n = 23, 37, 49, 67, 101 are semiprimes, but so are n = 41,
          59, 83, 97 (complete list for 23 <= n <= 101): printed list as a
          complete one refuted.
104-107 (73-75)  k <= 60; m = 4, 5, 6 and n <= 10^5; n <= 10^4; s <= 4 and
          n <= 5000 in 107, the corrected k >= p_s (printed k > p_s refuted
          by n = 7).
108-112 (75-76)  the congruences mod 17 and 19 for k <= 50; n = 2, ..., 8
          (printed n = 1 refuted: the number is 1); 333333331 = 17*19607843;
          further primes n = 18, 40 (not in the book); 109, 110 printed;
          111 identity in Z[X] and n <= 200; 112 m <= 8.
113 (76)  every one-digit change of 200 and of 2310k - 210 (k <= 300)
          composite; the remark: every change of at most two digits of
          977731833235239280 is composite (W. Jarnicki, M. Zenczykowski,
          2007; not in the book).
114, 115 (76-77)  n <= 1500; n <= 3000.
116-120 (77-79)  n <= 8, n <= 3, n <= 3001 (odd), m <= 6, m <= 6; 101 and
          1009.
121-124 (79-80)  the inequalities and the quadratic in Z[p]; s <= 10 with
          s = 9 added (printed list of s without primes refuted); p <= 400,
          p <= 300.
125-127 (80-81)  Schinzel's construction for -15 <= k <= 15, k != 1;
          t <= 50; a)-e) for n <= 60.
128, 129 (81-83)  F_5 = 641 * 6700417; the least k > p satisfying (1): every
          k 2^n + 1, n <= 3000, divisible by 3, 5, 17, 257, 65537, 641 or
          6700417; for m = 5 (n = 32(2t+1)) only by 641 (the printed proof
          omits this case); theorem T with seven primes, the printed six
          refuted at l = 32; 2^n + k composite for n <= 3000.
130-134 (83-84)  m <= 64, n <= 12; the least n for k <= 10; k = 2, 5, 8;
          n <= 60; k <= 100.
135 (84-85)  every printed divisibility; each a <= 100 covered (n <= 5
          except 50, 52, 68, 84, 86; n = 6 for 84); 5 * 2^1947 + 1 prime
          (Proth) and the least prime divisor of F_1945; not in the book:
          5 * 2^23473 + 1 divides F_23471 = a^(2^21526) + 1 for
          a = 2^(2^1945).
136 (85-86)  the eight cases as identities in Z[k] and for primes p < 10^4.
137-140 (86-87)  2 does not divide f(3) - f(1) = 3; Lagrange for m <= 15;
          Browkin's identity f(k) = q_k in Z[t_1, ..., t_n] (n <= 7) and the
          construction for n <= 5; m <= 10; f(a_0 x) = a_0 f_1(x) for degree
          <= 5 and the n! argument for x^2 + 1.
141 (87)  257 prime, F_8 composite (Pepin), 825753601 | F_16.

What these checks do NOT establish.  Identities in polynomial rings hold for
all values of the variables; residue checks (complete systems mod 5, 8, 30,
210, 2310, 17, 34) are complete for what they state.  Everything else is a
finite computation over the stated ranges and does not prove the general
statements, which rest on the book's proofs (read for every problem).
Theorems quoted by the book (Dirichlet, Chebyshev, Schinzel's hypothesis,
Mersenne and Fermat records, results of Reiner, Schinzel, Rotkiewicz) are
only illustrated.  Nothing here compares our text with the printed book.
"""
from itertools import combinations
from math import gcd, isqrt

from sage.all import (
    QQ, ZZ, PolynomialRing, crt, divisors, euler_phi, factor, factorial,
    is_prime, is_pseudoprime, next_prime, nth_prime,
    power_mod, prime_divisors, prime_range, prod,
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


def sieve(limit):
    flags = bytearray([1]) * (limit + 1)
    flags[0] = flags[1] = 0
    for p in range(2, isqrt(limit) + 1):
        if flags[p]:
            flags[p * p::p] = bytearray(len(range(p * p, limit + 1, p)))
    return flags


def omega_sieve(limit):
    om = [0] * (limit + 1)
    for p in range(2, limit + 1):
        if om[p] == 0:
            for j in range(p, limit + 1, p):
                om[j] += 1
    return om


def squarefree_omega(n):
    """Number of prime factors if n is squarefree, else -1."""
    f = factor(n)
    return len(f) if all(e == 1 for _, e in f) else -1


def is_prime_power(n):
    return n > 1 and len(prime_divisors(n)) == 1


def composite(n):
    """Proved composite: a failed probable-prime test or n > 3 with a
    nontrivial factor."""
    return n > 3 and not is_pseudoprime(n)


PR = sieve(2 * 10**6)


# ---------------------------------------------------------------------------

def solutions_76_to_83():
    # 76 (p. 64).
    check(all(gcd(n - 3, n - 5) == 1 and 5 < n - 1
              for n in range(8, 10**4 + 1, 2)), '76: even n <= 10^4')

    # 77 (p. 64): r = p + q = s - t; differences tried with s < 10^4.
    sums = {p + q for p in prime_range(2000) for q in prime_range(2000)
            if p + q < 2000}
    diffs = {s - t for s in prime_range(10**4) for t in (2, 3, 5, 7)
             if s > t}
    both = [r for r in prime_range(2000) if r in sums and r in diffs]
    check(both == [5], '77: only 5 (r < 2000)')

    # 78 (p. 64).
    decades = [m for m in range(1, 200)
               if not any(PR[x] for x in range(10 * m + 1, 10 * m + 10))]
    check(decades[:6] == [20, 32, 51, 53, 62, 84], '78: decades without primes')
    check(decades[:3] == [20, 32, 51], '78: corrected m = 20, 32, 51')
    refuted(decades[:3] == [20, 51, 62], '78: printed m = 20, 51, 62')
    check(321 == 3 * 107 and 323 == 17 * 19 and 327 == 3 * 109
          and 329 == 7 * 47, '78: 321, 323, 327, 329')
    literal = [n for n in range(1, 400)
               if not any(PR[x] for x in range(n + 1, n + 10))][:3]
    check(literal == [113, 114, 115],
          '78: literal reading (n natural) gives 113, 114, 115')
    refuted(literal == [113, 139, 181],
            '78: printed 113, 139, 181 under the literal reading')
    gaps = [p for p in prime_range(400) if next_prime(p) - p >= 10][:3]
    check(gaps == [113, 139, 181],
          '78: 113, 139, 181 are the least primes n with no prime in (n, n+10)')

    # 79 (p. 64).
    R = PolynomialRing(ZZ, 'a, b')
    a, b = R.gens()
    check((a**2 - b**2)**2 + (2 * a * b)**2 == (a**2 + b**2)**2, '79: identity')
    check(5**2 == 3**2 + 4**2 and 13**2 == 5**2 + 12**2
          and 17**2 == 15**2 + 8**2 and 29**2 == 21**2 + 20**2, '79: examples')
    check(all(any(isqrt(p - x * x)**2 == p - x * x for x in range(1, isqrt(p) + 1))
              for p in prime_range(5, 10**4) if p % 4 == 1),
          '79: p = 1 mod 4 is a sum of two squares (p < 10^4)')

    # 80 (p. 65).
    check(13**2 + 1 == 7**2 + 11**2 and 17**2 + 1 == 11**2 + 13**2
          and 23**2 + 1 == 13**2 + 19**2 and 31**2 + 1 == 11**2 + 29**2,
          '80: the four solutions')
    X = PolynomialRing(ZZ, 'x').gen()
    check((5 * X + 13)**2 + 1 == (3 * X + 7)**2 + (4 * X + 11)**2,
          '80: identity')

    # 81 (pp. 65-66): the square of a prime is 4 (p = 2) or 1 mod 8; no
    # parity pattern of p, q and r, s, t balances mod 8 (left 0, 5, 2;
    # right 4, 1, 6, 3), which is the book's case analysis made complete.
    lhs = {sum(c) % 8 for c in combinations_with_replacement((4, 1), 2)}
    rhs = {sum(c) % 8 for c in combinations_with_replacement((4, 1), 3)}
    check(lhs == {0, 5, 2} and rhs == {4, 1, 6, 3} and not lhs & rhs,
          '81: no parity pattern balances mod 8')
    check(all(p * p % 8 == 1 for p in prime_range(3, 1000)),
          '81: odd squares are 1 mod 8')
    ps = list(prime_range(200))
    two = {p * p + q * q for p, q in combinations_with_replacement(ps, 2)}
    three = {r * r + s * s + t * t
             for r, s, t in combinations_with_replacement(ps, 3)}
    check(not (two & three), '81: no solution with primes < 200')
    check(8 not in three and all(v >= 12 for v in three),
          '81: p = q = 2 impossible (8 < 12)')

    # 82 (p. 66).
    R = PolynomialRing(ZZ, 'k, n, q')
    k, n, q = R.gens()
    p = k * (n - q) - 1                       # from p + 1 = k(n - q)
    # with n + q + 1 = k p: 2q = (n+q) - (n-q) = (k+1)[(k-1)(n-q) - 1]
    check((k * p - 1) - (n - q) == (k + 1) * ((k - 1) * (n - q) - 1),
          '82: 2q = (k+1)[(k-1)(n-q) - 1]')
    sols = []
    ps = list(prime_range(2000))
    for p_ in ps:
        for q_ in ps:
            S = p_ * (p_ + 1) + q_ * (q_ + 1)
            n_ = (isqrt(4 * S + 1) - 1) // 2
            if n_ * (n_ + 1) == S:
                sols.append((p_, q_, n_))
    check(sorted(sols) == [(2, 2, 3), (3, 5, 6), (5, 3, 6)],
          '82: all solutions with p, q < 2000')
    check([s for s in sols if is_prime(s[2])] == [(2, 2, 3)],
          '82: r prime only for p = q = 2, r = 3')

    # 83 (pp. 66-67).
    check(X * (X + 1) + (41 * X + 20) * (41 * X + 21)
          == 2 * (29 * X + 14) * (29 * X + 15), '83: identity')
    check(all(is_prime(v) for v in (127, 3697, 5227))
          and 127 * 128 + 5227 * 5228 == 2 * 3697 * 3698
          and 29 * 127 + 14 == 3697 and 41 * 127 + 20 == 5227,
          '83: corrected r = 5227')
    refuted(127 * 128 + 5527 * 5528 == 2 * 3697 * 3698, '83: printed 5527')
    refuted(29 * 127 + 4 == 3697, '83: printed 29n + 4 (3687 = 3*1229)')
    check(29 * 127 + 4 == 3687 == 3 * 1229, '83: 3687')
    found = [n_ for n_ in prime_range(3, 200)
             if is_prime(29 * n_ + 14) and is_prime(41 * n_ + 20)]
    check(found[:3] == [61, 103, 127], '83: n = 61, 103, 127 (odd primes)')
    refuted(found[0] == 127, '83: printed "the least such n is 127"')
    check(is_prime(1783) and is_prime(2521)
          and 61 * 62 + 2521 * 2522 == 2 * 1783 * 1784, '83: n = 61')
    check(not (is_prime(29 * 2 + 14) and is_prime(41 * 2 + 20)), '83: n = 2')


def combinations_with_replacement(seq, r):
    from itertools import combinations_with_replacement as cwr
    return cwr(seq, r)


def solutions_84_to_90():
    cum = [0]
    for x in range(1, 2 * 10**5 + 200):
        cum.append(cum[-1] + PR[x])

    def count(lo, hi):          # primes in [lo, hi]
        return cum[hi] - cum[lo - 1]

    # 84 (p. 67).
    offs = (1, 3, 7, 9, 13, 15)
    check(sorted(o % 5 for o in offs) == [0, 1, 2, 3, 3, 4], '84: residues')
    check([n for n in range(1, 10**5) if all(PR[n + o] for o in offs)] == [4],
          '84: n = 4 only (n < 10^5)')
    check(all(all(PR[n + o] for o in (1, 3, 7, 9, 13)) for n in (4, 10, 100)),
          '84: remark n = 4, 10, 100')

    # 85 (pp. 67-68).
    c10 = [count(k + 1, k + 10) for k in range(10**5)]
    check(c10[1] == 5 and c10[0] == c10[2] == 4, '85: k = 1: 5; k = 0, 2: 4')
    check(max(c10[3:]) == 4, '85: at most 4 for 3 <= k < 10^5')
    check(all(c10[k] == 4 for k in (0, 2, 10, 100, 190, 820)),
          '85: remark examples')
    check([k for k in range(1000) if c10[k] == 4]
          == [0, 2, 3, 4, 9, 10, 99, 100, 189, 190, 819, 820],
          '85: the remark lists examples, not all such k (k < 1000)')

    # 86 (pp. 68-69).
    c100 = [count(k + 1, k + 100) for k in range(10**5)]
    check(c100[1] == 26 and all(c100[k] == 25 for k in (0, 2, 3, 4)),
          '86: k = 1: 26; k = 0, 2, 3, 4: 25')
    check(max(c100[5:]) <= 25 and c100.count(26) == 1, '86: k < 10^5')
    u = sorted(30 * t + g for t in range(20) for g in (5, 25))
    check(u[:13] == [5, 25, 35, 55, 65, 85, 95, 115, 125, 145, 155, 175, 185]
          and all(u[i + 6] - u[i] < 100 for i in range(len(u) - 6)),
          '86: (2) and u_(n+6) - u_n < 100')
    v = sorted(210 * t + g for t in range(5)
               for g in (7, 49, 77, 91, 119, 133, 161, 203))
    check([g for g in range(1, 211) if g % 7 == 0 and gcd(g, 30) == 1]
          == [7, 49, 77, 91, 119, 133, 161, 203], '86: the eight gamma')
    check(v[:11] == [7, 49, 77, 91, 119, 133, 161, 203, 217, 259, 287]
          and all(v[i + 3] - v[i] < 100 for i in range(len(v) - 3)),
          '86: (3) and v_(n+3) - v_n < 100')
    ok = True
    for k in range(5, 5 + 210):                 # complete: period 210
        win = range(k + 1, k + 101)
        ok &= sum(1 for x in win if x % 2 == 0) == 50
        ok &= sum(1 for x in win if x % 2 and x % 3 == 0) >= 16
        ok &= sum(1 for x in win if x % 5 == 0 and gcd(x, 6) == 1) >= 6
        ok &= sum(1 for x in win if x % 7 == 0 and gcd(x, 30) == 1) >= 3
    check(ok, '86: counts 50, 16, 6, 3 (complete mod 210)')

    # 87 (p. 69): windows k, ..., k + 99 with exactly 25 primes.
    exact = [k for k in range(1, 10**5) if count(k, k + 99) == 25]
    check(exact == [1, 3, 4, 5, 10, 11], '87: 1, 3, 4, 5, 10, 11')
    check(count(2, 101) == 26, '87: the hundred from 2 has 26 primes')
    small = (2, 3, 5, 7, 11)
    div = [0] + [1 if any(x % q == 0 for q in small) else 0
                 for x in range(1, 2310 + 101)]
    c = [0]
    for x in range(1, len(div)):
        c.append(c[-1] + div[x])
    check(min(c[k + 99] - c[k - 1] for k in range(1, 2311)) >= 76,
          '87: lemma, >= 76 (complete mod 2310)')

    # 88 (p. 69).
    check([p for p in prime_range(10**5) if power_mod(2, p, p) == p - 1]
          == [3], '88: p = 3 only (p < 10^5)')

    # 89 (pp. 69-70).
    check(min(sum(1 for y in range(x, x + 21) if y % 2 == 0 or y % 3 == 0
                  or y % 5 == 0) for x in range(30)) >= 14,
          '89: lemma, >= 14 (complete mod 30)')
    c21 = [count(x, x + 20) for x in range(1, 10**5)]
    check([x for x in range(1, 10**5) if c21[x - 1] == 8] == [1, 2, 3]
          and c21[3] == c21[4] == 7 and max(c21) == 8, '89: x = 1, 2, 3')

    # 90 (p. 70).
    offs = (0, 2, 6, 8, 12, 14)
    check(all(any((r + o) % 5 == 0 for o in offs) for r in range(5)),
          '90: one of six divisible by 5 (residues)')
    check([p for p in range(2, 10**6) if all(PR[p + o] for o in offs)] == [5],
          '90: p = 5 only (p < 10^6)')


def solutions_91_to_99():
    X = PolynomialRing(ZZ, 'X').gen()       # X = 2^k
    m, n = X - 2, X * (X - 2)
    check(m + 1 == X - 1 and n + 1 == (X - 1)**2, '91: identity')
    check(all(set(prime_divisors(2**k - 2)) == set(prime_divisors(2**k * (2**k - 2)))
              for k in range(2, 31)), '91: same prime divisors, k <= 30')
    check(75 == 3 * 5**2 and 1215 == 5 * 3**5 and 76 == 2**2 * 19
          and 1216 == 2**6 * 19, '91: translator pair 75, 1215')

    N = PolynomialRing(QQ, 'n').gen()
    check(N * (N + 1) / 2 - 1 == (N - 1) * (N + 2) / 2, '92: identity')
    check([t * (t + 1) // 2 - 1 for t in range(1, 10**4)
           if is_prime(t * (t + 1) // 2 - 1)] == [2, 5], '92: 2 and 5')
    check(N * (N + 1) * (N + 2) / 6 + 1 == (N + 3) * (N**2 + 2) / 6,
          '93: identity')
    check([t * (t + 1) * (t + 2) // 6 + 1 for t in range(1, 10**4)
           if is_prime(t * (t + 1) * (t + 2) // 6 + 1)] == [2, 5, 11],
          '93: 2, 5, 11')

    for s in range(1, 7):
        nn = ZZ.prod(nth_prime(i) - 1 for i in range(2, s + 2))
        check(all(power_mod(2, nn, nth_prime(i)) == 1 for i in range(2, s + 2)),
              '94: s = %d' % s)

    check(2 == 1 + 1 and 17 == 1 + 2**4 and 97 == 2**4 + 3**4
          and 257 == 1 + 4**4 and 641 == 2**4 + 5**4
          and all(is_prime(v) for v in (2, 17, 97, 257, 641)), '95')

    ok = True
    for t in range(1, 2001):
        lo = next(p for p in range(6 * t + 1, 1, -1) if PR[p])
        hi = next(p for p in range(6 * t + 2, 6 * t + 1000) if PR[p])
        ok &= hi >= 6 * t + 5 and hi - lo >= 4
    check(ok, '96: n <= 2000')
    check(is_prime(103) and 103 == 6 * 17 + 1 and next_prime(103) == 107
          and is_prime(101) and is_prime(109) and next_prime(13) == 17
          and next_prime(7) == 11, '96: examples')

    check(all((15 * k + 9) == 3 * (5 * k + 3) and (15 * k + 5) == 5 * (3 * k + 1)
              for k in range(1, 10**4)), '97: k < 10^4')

    # 98 (pp. 71-72).
    least = [t for t in range(2, 200) if squarefree_omega(t * t - 1) == 3][:5]
    check(least == [14, 16, 20, 22, 32], '98: 14, 16, 20, 22, 32')
    check(14**2 - 1 == 3 * 5 * 13 and 16**2 - 1 == 3 * 5 * 17
          and 18**2 - 1 == 17 * 19 and 20**2 - 1 == 19 * 21 == 3 * 7 * 19
          and 22**2 - 1 == 3 * 7 * 23 and 32**2 - 1 == 3 * 11 * 31,
          '98: printed factorizations')

    # 99 (p. 72).
    least = [t for t in range(1, 200) if squarefree_omega(t * t + 1) == 3][:5]
    check(least == [13, 17, 21, 23, 27], '99: 13, 17, 21, 23, 27')
    check(13**2 + 1 == 2 * 5 * 17 and 17**2 + 1 == 2 * 5 * 29
          and 21**2 + 1 == 2 * 13 * 17 and 23**2 + 1 == 2 * 5 * 53
          and 27**2 + 1 == 2 * 5 * 73 and 112**2 + 1 == 5 * 13 * 193,
          '99: printed factorizations')


def solutions_100_to_103():
    om = omega_sieve(10**5 + 40)
    # 100 a).
    check(all(max(om[n], om[n + 1], om[n + 2]) >= 2 for n in range(8, 10**5)),
          '100a: n > 7, n <= 10^5')
    check(om[7] == om[8] == om[9] == 1, '100a: n = 7')
    check([(s, m) for s in range(1, 201) for m in range(1, 201)
           if 3**s - 2**m == 1] == [(1, 1), (2, 3)], '100a: 3^s - 2^m = 1')
    check([(m, s) for s in range(1, 201) for m in range(1, 201)
           if 2**m - 3**s == 1] == [(2, 1)], '100a: 2^m - 3^s = 1')
    # 100 b).
    check(min(n for n in range(1, 100) if om[n] >= 3) == 30, '100b: 30 least')
    refuted(any(om[n] >= 3 for n in range(6, 30)),
            '100b: printed ">= 6" (block 6, ..., 29)')
    check(all(any(om[n] >= 3 for n in range(k, k + 24))
              for k in range(7, 3 * 10**4)), '100b: corrected "> 6"')
    seq = sorted([30] + [36 * k + 6 for k in range(1, 2000)]
                 + [36 * k + 30 for k in range(1, 2000)])
    check(seq[:5] == [30, 42, 66, 78, 102]
          and set(b - a for a, b in zip(seq, seq[1:])) == {12, 24}
          and all(len(prime_divisors(x)) >= 3 for x in seq),
          '100b: the sequence of the solution')

    # 101 (p. 73).
    least = [t for t in range(1, 300)
             if all(squarefree_omega(t + i) == 2 for i in range(3))][:5]
    check(least == [33, 85, 93, 141, 201], '101: five least')
    table = {33: (3 * 11, 2 * 17, 5 * 7), 85: (5 * 17, 2 * 43, 3 * 29),
             93: (3 * 31, 2 * 47, 5 * 19), 141: (3 * 47, 2 * 71, 11 * 13),
             201: (3 * 67, 2 * 101, 7 * 29)}
    check(all(v == (t, t + 1, t + 2) for t, v in table.items()), '101: table')
    check(all(any((t + i) % 4 == 0 for i in range(4)) for t in range(4)),
          '101: one of four divisible by 4')
    check(36 == 2**2 * 3**2 and [len(prime_divisors(x)) for x in range(33, 37)]
          == [2, 2, 2, 2], '101: 33, 34, 35, 36')

    # 102 (pp. 73-74).
    om2 = omega_sieve(10**6 + 2)
    pp = [t for t in range(2, 10**6 + 1) if om2[t] == 1 and om2[t + 1] == 1]
    mers = [2**p - 1 for p in (2, 3, 5, 7, 13, 17, 19)]
    ferm = [2**(2**j) for j in range(5)]
    check(pp == sorted(set([8] + mers + ferm)), '102: n <= 10^6')
    check(pp[:5] == [2, 3, 4, 7, 8], '102: five least')
    check(not any(ZZ(2**t - 1).is_perfect_power() for t in range(2, 301)),
          '102: 2^m - 1 not a perfect power (m <= 300)')

    def lucas_lehmer(p):
        M = ZZ(2)**p - 1
        s = ZZ(4)
        for _ in range(p - 2):
            s = (s * s - 2) % M
        return s == 0
    exps = [2] + [p for p in prime_range(3, 2300) if lucas_lehmer(p)]
    check(exps == [2, 3, 5, 7, 13, 17, 19, 31, 61, 89, 107, 127, 521, 607,
                   1279, 2203, 2281], '102: Mersenne exponents < 2300')
    big = (3217, 4253, 4423, 9689, 9941, 11213)
    check(all(lucas_lehmer(p) for p in big), '102: 3217, ..., 11213')
    check(len(exps) + len(big) + 5 + 1 == 29, '102: 23 + 5 + 1 = 29')
    # Not in the book: 2^19937 - 1 is prime (B. Tuckerman, 1971).
    check(lucas_lehmer(19937), '102: 2^19937 - 1 prime')

    # 103 (p. 74).
    check(2**2 - 1 == 3 and 2**4 - 1 == 3 * 5 and 2**9 - 1 == 7 * 73
          and 2**11 - 1 == 23 * 89 and is_prime(8191)
          and 2**15 - 1 == 7 * 31 * 151 and is_prime(2**17 - 1)
          and is_prime(2**19 - 1) and 2**21 - 1 == 7**2 * 127 * 337
          and 2**23 - 1 > 10**6 and 2**20 - 1 > 10**6, '103: factorizations')
    semi = [t for t in range(1, 20) if len(factor(2**t - 1)) == 2
            and sum(e for _, e in factor(2**t - 1)) == 2]
    check(semi == [4, 9, 11], '103: 4, 9, 11 below 10^6')
    check(all(sum(e for _, e in factor(2**t - 1)) >= 3
              for t in range(6, 61, 2)), '103: even n > 4, n <= 60')
    check(all(min(2**(t // 2) - 1, 2**(t // 2) + 1) > 3
              and ((2**(t // 2) - 1) % 3 == 0 or (2**(t // 2) + 1) % 3 == 0)
              for t in range(6, 61, 2)), '103: the translator argument')
    semis = [t for t in range(23, 102)
             if len(factor(2**t - 1)) == 2
             and all(e == 1 for _, e in factor(2**t - 1))]
    check(semis == [23, 37, 41, 49, 59, 67, 83, 97, 101],
          '103: semiprime M_n, 23 <= n <= 101')
    check(set([23, 37, 49, 67, 101]) <= set(semis), '103: printed n are')
    refuted(semis == [23, 37, 49, 67, 101],
            '103: printed list as the complete one up to 101')


def solutions_104_to_112():
    # 104 (pp. 74-75).
    ps = [nth_prime(i) for i in range(1, 70)]
    check(all(ps[k] + ps[k + 1] <= ZZ.prod(ps[:k]) for k in range(3, 61)),
          '104: 3 <= k <= 60')
    refuted(ps[2] + ps[3] <= ps[0] * ps[1], '104: k = 2 (12 > 6)')

    # 105 (p. 75).
    def q_of(t):
        p = 2
        while t % p == 0:
            p = next_prime(p)
        return p
    for mm in (4, 5, 6):
        P = ZZ.prod(ps[:mm])
        check(all(q_of(t) * mm < t for t in range(P + 1, 10**5)),
              '105: q_n/n < 1/%d for p_1...p_%d < n < 10^5' % (mm, mm))

    # 106 (p. 75).
    def kind(t):
        f = factor(t)
        return len(f) if all(e == 1 for _, e in f) else 0
    kinds = [None] + [kind(t) for t in range(1, 2 * 10**4)]
    check(all(any(kinds[x] == 2 for x in range(t + 1, 2 * t))
              for t in range(5, 10**4)), '106: two primes, 4 < n <= 10^4')
    check(all(any(kinds[x] == 3 for x in range(t + 1, 2 * t))
              for t in range(16, 10**4)), '106: three primes, 15 < n <= 10^4')
    check(not any(kinds[x] == 3 for x in range(16, 30)), '106: n = 15 fails')

    # 107 (pp. 75-76).
    ok = True
    for s in range(2, 5):
        P1 = ZZ.prod(ps[:s - 1])
        for t in range(ZZ.prod(ps[:s]) + 1, 5001):
            k, r = divmod(t, P1)
            ok &= k >= ps[s - 1]
            p = next_prime(k)
            ok &= p < 2 * k and t < P1 * p < 2 * t and p > ps[s - 1]
    check(ok, '107: s <= 4, n <= 5000 (k >= p_s)')
    k, r = divmod(7, 2)
    check(7 > 2 * 3 and k == 3, '107: n = 7, s = 2 gives k = 3 = p_2')
    refuted(k > 3, '107: printed k > p_s')

    # 108 (p. 76).
    def a(t):
        return (ZZ(10)**t - 7) // 3
    check([a(t) for t in range(1, 5)] == [1, 31, 331, 3331], '108: terms')
    refuted(is_prime(a(1)), '108: printed n = 1 (the number is 1)')
    check(all(is_prime(a(t)) for t in range(2, 9)), '108: n = 2, ..., 8')
    check(a(9) == 333333331 == 17 * 19607843, '108: 333333331')
    check(100 % 17 == 15 and power_mod(10, 8, 17) == 16
          and power_mod(10, 9, 17) == 7 and power_mod(10, 16, 17) == 1,
          '108: mod 17')
    check(100 % 19 == 5 and power_mod(10, 4, 19) == 6
          and power_mod(10, 12, 19) == 7 and power_mod(10, 18, 19) == 1,
          '108: mod 19')
    check(all(a(16 * k + 9) % 17 == 0 and a(18 * k + 12) % 19 == 0
              for k in range(51)), '108: 17 | a(16k+9), 19 | a(18k+12), k <= 50')
    # Not in the book: further primes of this form.
    check([t for t in range(9, 41) if is_prime(a(t))] == [18, 40],
          '108: next primes for n = 18, 40')

    # 109-110 (p. 76).
    check(1 + 2**4 == 17 and 2**4 + 3**4 == 97 and 3**4 + 4**4 == 337
          and 4**4 + 5**4 == 881 and all(is_prime(v) for v in (17, 97, 337, 881))
          and 5**4 + 6**4 == 1921 == 17 * 113, '109')
    check(power_mod(10, 4, 7) == 4 and power_mod(10, 6, 7) == 1
          and all((10**(6 * k + 4) + 3) % 7 == 0 for k in range(100)), '110')
    check(is_prime(13) and is_prime(103) and 1003 == 17 * 59
          and 10003 % 7 == 0, '110: remark')

    # 111 (pp. 76-77): X = 2^n.
    Y = PolynomialRing(ZZ, 'X').gen()
    check(4 * Y**4 + 1 == (2 * Y**2 - 2 * Y + 1) * (2 * Y**2 + 2 * Y + 1),
          '111: identity (1)')
    ok = True
    for t in range(2, 201):
        f1 = 2**(2 * t + 1) - 2**(t + 1) + 1
        f2 = 2**(2 * t + 1) + 2**(t + 1) + 1
        ok &= f1 * f2 == 2**(4 * t + 2) + 1 and f1 >= 25
        ok &= (f1 % 5 == 0 and f1 > 5) or (f2 % 5 == 0 and f2 > 5)
    check(ok, '111: n = 2, ..., 200')
    check(is_prime((2**6 + 1) // 5), '111: n = 1 gives 13')

    # 112 (p. 77).
    check(all(power_mod(2, factorial(mm) + k, 2**k - 1) == 1
              for mm in range(2, 9) for k in range(2, mm + 1)), '112: m <= 8')


def digit_changes(n, at_most=1):
    s = str(n)
    out = set()
    for pos in combinations(range(len(s)), at_most):
        def rec(i, cur):
            if i == len(pos):
                if cur != s:
                    out.add(int(cur))
                return
            for d in '0123456789':
                rec(i + 1, cur[:pos[i]] + d + cur[pos[i] + 1:])
        rec(0, s)
    if at_most == 2:
        out |= digit_changes(n, 1)
    return out


def solutions_113_to_124():
    # 113 (p. 77).
    check(201 == 3 * 67 and 203 == 7 * 29 and 205 == 5 * 41
          and 207 == 9 * 23 and 209 == 11 * 19, '113: 201, ..., 209')
    check(all(x < 2 or not is_prime(x) for x in digit_changes(200)),
          '113: 200')
    ok = True
    for k in range(1, 301):
        t = 2310 * k - 210
        ok &= (t + 1) % 11 == 0 and (t + 3) % 3 == 0 and (t + 7) % 7 == 0 \
            and (t + 9) % 3 == 0
        ok &= all(x < 2 or not is_prime(x) for x in digit_changes(t))
    check(ok, '113: 2310k - 210, k <= 300')
    # Not in the book: the remark's question answered.
    changes = digit_changes(977731833235239280, 2)
    check(len(changes) == 18 * 9 + 153 * 81
          and all(composite(x) for x in changes),
          '113: 977731833235239280, every change of <= 2 digits composite')

    # 114, 115 (pp. 77-78).
    def legendre(t, p):
        e, q = 0, p
        while q <= t:
            e += t // q
            q *= p
        return e

    def simple_primes(t):
        return [p for p in prime_range(t + 1) if legendre(t, p) == 1]
    ok = True
    for t in range(2, 1501):
        ok &= bool(simple_primes(t))                     # theorem T
        ok &= any(t < p < 2 * t for p in prime_range(2 * t))   # theorem Ch
        # T => Ch: a prime with exponent 1 in (2n)! lies strictly between
        # n and 2n.
        ok &= all(t < p < 2 * t for p in simple_primes(2 * t))
    check(ok, '114: n <= 1500')
    check(len(simple_primes(10)) == 1 and simple_primes(10) == [7]
          and simple_primes(11) == [7, 11], '115: 10!, 11!')
    check(all(len(list(prime_range(t + 1, 2 * t))) >= 2
              for t in range(6, 10**4)), '115: two primes in (n, 2n), n > 5')
    check(len(list(prime_range(6, 10))) == 1, '115: n = 5 has one')
    check(all(len(list(prime_range(t // 2 + 1, t + 1))) >= 2
              for t in range(11, 3001)), '115: n > 10, n <= 3000')

    # 116 (p. 78).
    for nn in range(1, 9):
        base = 2 * 3**(2**(nn - 1)) - 1
        mod = 6**nn
        kk = next(k for k in range(1, 10**6) if is_prime(mod * k + base))
        p = mod * kk + base
        check((p + 1) % 3**nn == 0 and (p - 1) % 2**nn == 0
              and len(divisors(p - 1)) > nn and len(divisors(p + 1)) > nn
              and 2**(nn - 1) >= nn, '116: n = %d' % nn)

    # 117 (p. 78).
    for nn in range(1, 4):
        P = [nth_prime(i) for i in range(1, 3 * nn + 1)]
        A = ZZ.prod(P[:nn])
        B = ZZ.prod(P[nn:2 * nn])
        C = ZZ.prod(P[2 * nn:])
        b = crt([1, -1, -2], [A, B, C])
        M = A * B * C
        kk = next(k for k in range(1, 10**6) if is_prime(M * k + b))
        p = M * kk + b
        check(all(len(prime_divisors(p + e)) >= nn for e in (-1, 1, 2)),
              '117: n = %d' % nn)

    # 118 (pp. 78-79).
    ok = True
    f = ZZ(1)                    # (n - 1)! for n = 2
    for t in range(2, 3002):
        if t % 2 == 1:
            twin = is_prime(t) and is_prime(t + 2)
            ok &= twin == (f % t != 0 and f % (t + 2) != 0)
        f *= t
    check(ok, '118: odd n <= 3001')
    check(all(3 * (t - 1) >= 2 * (t + 2) for t in range(7, 1000)),
          '118: (n+2)/3 <= (n-1)/2 for n >= 7')

    # 119, 120 (pp. 79-80).
    for mm in range(1, 7):
        kk = next(k for k in range(1, 10**6)
                  if is_prime(10**mm * k + 10**mm - 1))
        p = 10**mm * kk + 10**mm - 1
        check(str(p).endswith('9' * mm) and sum(map(int, str(p))) > mm,
              '119: m = %d' % mm)
        kk = next(k for k in range(1, 10**6) if is_prime(10**(mm + 1) * k + 1))
        p = 10**(mm + 1) * kk + 1
        check(str(p).endswith('0' * mm + '1'), '120: m = %d' % mm)
    check(next(p for p in prime_range(10**4) if str(p).count('0') == 1) == 101
          and next(p for p in prime_range(10**4)
                   if str(p).count('0') == 2) == 1009, '120: 101, 1009')

    # 121 (p. 80).
    R = PolynomialRing(ZZ, 'p')
    p = R.gen()
    sigma = 1 + p + p**2 + p**3 + p**4
    check(4 * sigma - (2 * p**2 + p)**2 == 3 * p**2 + 4 * p + 4, '121: lower')
    check((2 * p**2 + p + 2)**2 - 4 * sigma == 5 * p**2, '121: upper')
    check((2 * p**2 + p + 1)**2 == 4 * p**4 + 4 * p**3 + 5 * p**2 + 2 * p + 1,
          '121: square')
    check(4 * sigma - (2 * p**2 + p + 1)**2 == -(p**2 - 2 * p - 3)
          and p**2 - 2 * p - 3 == (p - 3) * (p + 1), '121: p^2 - 2p - 3 = 0')
    check(1 + 3 + 3**2 + 3**3 + 3**4 == 11**2, '121: p = 3')
    check([t for t in range(1, 10**4)
           if isqrt(sum(t**i for i in range(5)))**2 == sum(t**i for i in range(5))]
          == [3], '121: t = 3 only among naturals < 10^4')

    # 122 (p. 80).
    hits = {}
    for s in range(2, 11):
        hits[s] = [t**s - 1 for t in range(2, 3163) if t**s - 1 < 10**7
                   and is_prime(t**s - 1)]
    check(hits == {2: [3], 3: [7], 4: [], 5: [31], 6: [], 7: [127], 8: [],
                   9: [], 10: []}, '122: p + 1 = n^s, p < 10^7')
    check(2**4 - 1 == 3 * 5 and 2**6 - 1 == 3**2 * 7 and 2**8 - 1 == 3 * 5 * 17
          and 2**9 - 1 == 7 * 73 and 2**10 - 1 == 3 * 11 * 31,
          '122: factorizations')
    empty = [s for s in range(2, 11) if not hits[s]]
    check(empty == [4, 6, 8, 9, 10], '122: corrected s = 4, 6, 8, 9, 10')
    refuted(empty == [4, 6, 8, 10], '122: printed s = 4, 6, 8, 10')

    # 123 (pp. 80-81).
    ok = True
    for q in prime_range(7, 401):
        v = factorial(q - 1) + 1
        ok &= v % q == 0 and v != q**v.valuation(q)
    check(ok, '123: p <= 400')
    check(factorial(4) + 1 == 5**2, '123: p = 5 is the exception')
    check(all(sum(q**i for i in range(mm)) % (q - 1) == mm % (q - 1)
              for q in prime_range(3, 50) for mm in range(1, 50)),
          '123: sum of p^i = m mod p - 1')
    check(all(q**(q - 1) > (q - 1)**(q - 1) > factorial(q - 1)
              for q in prime_range(7, 200)), '123: inequalities')

    # 124 (p. 81).
    ok = True
    for q in prime_range(7, 301):
        v = factorial(q - 1) + 1
        rest = v // q**v.valuation(q)
        ok &= rest > 1 and gcd(rest, factorial(q)) == 1
    check(ok, '124: a prime divisor q > p of (p-1)! + 1, p <= 300')


def solutions_125_to_129():
    # 125 (pp. 81-82): Schinzel.
    ok = True
    for k in range(-15, 16):
        if k == 1:
            continue
        s = ZZ(k - 1).valuation(2)
        for l in range(max(s, 1), 7):
            p = ZZ(2)**(2**l) + k
            if p < 3 or not is_prime(p):      # p = 2: k even, trivial
                continue
            h1 = (p - 1) // 2**s
            ok &= (p - 1) % 2**s == 0 and h1 % 2 == 1 and h1 > 0
            e = l + euler_phi(h1)
            ok &= power_mod(2, e, p - 1) == power_mod(2, l, p - 1)
            ok &= (power_mod(2, power_mod(2, e, p - 1), p) + k) % p == 0
    check(ok, '125: the construction for -15 <= k <= 15')
    check((2**32 + 1) % 641 == 0, '125: 641 | F_5')

    # 126 (p. 82).
    check(all((power_mod(2, 2**t, 3) + 6 * u - 1) % 3 == 0
              for t in range(1, 13) for u in range(1, 51)), '126')

    # 127 (p. 82): exponents reduced mod q - 1.
    rules = [(lambda t: 2**(2 * t + 1), 3, 7), (lambda t: 2**(4 * t + 1), 7, 11),
             (lambda t: 2**(6 * t + 2), 13, 29),
             (lambda t: 2**(10 * t + 1), 19, 23),
             (lambda t: 2**(6 * t + 2), 21, 37)]
    for e, k, q in rules:
        check(all((power_mod(2, e(t) % (q - 1), q) + k) % q == 0
                  for t in range(1, 61)), '127: %d | 2^(2^...) + %d' % (q, k))
    # Not needed by the book: 5 | 2^(2^m) + 19 for every m >= 2 already.
    check(all((power_mod(2, 2**m, 5) + 19) % 5 == 0 for m in range(2, 61)),
          '127: 5 | 2^(2^m) + 19, m >= 2 (m <= 60)')
    check(2**(2 * 1 + 1) % 6 == 2 and 2**(4 * 1 + 1) % 10 == 2
          and 2**(6 + 2) % 28 == 4 and 2**(10 + 1) % 22 == 2
          and 2**(6 + 2) % 36 == 4, '127: 6k+2, 10k+2, 28k+4, 22k+2, 36k+4')

    # 128 (pp. 82-83).
    F = [2**(2**i) + 1 for i in range(6)]
    p = 6700417
    check(F[5] == 641 * p and is_prime(p) and p > F[4]
          and all(is_prime(x) for x in F[:5]) and gcd(p, 2**32 - 1) == 1,
          '128: F_5 = 641 p, F_0, ..., F_4 prime')
    M1 = (2**32 - 1) * 641
    k0 = crt(1, -1, M1, p)
    k = k0 if k0 > p else k0 + M1 * p
    cover = F[:5] + [641, p]
    ok = True
    for n in range(1, 3001):
        v = k * 2**n + 1
        ok &= any(v % q == 0 and v > q for q in cover)
    check(k > p and k % M1 == 1 and k % p == p - 1 and ok,
          '128: every k 2^n + 1 composite, n <= 3000')
    m5 = [n for n in range(1, 3001) if n % 64 == 32]
    check(all((k * 2**n + 1) % 641 == 0 for n in m5),
          '128: m = 5: 641 | k 2^n + 1 (case added)')
    refuted(any((k * 2**n + 1) % q == 0 for n in m5 for q in F[:5] + [p]),
            '128: printed cases m <= 4, m >= 6 cover n = 32(2t+1)')

    # 129 (pp. 83-84): theorem T with seven primes.
    kodd = k if k % 2 else k + M1 * p
    check(kodd % 2 == 1 and kodd > p, '129: odd k')
    seven = F[:5] + [641, p]
    six = F[:5] + [p]
    check(all(any((kodd * 2**l + 1) % q == 0 for q in seven)
              for l in range(1, 3001)), '129: seven primes cover l <= 3000')
    refuted(all(any((kodd * 2**l + 1) % q == 0 for q in six)
                for l in range(1, 3001)), '129: printed six primes')
    check(not any((kodd * 2**32 + 1) % q == 0 for q in six),
          '129: l = 32 is divisible by none of the six')
    Q = ZZ.prod(seven)
    phiQ = euler_phi(Q)
    check(all(power_mod(2, phiQ, q) == 1 for q in seven), '129: 2^phi(Q) = 1')
    check(all(any((kodd + 2**t) % q == 0 and kodd + 2**t > q for q in seven)
              for t in range(1, 3001)), '129: 2^n + k composite, n <= 3000')


def solutions_130_to_136():
    # 130 (p. 83): k = 2^m, m = 2^s h.
    ok = True
    for m in range(1, 65):
        s = ZZ(m).valuation(2)
        Fs = 2**(2**s) + 1
        for n in range(s + 1, 13):
            ok &= power_mod(2, m + 2**n, Fs) == Fs - 1
            ok &= 2**m * 2**(2**n) + 1 > Fs
    check(ok, '130: m <= 64, s < n <= 12')
    check(all(power_mod(2, m + 2**n, 3) == 2 for m in range(1, 64, 2)
              for n in range(1, 13)), '130: odd m, divisible by 3')

    # 131 (p. 83).
    least = []
    for k in range(1, 11):
        least.append(next(n for n in range(1, 7)
                          if not is_prime(k * 2**(2**n) + 1)))
    check(least == [5, 1, 2, 2, 1, 1, 3, 1, 2, 2], '131: least n for k <= 10')
    check(all(is_prime(2**(2**n) + 1) for n in range(1, 5))
          and (2**32 + 1) % 641 == 0 and 2 * 4 + 1 == 9 and 3 * 4 + 1 == 13
          and 3 * 16 + 1 == 49 and 4 * 4 + 1 == 17 and (4 * 16 + 1) % 5 == 0
          and (5 * 4 + 1) % 3 == 0 and (6 * 4 + 1) % 5 == 0
          and 7 * 4 + 1 == 29 and 7 * 16 + 1 == 113 and is_prime(113)
          and (7 * 256 + 1) % 11 == 0 and (8 * 4 + 1) % 3 == 0
          and 9 * 4 + 1 == 37 and (9 * 16 + 1) % 5 == 0
          and 10 * 4 + 1 == 41 and (10 * 16 + 1) % 7 == 0, '131: details')

    # 132 (p. 83).
    always = [k for k in range(1, 11)
              if all(not is_prime(k * 2**(2**n) + 1) for n in range(1, 6))]
    check(always == [2, 5, 8] and is_prime(6 * 16 + 1), '132: 2, 5, 8')
    check(all((k * power_mod(2, 2**n, 3) + 1) % 3 == 0
              for k in range(2, 300, 3) for n in range(1, 13)), '132: remark')

    # 133 (pp. 83-84).
    ok = True
    for n in range(1, 61):
        a1 = power_mod(2, 2**n, 7)
        a2 = power_mod(2, 2**(n + 1), 7)
        ok &= (a1 + a2 + 1) % 7 == 0
        ok &= (power_mod(2, 2**n, 3) + power_mod(2, 2**(n + 1), 3) + 1) % 3 == 0
    check(ok, '133: 3 and 7 divide, n <= 60')
    check((2**4 + 2**2 + 1) == 21 and (2**8 + 2**4 + 1) // 3 == 91,
          '133: n = 1 gives 7; n = 2 gives 91')

    # 134 (p. 84).
    check(all(((power_mod(2, 2 * (28 * k + 1), 29) + 1)**2 + 4) % 29 == 0
              for k in range(1, 101)) and (4 + 1)**2 + 4 == 29, '134')

    # 135 (pp. 84-85).
    check((2**32 + 1) % 641 == 0 and (4**16 + 1) % 641 == 0
          and (16**8 + 1) % 641 == 0, '135: 641')
    rule17 = {2: 2, 4: 1, 6: 3, 8: 2, 10: 3, 12: 3, 14: 3, 20: 3, 22: 3,
              24: 3, 26: 2, 28: 3, 30: 1, 32: 2}
    check(all((power_mod(r, 2**e, 17) + 1) % 17 == 0
              for r, e in rule17.items()), '135: the 17-list (mod 34 complete)')
    check(28 % 17 == 11 and 28**2 % 17 == 2 and power_mod(28, 8, 17) == 16,
          '135: 28^(2^3) = -1 mod 17')
    check((18**2 + 1) % 5 == 0 and (34**2 + 1) % 13 == 0, '135: 18, 34')
    check(50**2 + 1 == 2501 == 41 * 61 and (52**2 + 1) % 5 == 0
          and (68**2 + 1) % 5 == 0 and (86**2 + 1) % 13 == 0
          and power_mod(84, 64, 257) == 256, '135: 50, 52, 68, 84, 86')
    witness = {}
    for a in range(2, 101):
        if a % 2:
            witness[a] = (1, 2)
        elif a in (2, 4, 16):
            witness[a] = ({2: 5, 4: 4, 16: 3}[a], 641)
        elif a % 34 in rule17:
            witness[a] = (rule17[a % 34], 17)
        elif a in (18, 52, 68):
            witness[a] = (1, 5)
        elif a in (34, 86):
            witness[a] = (1, 13)
        elif a == 50:
            witness[a] = (1, 41)
        elif a == 84:
            witness[a] = (6, 257)
    check(sorted(witness) == list(range(2, 101)), '135: every a <= 100')
    check(all((a**(2**n) + 1) % d == 0 and a**(2**n) + 1 > d
              for a, (n, d) in witness.items()), '135: each witness')
    check(sorted(a for a, (n, d) in witness.items() if n > 5) == [84]
          and all(n <= 5 for a, (n, d) in witness.items()
                  if a not in (50, 52, 68, 84, 86)), '135: n <= 5 except 84')
    check(is_prime(84**2 + 1) and composite(84**4 + 1),
          '135: for 84 already n = 2 works (not needed by the book)')
    N = 5 * ZZ(2)**1947 + 1
    check(power_mod(2, ZZ(2)**1945, N) == N - 1, '135: 5*2^1947+1 | F_1945')
    a3 = next(b for b in range(3, 100) if power_mod(b, (N - 1) // 2, N) == N - 1)
    check(5 < ZZ(2)**1947 and power_mod(a3, (N - 1) // 2, N) == N - 1,
          '135: 5*2^1947+1 prime (Proth)')
    check(all(power_mod(2, ZZ(2)**1945, k * ZZ(2)**1947 + 1)
              != k * ZZ(2)**1947 for k in range(1, 5)),
          '135: k = 1, ..., 4 give no divisor (least prime divisor)')
    # Not in the book: F_23471 composite (W. Keller, 1984), so for
    # a = 2^(2^1945) the number a^(2^21526) + 1 = F_23471 is composite.
    N = 5 * ZZ(2)**23473 + 1
    check(power_mod(2, ZZ(2)**23471, N) == N - 1, '135: 5*2^23473+1 | F_23471')
    # a^(2^21526) = 2^(2^1945 * 2^21526); 1 < N < 2^23476 < F_23471.
    check(ZZ(2)**1945 * ZZ(2)**21526 == ZZ(2)**23471
          and 1 < N < ZZ(2)**23476 and 23476 < ZZ(2)**23471,
          '135: a = 2^(2^1945), a^(2^21526) + 1 = F_23471, proper divisor')

    # 136 (pp. 85-86).
    R = PolynomialRing(ZZ, 'k')
    k = R.gen()
    cases = [((7, 19), 1, 3 * (10 * k + 9), 5 * (6 * k + 5)),
             ((7, 13), 7, 3 * (10 * k + 9), 5 * (6 * k + 5)),
             ((11, 13), 11, 5 * (6 * k + 7), 3 * (10 * k + 11)),
             ((3, 11), 13, 3 * (10 * k + 9), 5 * (6 * k + 5)),
             ((3, 7), 17, 3 * (10 * k + 9), 5 * (6 * k + 5)),
             ((3, 5), 19, 3 * (10 * k + 9), 5 * (6 * k + 5)),
             ((5, 7), 23, 5 * (6 * k + 7), 3 * (10 * k + 11)),
             ((5, 31), 29, 5 * (6 * k + 13), 3 * (10 * k + 21))]
    for (u, w), r, nform, n2form in cases:
        n = u + w + 30 * k + r
        check(n == nform and n - 2 == n2form, '136: case 30k + %d' % r)
    refuted(11 + 13 + 30 * k + 11 - 2 == 3 * (30 * k + 11),
            '136: printed case 3, n - 2 = 3(30k + 11)')
    refuted(30 * k + 17 == 3 * (10 * k + 9),
            '136: printed case 5, p = 3(10k + 9)')
    refuted(5 + 7 + 30 * k + 23 - 2 == 3 * (10 * k + 21),
            '136: printed case 7, n - 2 = 3(10k + 21)')
    ok = True
    for (u, w), r, _, _ in cases:
        for q in prime_range(10**4):
            if q % 30 == r and q not in (u, w):
                n = u + w + q
                ok &= n % 2 == 1 and not is_prime(n) and not is_prime(n - 2)
                ok &= len({u, w, q}) == 3
    check(ok, '136: all eight cases for primes p < 10^4')


def solutions_137_to_141():
    # 137 (p. 86).
    check((3 - 1) % 2 == 0 and (5 - 2) % 2 == 1,
          '137: 2 = 3 - 1 does not divide f(3) - f(1) = 3')
    Rq = PolynomialRing(QQ, 'x')
    x = Rq.gen()
    for m in range(1, 16):
        pts = [(kk, nth_prime(kk)) for kk in range(1, m + 1)]
        f = Rq.lagrange_polynomial(pts)
        g_ok = all(prod(kk - j for j in range(1, m + 1) if j != kk)
                   == (-1)**(m - kk) * factorial(kk - 1) * factorial(m - kk)
                   for kk in range(1, m + 1))
        check(all(f(kk) == nth_prime(kk) for kk in range(1, m + 1))
              and f.degree() <= m - 1 and g_ok, '137: m = %d' % m)

    # 138 (p. 87): Browkin.
    for n in range(1, 8):
        R = PolynomialRing(ZZ, ['t%d' % i for i in range(1, n + 1)] + ['x'])
        ts, X = R.gens()[:-1], R.gens()[-1]
        f = 1 + sum((-1)**(n - j) * prod(X - i for i in range(1, n + 1)
                                             if i != j) * ts[j - 1]
                    for j in range(1, n + 1))
        check(all(f.subs({X: kk}) == 1 + factorial(kk - 1) * factorial(n - kk)
                  * ts[kk - 1] for kk in range(1, n + 1)),
              '138: f(k) = q_k, n = %d' % n)
    for n in range(1, 6):
        t, qs = [1], []
        for kk in range(1, n + 1):
            c = factorial(kk - 1) * factorial(n - kk)
            tk = next(s for s in range(1, 10**5) if is_prime(c * s + 1)
                      and (not qs or c * s + 1 > qs[-1]))
            t.append(tk)
            qs.append(c * tk + 1)
        Z = PolynomialRing(ZZ, 'x')
        X = Z.gen()
        f = 1 + sum((-1)**(n - j) * prod(X - i for i in range(1, n + 1)
                                             if i != j) * t[j]
                    for j in range(1, n + 1))
        f = Z(f)
        check([f(kk) for kk in range(1, n + 1)] == qs
              and all(is_prime(v) for v in qs) and qs == sorted(set(qs)),
              '138: construction, n = %d' % n)

    # 139 (p. 87).
    Z = PolynomialRing(ZZ, 'x')
    X = Z.gen()
    for m in range(1, 11):
        g = prod(X - nth_prime(kk) for kk in range(1, m + 1)) + 1
        f = g * X
        check(all(f(nth_prime(kk)) == nth_prime(kk) for kk in range(1, m + 1))
              and g.degree() == m and not f.is_irreducible(), '139: m = %d' % m)

    # 140 (p. 87).
    for d in range(1, 6):
        A = PolynomialRing(ZZ, ['a%d' % i for i in range(d + 1)] + ['x'])
        cs, X = A.gens()[:-1], A.gens()[-1]
        f = sum(cs[i] * X**i for i in range(d + 1))
        f1 = 1 + sum(cs[i] * cs[0]**(i - 1) * X**i for i in range(1, d + 1))
        check(f.subs({X: cs[0] * X}) == cs[0] * f1, '140: degree %d' % d)
    check(all(gcd(factorial(t)**2 + 1, factorial(t)) == 1
              and min(prime_divisors(factorial(t)**2 + 1)) > t
              for t in range(1, 13)), '140: x^2 + 1 at n!, n <= 12')

    # 141 (p. 88).
    F8 = ZZ(2)**256 + 1
    check(2**3 + 1 == 3**2 and is_prime(257) and 2**8 + 1 == 257, '141')
    check(power_mod(3, (F8 - 1) // 2, F8) != F8 - 1, '141: F_8 composite (Pepin)')
    check(is_prime(2**16 + 1) and 825753601 == 1575 * 2**19 + 1
          and power_mod(2, 2**16, 825753601) == 825753600,
          '141: 825753601 | F_16')


def main():
    solutions_76_to_83()
    solutions_84_to_90()
    solutions_91_to_99()
    solutions_100_to_103()
    solutions_104_to_112()
    solutions_113_to_124()
    solutions_125_to_129()
    solutions_130_to_136()
    solutions_137_to_141()
    print('ok primes: %d checks' % COUNT[0])


if __name__ == '__main__':
    main()
