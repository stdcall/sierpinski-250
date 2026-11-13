"""Exact checks of section VI: problems and solutions 202-250 (Sage).

Run: sage -python checks/sage/miscellany.py (plain asserts; do not use -O).
The last line of the output is "ok miscellany: N checks".

Book: W. Sierpinski, 250 problems in elementary number theory, Russian
translation (Moscow, Prosveshchenie, 1968).  Pages are the printed pages of
that edition: problems 202-250 on pp. 33-37, solutions 202-250 on
pp. 114-135.  Expected values are the book's, written below as literals read
off the printed text; our Typst source is not parsed.  Where the book is
wrong the printed reading is kept as a refuted check (`refuted`: the printed
reading must fail) next to the corrected one.

What is checked, by solution (page of the solution):

202-204 (114-115)  the identity of 202 in Z[x, y]; x^2 - 2y^2 mod 8 and
         mod 9 (complete residue systems: the whole proofs of 203 and of
         "72t + 33 is never x^2 - 2y^2"); the printed representations of 1,
         9, 17, 25.
205 (115)  last digit 6 or 8 and, in the remark, last two digits 28, over
         complete residue systems of the exponent; the even perfect numbers
         for the twelve Mersenne exponents p <= 127 (Lucas-Lehmer).
206 (115-116)  Anning's fractions and Browkin's two factorizations in Z[g]
         for k <= 40; the polynomials match the digit strings.
207 (116-117)  a_1 = 1, a_2 = 4, a_3 = 14; Schinzel's block lemma for
         g = 2, 4, 6, 8, 12, 14, 16, 18, n <= 400, and its analogue for odd
         g divisible by 5; the printed digit sums of 2^3, ..., 2^17.
208 (117-118)  the construction for 2 <= k <= 7 and all digits c; 2 is a
         primitive root mod 5^k (k <= 12); the remark: no power of 2 ends in
         111c (c even), every pair of third and second last digits occurs,
         every one- and two-digit prefix occurs.
209-211 (118-119)  the period of 5^n mod 10^4; the construction of 210 for
         all m < 1000; the period of the last digits of n^(n^n) for
         n <= 100 (printed period refuted, corrected one checked) and the
         lemmas of the proof.
213-215 (119-121)  3^(2k) as a sum of 3^k consecutive numbers (identity in
         Q[t]) and the printed examples; F_n - 2 composite, F_2, F_3, F_4
         not sums of two primes; floor(mu_2) = 5, floor(mu_3) = 56 exactly
         (real algebraic numbers), m_2 = 5 and m_3 = 33 (all n up to 10^4,
         beyond the bound of the proof); the CRT runs for m <= 8.
216-220 (121)  the four general terms in Q[a, b] for n <= 40 (219: the
         printed formula refuted, it is the general term of
         u_(n+2) = 3u_n + 2u_(n+1); the corrected one checked); 220 for
         0 < |a| <= 30.
221-224 (122-123)  all pairs <= 100 (13, the printed twelve refuted) and the
         construction against all pairs <= 1000; Fibonacci numbers: the
         printed list, squares and cubes <= 10^4, no perfect powers in
         (144, 10^13] (and none among u_13, ..., u_1000); Hoggatt's lemma for
         n <= 30 and the ten printed examples; Cassini for n <= 300 and the
         induction step in Z[x, y].
225-231 (123-124)  the identities of 225, 226, 227 in polynomial rings and
         their consequences for small parameters; 228 exhaustively for
         m <= 6 and the reduction step for m <= 12; 229 by exhaustion; 230
         for s <= 7; 231: cubes mod 9 and 6 = (17/21)^3 + (37/21)^3.
232 (125)  no natural x^3 + y^3 = 7 * 8^n for n <= 8; the remark: for every
         cube-free 3 <= n <= 50 the curve Y^2 = X^3 - 432 n^2 has trivial
         torsion, and rank 0 (L(E, 1) != 0, exact modular-symbol ratio)
         exactly for the nineteen printed n, while for the others an
         explicit rational solution of x^3 + y^3 = n is verified; the
         printed identity for 22.
233 (125-127)  no solution of (2^k - 1) 2^(nk) = u^k + v^k for
         2 <= k <= 8, n <= 6; the inequalities of the proof for odd k <= 41;
         the printed chain u^(k-2)(u-1) > (u-1)^(k-1) refuted at u = 1 (the
         corrected ">=" checked); the remark of Rotkiewicz (residues mod 4,
         n = 3, 5).
234 (127-128)  the six factorizations in Z[k] (case 2: printed
         (6k+1)(3k+1)(2k+1) refuted, corrected (6k+1)(3k+1)(4k+1) checked),
         coprimality, the small k excluded; 24 is the only n in (1, 10^4];
         the remark on sums of cubes.
235-238 (128-130)  235 a) by dynamic programming up to 400 (printed list of
         13 refuted, corrected list of 12), b) all printed equalities and no
         difference of perfect powers <= 10^8 equal to 6; 236: the exponent
         identities in Q[n] and two triangles for n <= 3; 237 for n <= 200,
         the Wilson primes 13, 563 (p <= 5000), Brocard's 5, 6, 8 (n <= 1000);
         238: identities in Q[n, x, y], no product of consecutive triangular
         numbers is a square (n <= 10^4), the printed examples.
239-242 (130-131)  exact digit counts; 5 * 2^1947 + 1 is prime (Proth),
         divides F_1945 and no smaller number k * 2^1947 + 1 does; the
         printed bound "< 376" refuted; 2^11213 - 1 is prime
         (Lucas-Lehmer); interval bounds for the logarithms; 720! ends in
         178 zeros.
243-245 (131-133)  x^phi(p^k) mod p^k only 0 and 1 (both) for p^k <= 500;
         no polynomial function mod 6, 10, 12, 15 with values 0 and 1 only
         and both (complete for these m); the continued fractions of sqrt(D)
         for m, n <= 6, the identities in Z[m, n] (printed 4(mn+1)m + n
         refuted), the remark for D <= 10^4; phi(n) = d(n) for n <= 30 and
         phi(n) > d(n) for 30 < n <= 10^5.
246-250 (133-135)  the telescoping product in Q(k) for s <= 25 and the
         construction; 247: the printed identities and representations of
         |k| <= 200, and the m + 8 shift; 248, 249 for p, m <= 1000; 250 a)
         for primes p <= 61; b), c), d) identities and residues (complete);
         d) the printed 36k + 15 refuted (51 = t_9 + t_3), the corrected
         36k + 23 for k < 300; e) x^2 + (x+1)^2 = y^4 only for x = 119,
         x <= 2 * 10^5.

What these checks do NOT establish.  Polynomial identities hold for all
values of their variables, and checks over complete residue systems
(203, 204, 205, 211, 231, 233 even k, 250 b-d) are complete for what they
state.  Everything else is a finite computation over the stated ranges; the
general statements rest on the book's proofs, which were read for every
problem.  Results quoted by the book from the literature (Schinzel's and
Rotkiewicz's theorems on digits, Selmer's tables, Ljunggren's theorem,
Watson's theorem behind the remark to 234, the four cubes conjecture, the
remark to 244, Polya-Szego for 245) are only illustrated.  Nothing here
compares our text with the printed book.
"""
from itertools import combinations, product
from math import gcd, isqrt

from sage.all import (
    AA, QQ, RIF, ZZ, EllipticCurve, PolynomialRing, RealIntervalField, crt,
    divisors,
    euler_phi, factor, factorial, fibonacci, is_prime, jacobi_symbol,
    nth_prime, prime_range,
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
    return pow(int(base), int(exponent), int(modulus))


def is_sq(n):
    return n >= 0 and isqrt(n)**2 == n


def kth_root(n, k):
    """(r, exact): r = floor(n^(1/k)) for n >= 0, exact iff r^k = n."""
    r, exact = ZZ(n).nth_root(k, truncate_mode=True)
    return int(r), bool(exact)


def is_kth_power(n, k):
    return n >= 0 and kth_root(n, k)[1]


def digit_sum(n):
    return sum(int(c) for c in str(n))


def tri(n):
    return n * (n + 1) // 2


def perfect_powers(limit):
    """All a^b <= limit with a, b > 1."""
    out = set()
    a = 2
    while a * a <= limit:
        v = a * a
        while v <= limit:
            out.add(v)
            v *= a
        a += 1
    return out


# ---------------------------------------------------------------------------
# 202-212
# ---------------------------------------------------------------------------

def solutions_202_to_206():
    R = PolynomialRing(ZZ, 'x, y')
    x, y = R.gens()
    # 202 (p. 114).
    check((3 * x + 4 * y)**2 - 2 * (2 * x + 3 * y)**2 == x**2 - 2 * y**2,
          '202: identity')

    # 203 (p. 114): odd values of x^2 - 2y^2 are +-1 mod 8.
    odd_vals = {(a * a - 2 * b * b) % 8 for a in range(8) for b in range(8)
                if (a * a - 2 * b * b) % 2}
    check(odd_vals == {1, 7}, '203: odd x^2 - 2y^2 = +-1 (mod 8)')
    check(all(a % 2 for a in range(8) for b in range(8)
              if (a * a - 2 * b * b) % 2), '203: x is odd')

    # 204 (pp. 114-115).
    check(all(((2 * n + 1)**2 - 2 * 2**2) % 8 == 1 for n in range(8)),
          '204: (2n+1)^2 - 2*2^2 = 1 (mod 8), n mod 8')
    check(3**2 - 2 * 2**2 == 1 and 9**2 - 2 * 6**2 == 9
          and 5**2 - 2 * 2**2 == 17 and 15**2 - 2 * 10**2 == 25,
          '204: 1, 9, 17, 25')
    check(33 == 8 * 4 + 1 and all((72 * t + 33) % 8 == 1 for t in range(8)),
          '204: 72t + 33 = 1 (mod 8)')
    check(all((72 * t + 33) % 9 == 6 for t in range(9)),
          '204: 72t + 33 = 6 (mod 9): divisible by 3, not by 9')
    check(all((a * a - 2 * b * b) % 9 != 6 for a in range(9)
              for b in range(9)), '204: x^2 - 2y^2 is never 6 (mod 9)')
    check(all((a % 3 == 0) == (b % 3 == 0) for a in range(3) for b in range(3)
              if (a * a - 2 * b * b) % 3 == 0),
          '204: 3 | x^2 - 2y^2 forces 3 | x iff 3 | y')

    # 205 (p. 115): last digits of 2^(p-1)(2^p - 1); depends on p mod 4
    # (mod 20 for two digits) once p >= 3, so these ranges are complete.
    for p in range(3, 3 + 4 * 5):
        if p % 2:
            v = 2**(p - 1) * (2**p - 1)
            check(v % 10 == (6 if p % 4 == 1 else 8), f'205: p = {p}')
    for p in range(3, 3 + 20 * 2, 4):
        check(2**(p - 1) * (2**p - 1) % 100 == 28,
              f'205: remark, ...28 for p = 3 (mod 4), p = {p}')
    mersenne = [2, 3, 5, 7, 13, 17, 19, 31, 61, 89, 107, 127]

    def lucas_lehmer(p):
        if p == 2:
            return True
        M, s = 2**p - 1, 4
        for _ in range(p - 2):
            s = (s * s - 2) % M
        return s == 0
    check([p for p in prime_range(2, 128) if lucas_lehmer(p)] == mersenne,
          '205: Mersenne exponents p <= 127')
    for p in mersenne:
        v = 2**(p - 1) * (2**p - 1)
        check(v % 10 in (6, 8) and (v % 10 != 8 or v // 10 % 10 == 2),
              f'205: perfect number for p = {p}')

    # 206 (pp. 115-116): Anning, Browkin.
    G = PolynomialRing(ZZ, 'g')
    g = G.gen()

    def from_digits(s):
        return sum(int(c) * g**i for i, c in enumerate(reversed(s)))

    def num(k):
        return (1 + g**2 + sum(g**j for j in range(4, 2 * k + 3))
                + g**(2 * k + 4) + g**(2 * k + 6))

    def den(k):
        return (1 + g + sum(g**j for j in range(4, 2 * k + 3))
                + g**(2 * k + 5) + g**(2 * k + 6))
    check(num(1) == 1 + g**2 + g**4 + g**6 + g**8
          and den(1) == 1 + g + g**4 + g**7 + g**8, '206: k = 1')
    for k in range(1, 41):
        ones = '1' * (2 * k - 1)
        check(num(k) == from_digits('1010' + ones + '0101')
              and den(k) == from_digits('1100' + ones + '0011'),
              f'206: digit strings, k = {k}')
        check(num(k) * den(1) == num(1) * den(k), f'206: Anning, k = {k}')
        geo = sum(g**j for j in range(2 * k + 3))
        check(num(k) == (1 - g + g**2 - g**3 + g**4) * geo
              and den(k) == (1 - g**2 + g**4) * geo, f'206: Browkin, k = {k}')
    check(QQ(101010101) / 110010011 == QQ(10101110101) / 11001110011
          == QQ(1010111110101) / 1100111110011, '206: decimal fractions')


def solutions_207_to_208():
    # 207 (pp. 116-117).
    a = [0]
    while len(a) < 6:
        b = 1
        while 2**b <= 10**a[-1]:
            b += 1
        a.append(b)
    check(a[1:4] == [1, 4, 14], '207: a_1 = 1, a_2 = 4, a_3 = 14')

    def blocks_ok(value, seq, k):
        s = str(value)[::-1]
        return all(any(j < len(s) and s[j] != '0'
                       for j in range(seq[i - 1], seq[i]))
                   for i in range(1, k + 1))
    for gg in (2, 4, 6, 8, 12, 14, 16, 18):
        for k in range(1, 5):
            check(all(blocks_ok(gg**n, a, k) for n in range(a[k], 401)),
                  f'207: g = {gg}, nonzero digit in each block, k = {k}')
    b = [0]
    while len(b) < 5:
        c = 1
        while 5**c <= 10**b[-1]:
            c += 1
        b.append(c)
    for gg in (5, 15, 25, 35, 45):
        for k in range(1, 4):
            check(all(blocks_ok(gg**n, b, k) for n in range(b[k], 301)),
                  f'207: Schinzel, odd g = {gg}, k = {k}')
    check([digit_sum(2**n) for n in (3, 4, 5, 9, 10, 16, 17)]
          == [8, 7, 5, 8, 7, 25, 14], '207: printed digit sums')

    # 208 (pp. 117-118).
    check(all(10**(k - 1) > 2 * 2**k for k in range(2, 80)),
          '208: 10^(k-1) > 2 * 2^k')
    for k in range(1, 13):
        check(pw(2, 4 * 5**(k - 1), 5**k) == 1
              and all(pw(2, 4 * 5**(k - 1) // q, 5**k) != 1
                      for q in ((2, 5) if k > 1 else (2,))),
              f'208: 2 is a primitive root mod 5^{k}')
    for k in range(2, 8):
        for c in range(10):
            t = -(-c * 10**(k - 1) // 2**k)
            u = t if t % 5 else t + 1
            l = 2**k * u
            check(c * 10**(k - 1) <= l < (c + 1) * 10**(k - 1)
                  and u % 5 != 0, f'208: l for k = {k}, c = {c}')
            n = next(m for m in range(k, k + 4 * 5**(k - 1) + 1)
                     if pw(2, m, 5**k) == l % 5**k)
            check(pw(2, n, 10**k) == l % 10**k
                  and (2**n // 10**(k - 1)) % 10 == c,
                  f'208: k-th last digit of 2^{n} is {c}')
    check(all(v % 16 for v in (1112, 1114, 1116, 1118)),
          '208: 16 does not divide 1112, 1114, 1116, 1118')
    check(not any(pw(2, n, 10**4) in (1112, 1114, 1116, 1118)
                  for n in range(4, 4 + 500)),
          '208: no 2^n ends in 111c (one full period mod 10^4)')
    check({pw(2, n, 1000) // 10 for n in range(3, 103)} == set(range(100)),
          '208: third and second last digits arbitrary (period 100)')
    prefixes = set()
    v = 1
    for n in range(1, 1001):
        v *= 2
        s = str(v)
        prefixes.add(s[:1])
        prefixes.add(s[:2])
    check(all(str(m) in prefixes for m in range(1, 100)),
          '208: every m < 100 begins some 2^n, n <= 1000')


def solutions_209_to_212():
    # 209 (p. 118).
    check(5**4 - 1 == 16 * 39, '209: 5^4 - 1 = 16 * 39')
    period = [625, 3125, 5625, 8125]
    check(all(pw(5, n, 10**4) == period[(n - 4) % 4] for n in range(4, 200)),
          '209: period 0625, 3125, 5625, 8125 from n = 4')
    check(all(5**n not in period for n in (1, 2, 3)), '209: not pure')

    # 210 (p. 118).
    for m in range(1, 1000):
        k = 1
        while not 4 * m < 10**(2 * k - 2):
            k += 1
        n = isqrt(10**(2 * k) * m) + 1
        check(10**(2 * k) * m < n * n < 10**(2 * k) * m + 10**(2 * k) - 1
              and str(n * n).startswith(str(m)), f'210: m = {m}')

    # 211 (pp. 118-119).
    digits = [pw(n, n**n, 10) for n in range(1, 101)]
    printed = [1, 6, 7, 6, 5, 6, 3, 4, 9, 0, 1, 6, 3, 6, 5, 6, 3, 4, 9, 0]
    corrected = [1, 6, 7, 6, 5, 6, 3, 6, 9, 0, 1, 6, 3, 6, 5, 6, 7, 6, 9, 0]
    refuted(digits[:20] == printed, '211: printed period')
    check(digits == corrected * 5, '211: corrected period, n <= 100 (pure)')
    check(all(digits[:l] * (20 // l) != corrected for l in (1, 2, 4, 5, 10)),
          '211: no shorter period')
    check(all((n**(n + 20) - n**n) % 4 == 0
              and ((n + 20)**(n + 20) - n**n) % 4 == 0 for n in range(1, 101)),
          '211: 4 | n^(n+20) - n^n and 4 | (n+20)^(n+20) - n^n')
    check(all((pw(m, e + 4 * j, 5) - pw(m, e, 5)) % 5 == 0 for m in range(5)
              for e in range(1, 9) for j in range(1, 5)),
          '211: 4 | a - b implies 5 | n^a - n^b')
    # 212 (p. 119): pigeonhole; nothing to compute.


# ---------------------------------------------------------------------------
# 213-224
# ---------------------------------------------------------------------------

def solutions_213_to_215():
    # 213 a) (pp. 119-120).
    T = PolynomialRing(QQ, 't')
    t = T.gen()
    n = (t - 1) / 2
    check(t * n + t * (t + 1) / 2 == t**2, '213: 3^k n + 3^k(3^k+1)/2 = 3^2k')
    for k in range(1, 11):
        n0 = (3**k - 1) // 2
        check(sum(range(n0 + 1, n0 + 3**k + 1)) == 3**(2 * k),
              f'213: k = {k}')
    check(2 + 3 + 4 == 3**2 and sum(range(5, 14)) == 3**4
          and len(range(5, 14)) == 9 and sum(range(14, 41)) == 3**6
          and len(range(14, 41)) == 27, '213: printed examples')
    # 213 b).
    for m in range(2, 13):
        X = 2**(2**(m - 1))
        F = 2**(2**m) + 1
        check(F - 2 == (X - 1) * (X + 1) and X - 1 >= 3, f'213 b): n = {m}')
    for m in (2, 3, 4):
        F = 2**(2**m) + 1
        check(not any(is_prime(F - p) for p in prime_range(2, F)),
              f'213 b): F_{m} is not a sum of two primes')
    check(5 == 2 + 3, '213 b): F_1 = 5 = 2 + 3 (why n > 1)')

    # 214 (p. 120).
    # mu_s as real algebraic numbers, enclosed in 200-bit intervals.
    mu2 = RealIntervalField(200)(1 / (AA(2).sqrt() - 1)**2)
    mu3 = RealIntervalField(200)(1 / (AA(2)**(QQ(1) / 3) - 1)**3)
    check(mu2.unique_floor() == 5 and mu3.unique_floor() == 56,
          '214: [mu_2] = 5, [mu_3] = 56')

    def has_power(m, s):
        """An s-th power strictly between m and 2m."""
        r = kth_root(2 * m - 1, s)[0]
        return r**s > m
    check(has_power(5, 2) and not has_power(4, 2), '214: 9 in (5, 10), 4..8')
    check(all(has_power(m, 2) for m in range(5, 10**4)), '214: m_2 = 5')
    check(not has_power(32, 3) and all(has_power(m, 3)
                                       for m in range(33, 10**4)),
          '214: m_3 = 33')

    # 215 (pp. 120-121).
    for m in range(1, 9):
        ps = [nth_prime(i) for i in range(1, m + 1)]
        x = int(crt([p - i + 1 for i, p in enumerate(ps, 1)],
                    [p * p for p in ps]))
        check(x > 0, f'215: x natural, m = {m}')
        for i, p in enumerate(ps, 1):
            v = x + i - 1
            check(v % p == 0 and v % (p * p) != 0
                  and not ZZ(v).is_perfect_power(), f'215: m = {m}, i = {i}')


def solutions_216_to_220():
    R = PolynomialRing(QQ, 'a, b')
    a, b = R.gens()

    def seq(u1, u2, rec, N=40):
        u = [None, u1, u2]
        for m in range(1, N - 1):
            u.append(rec(u[m], u[m + 1]))
        return u
    # 216.
    u = seq(1, 3, lambda p, q: 4 * q - 3 * p)
    check(all(u[m] == 3**(m - 1) for m in range(1, 40)), '216: u_n = 3^(n-1)')
    # 217.
    u = seq(a, b, lambda p, q: 2 * q - p)
    check(all(u[m] == (2 - m) * a + (m - 1) * b for m in range(1, 40)),
          '217: u_n = (2-n)a + (n-1)b')
    # 218.
    u = seq(a, b, lambda p, q: -(p + 2 * q))
    check(all(u[m] == (-1)**m * ((m - 2) * a + (m - 1) * b)
              for m in range(1, 40)), '218: u_n')
    check(all(u[m].subs(a=1, b=-1) == (-1)**(m + 1)
              and u[m].subs(a=1, b=-2) == (-1)**(m + 1) * m
              for m in range(1, 40)), '218: special cases')
    # 219: the printed formula belongs to u_(n+2) = 3u_n + 2u_(n+1).
    u = seq(a, b, lambda p, q: 2 * p + q)
    w = seq(a, b, lambda p, q: 3 * p + 2 * q)

    def corrected(m):
        return (QQ(2) / 3 * (QQ(2)**(m - 2) + (-1)**(m - 1)) * a
                + QQ(1) / 3 * (QQ(2)**(m - 1) + (-1)**m) * b)

    def printed(m):
        return (QQ(3) / 4 * (QQ(3)**(m - 2) + (-1)**(m - 1)) * a
                + QQ(1) / 4 * (QQ(3)**(m - 1) + (-1)**m) * b)
    check(all(u[m] == corrected(m) for m in range(1, 40)),
          '219: corrected u_n = 2/3[2^(n-2) + (-1)^(n-1)]a + ...')
    refuted(u[3] == printed(3), '219: printed formula at n = 3')
    check(printed(3) == 3 * a + 2 * b and u[3] == 2 * a + b,
          '219: printed gives 3a + 2b, u_3 = 2a + b')
    check(all(w[m] == printed(m) for m in range(1, 40)),
          '219: printed formula = general term of u_(n+2) = 3u_n + 2u_(n+1)')
    # 220.
    sols = [x for x in range(-30, 31) if x and QQ(x)**x == x]
    check(sols == [-1, 1], '220: a^a = a only for a = -1, 1')
    check(all(QQ(x)**int(x**m) == x for x in (-1, 1) for m in range(1, 20)),
          '220: a = +-1 satisfy a^(a^n) = a')


def solutions_221_to_224():
    # 221 (pp. 122-123).
    def pairs(limit):
        return {(x, y) for x in range(1, limit + 1)
                for y in range(x, limit + 1) if is_sq(x + y) and is_sq(x * y)}
    printed = {(2, 2), (5, 20), (8, 8), (10, 90), (18, 18), (20, 80), (9, 16),
               (32, 32), (50, 50), (72, 72), (2, 98), (36, 64)}
    found = pairs(100)
    refuted(found == printed, '221: printed list of twelve pairs')
    check(found == printed | {(98, 98)} and len(found) == 13,
          '221: corrected list (98, 98 added)')

    def construct(p, q):
        s = p * p + q * q
        c = max(d for d in divisors(s) if s % (d * d) == 0)
        k = s // (c * c)
        x, y = p * p * k, q * q * k
        assert x + y == (k * c)**2 and x * y == (p * q * k)**2
        return (min(x, y), max(x, y))
    built = {construct(p, q) for p in range(1, 33) for q in range(1, 33)}
    check({v for v in built if v[1] <= 1000} == pairs(1000),
          '221: the construction gives all pairs <= 1000')

    # 222 (p. 122).
    fib = [fibonacci(m) for m in range(0, 1001)]
    check([v for v in fib[1:] if v <= 10**4] == [
        1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610, 987, 1597,
        2584, 4181, 6765], '222: printed list')
    check([m for m in range(1, 21) if is_sq(fib[m])] == [1, 2, 12]
          and fib[12] == 12**2, '222: squares u_1, u_2, u_12 = 12^2')
    check([m for m in range(1, 21) if is_kth_power(fib[m], 3)]
          == [1, 2, 6] and fib[6] == 2**3, '222: cubes u_1, u_2, u_6 = 2^3')
    check(not any(ZZ(v).is_perfect_power() for v in fib[13:]
                  if v <= 10**13), '222: remark, none in (144, 10^13]')
    check(not any(ZZ(v).is_perfect_power() for v in fib[13:]),
          '222: no perfect power among u_13, ..., u_1000')

    # 223 (pp. 122-123).
    for m in range(3, 31):
        check(all(0 < k - fib[m] <= fib[m - 1]
                  for k in range(fib[m] + 1, fib[m + 1] + 1)),
              f'223: 0 < k - u_n <= u_(n-1), n = {m}')
    reps = {1: [1], 2: [3], 3: [1, 3], 4: [1, 4], 5: [3, 4], 6: [1, 5],
            7: [3, 5], 8: [4, 5], 9: [1, 6], 10: [3, 6]}
    check(all(sum(fib[i] for i in idx) == v and len(set(idx)) == len(idx)
              for v, idx in reps.items()), '223: printed examples')
    check(fib[3] == 2 and fib[4] == 3 and fib[5] == 5 and fib[6] == 8,
          '223: 2 = u_3, 3 = u_4, 5 = u_5, 8 = u_6')

    # 224 (pp. 123-124).
    check(all(fib[m]**2 == fib[m - 1] * fib[m + 1] + (-1)**(m - 1)
              for m in range(2, 300)), '224: Cassini, n < 300')
    S = PolynomialRing(ZZ, 'x, y')
    x, y = S.gens()   # x = u_n, y = u_(n+1), u_(n-1) = y - x
    check(y**2 - x * (x + y) == y * (y - x) - x**2
          == -(x**2 - (y - x) * y), '224: induction step')
    check(1**2 == 1 * 2 + (-1), '224: n = 2')


# ---------------------------------------------------------------------------
# 225-234
# ---------------------------------------------------------------------------

def solutions_225_to_231():
    T = PolynomialRing(ZZ, 't')
    t = T.gen()
    # 225 (p. 123).
    check(6 * t == (t + 1)**3 + (t - 1)**3 + (-t)**3 + (-t)**3,
          '225: 6t as four cubes')
    check(all((r**3 - r) % 6 == 0 for r in range(6)), '225: 6 | r^3 - r')
    for N in range(-60, 61):
        r = N % 6
        reps = set()
        for m in range(1, 6):
            c = 6 * m + r
            tt = (N - c**3) // 6
            assert 6 * tt == N - c**3
            rep = (c, tt + 1, tt - 1, -tt, -tt)
            check(sum(v**3 for v in rep) == N, f'225: N = {N}, n = {m}')
            reps.add(rep)
        check(len(reps) == 5, f'225: five different representations of {N}')
    # 226 (p. 123).
    check((4 + 24 * t**3)**3 + (4 - 24 * t**3)**3 + (-24 * t**2)**3
          + (-5)**3 == 3, '226: identity')
    check(all(4 - 24 * m**3 not in (0, 1) for m in range(1, 100)),
          '226: no cube of 0 or 1 for n >= 1')
    # 227 (p. 123).
    check((t - 8)**2 + (t - 1)**2 + (t + 1)**2 + (t + 8)**2
          == (t - 7)**2 + (t - 4)**2 + (t + 4)**2 + (t + 7)**2, '227: squares')
    check((t - 8)**3 + (t - 1)**3 + (t + 1)**3 + (t + 8)**3
          == (t - 7)**3 + (t - 4)**3 + (t + 4)**3 + (t + 7)**3, '227: cubes')
    check(all(min(m - 8, m - 7) >= 1 and len({m - 8, m - 1, m + 1, m + 8,
              m - 7, m - 4, m + 4, m + 7}) == 8 for m in range(9, 100)),
          '227: eight distinct naturals for t > 8')

    # 228 (pp. 123-124).
    for m in range(1, 7):
        N = 4**m * 7
        small = []
        r = isqrt(N)
        for a in range(r + 1):
            for b in range(a, r + 1):
                for c in range(b, r + 1):
                    d2 = N - a * a - b * b - c * c
                    if d2 < c * c:
                        break
                    if is_sq(d2):
                        small.append(a)
        check(small and min(small) >= 2**(m - 1),
              f'228: 4^{m} * 7, all four squares >= 2^(m-1)')
    for m in range(2, 13):
        for k in range(0, m - 1):
            for tt in range(1, 40):
                v = 4**m * 7 - (2**k * (2 * tt - 1))**2
                check(v % 4**k == 0 and (v // 4**k) % 8 == 7,
                      f'228: reduction, m = {m}, k = {k}, t = {tt}')
    three = {a * a + b * b + c * c for a in range(46) for b in range(46)
             for c in range(46)}

    def strip4(v):
        while v % 4 == 0:
            v //= 4
        return v
    check(all((v in three) == (strip4(v) % 8 != 7) for v in range(1, 2001)),
          '228: 4^k(8v+7) are exactly the non-sums of three squares <= 2000')
    X = T.gen()
    check(3 * X**2 + (2 * X)**2 == 7 * X**2, '228: remark, X = 2^m')

    # 229 (p. 124).
    cubes = sorted({a**3 + b**3 for a in range(1, 6) for b in range(a, 6)})
    check([v for v in cubes if v > 2][:6] == [9, 16, 28, 35, 54, 65],
          '229: six least sums of two cubes > 2')
    twosq = {a * a + b * b for a in range(1, 10) for b in range(1, 10)}
    check([v for v in (9, 16, 28, 35, 54, 65) if v in twosq] == [65]
          and 65 == 1 + 8**2, '229: only 65 is a sum of two squares')
    check(1 + X**6 == 1 + (X**3)**2 == 1 + (X**2)**3, '229: 1 + 2^(6k)')

    # 230 (p. 124).
    for s in range(1, 8):
        for e in (int(factorial(s)), int(lcm_range(s))):
            n = 1 + 2**e
            check(n > 2 and all(e % k == 0 and n == 1 + (2**(e // k))**k
                                for k in range(1, s + 1)), f'230: s = {s}')

    # 231 (p. 124).
    check({a**3 % 9 for a in range(9)} == {0, 1, 8}, '231: cubes mod 9')
    check({(a**3 + b**3) % 9 for a in range(9) for b in range(9)}
          == {0, 1, 2, 7, 8}, '231: sums of two cubes mod 9')
    check(all(6 * 8**m % 9 == (6 if m % 2 == 0 else 3) for m in range(60)),
          '231: 6 * 8^n = 6 or 3 (mod 9)')
    check((QQ(17) / 21)**3 + (QQ(37) / 21)**3 == 6,
          '231: 6 = (17/21)^3 + (37/21)^3')
    check(all((QQ(17 * 2**m) / 21)**3 + (QQ(37 * 2**m) / 21)**3 == 6 * 8**m
              for m in range(20)), '231: 6 * 8^n')


def lcm_range(s):
    r = 1
    for k in range(1, s + 1):
        r = r * k // gcd(r, k)
    return r


def two_power_reps(N, k):
    """All u <= v, u, v >= 1, with u^k + v^k = N."""
    out = []
    u = 1
    while 2 * u**k <= N:
        if is_kth_power(N - u**k, k):
            out.append((u, kth_root(N - u**k, k)[0]))
        u += 1
    return out


def solution_232():
    # 232 (p. 125).
    for m in range(0, 9):
        check(7 * 8**m == (2**(m + 1))**3 - (2**m)**3
              and not two_power_reps(7 * 8**m, 3), f'232: 7 * 8^{m}')
    S = PolynomialRing(ZZ, 'x, y')
    x, y = S.gens()
    check((2 * x - y)**2 + 3 * y**2 == (2 * y - x)**2 + 3 * x**2
          == 4 * (x**2 - x * y + y**2), '232: (2x-y)^2 + 3y^2 = 28')
    sev = [(a, b) for a in range(1, 10) for b in range(1, 10)
           if a * a - a * b + b * b == 7]
    check(sev and all(a <= 3 and b <= 3 and a**3 + b**3 <= 54
                      for a, b in sev), '232: x^2 - xy + y^2 = 7')
    check([(a, b) for a in range(1, 10) for b in range(1, 10)
           if a * a - a * b + b * b == 1] == [(1, 1)],
          '232: = 1 only for x = y = 1')
    # Remark: cube-free n <= 50 that are not sums of two rational cubes.
    printed = [3, 4, 5, 10, 11, 14, 18, 21, 23, 25, 29, 36, 38, 39, 41, 44,
               45, 46, 47]
    cubefree = [n for n in range(3, 51) if n % 8 and n % 27]
    rank0 = []
    for n in cubefree:
        E = EllipticCurve([0, 0, 0, 0, -432 * n**2])
        check(E.torsion_order() == 1, f'232: torsion trivial, n = {n}')
        if E.lseries().L_ratio() != 0:
            rank0.append(n)
            continue
        P = E.gens(proof=False)[0]
        X, Y = P[0], P[1]
        u, v = (36 * n + Y) / (6 * X), (36 * n - Y) / (6 * X)
        check(u**3 + v**3 == n and u * v != 0,
              f'232: {n} is a sum of two rational cubes')
    check(rank0 == printed, '232: remark, the nineteen printed n')
    check(17299**3 + 25469**3 == 22 * 9954**3,
          '232: 22 = (17299/9954)^3 + (25469/9954)^3')


def solution_233():
    # 233 (pp. 125-127).
    for k in range(2, 9):
        for m in range(0, 7):
            N = (2**k - 1) * 2**(m * k)
            check(N == (2**(m + 1))**k - (2**m)**k
                  and not two_power_reps(N, k),
                  f'233: not u^k + v^k, k = {k}, n = {m}')
    check(all(2 < 2**k - 1 < 2**k + 1 for k in range(2, 60)), '233: n = 0')
    S = PolynomialRing(ZZ, 'u, v')
    u, v = S.gens()
    for k in range(5, 42, 2):
        q = sum((-1)**i * u**(k - 1 - i) * v**i for i in range(k))
        check(q * (u + v) == u**k + v**k, f'233: quotient, k = {k}')
        check(3**(k - 1) >= 2**k and 2**k < 3**(k - 1),
              f'233: v^(k-1) < 2^k gives v < 3, k = {k}')
        check((3**k + 1) // 4 > 2**k - 1 and (3**k + 1) % 4 == 0,
              f'233: (3^k + 1)/4 > 2^k - 1, k = {k}')
        for uu in range(1, 40, 2):
            for vv in range(1, uu + 1, 2):
                qq = (uu**k + vv**k) // (uu + vv)
                assert qq * (uu + vv) == uu**k + vv**k
                check(qq % 2 == 1 and qq >= vv**(k - 1),
                      f'233: odd quotient >= v^(k-1), k = {k}')
            lhs = QQ(uu**k + 1) / (uu + 1)
            check(lhs > uu**(k - 2) * (uu - 1) >= (uu - 1)**(k - 1),
                  f'233: corrected chain, u = {uu}, k = {k}')
        refuted(1**(k - 2) * (1 - 1) > (1 - 1)**(k - 1),
                f'233: printed u^(k-2)(u-1) > (u-1)^(k-1) at u = 1, k = {k}')
    check((3**3 + 1) // 4 == 2**3 - 1, '233: k = 3 fails: (3^3+1)/4 = 2^3 - 1')
    check({(a**4 + b**4) % 4 for a in (1, 3) for b in (1, 3)} == {2},
          '233: even k, u, v odd: u^k + v^k = 2 (mod 4)')
    # Remark of Rotkiewicz.
    check({(a * a - b * b) % 4 for a in range(4) for b in range(4)}
          == {0, 1, 3}, '233: remark, differences of squares not 2 (mod 4)')
    for n in (3, 5):
        for k in range(0, 4):
            N = (2**n + 1) * 2**(n * k)
            check(N == 2**((k + 1) * n) + (2**k)**n, f'233: remark identity')
            xs = 1
            while xs**n - (xs - 1)**n <= N:
                xs += 1
            check(not any(N == a**n - b**n for a in range(2, xs + 1)
                          for b in range(1, a)),
                  f'233: remark, not x^n - y^n, n = {n}, k = {k}')
    check(all(3**(n - 1) >= 2**n + 1 for n in range(3, 60)),
          '233: remark, 3^(n-1) >= 2^n + 1 for n >= 3')
    check(all((2**n + 1) % (2**n - 1) for n in range(3, 60)),
          '233: remark, 2^n - 1 does not divide 2^n + 1')


def solution_234():
    # 234 (pp. 127-128).
    Q = PolynomialRing(QQ, 'n')
    n = Q.gen()
    S = n * (n + 1) * (2 * n + 1) / 6
    check(S - S(n - 1) == n**2 and S(0) == 0, '234: 1^2 + ... + n^2')
    K = PolynomialRing(QQ, 'k')
    k = K.gen()
    cases = {
        0: k * (6 * k + 1) * (12 * k + 1),
        1: (6 * k + 1) * (3 * k + 1) * (4 * k + 1),
        2: (3 * k + 1) * (2 * k + 1) * (12 * k + 5),
        3: (2 * k + 1) * (3 * k + 2) * (12 * k + 7),
        4: (3 * k + 2) * (6 * k + 5) * (4 * k + 3),
        5: (6 * k + 5) * (k + 1) * (12 * k + 11),
    }
    for r, prod in cases.items():
        check(S(6 * k + r) == prod, f'234: case n = 6k + {r}')
    refuted(S(6 * k + 1) == (6 * k + 1) * (3 * k + 1) * (2 * k + 1),
            '234: printed case 2 factorization')
    factors = {
        0: [k, 6 * k + 1, 12 * k + 1], 1: [6 * k + 1, 3 * k + 1, 4 * k + 1],
        2: [3 * k + 1, 2 * k + 1, 12 * k + 5],
        3: [2 * k + 1, 3 * k + 2, 12 * k + 7],
        4: [3 * k + 2, 6 * k + 5, 4 * k + 3],
        5: [6 * k + 5, k + 1, 12 * k + 11]}
    for r, fs in factors.items():
        check(all(gcd(int(f(j)), int(h(j))) == 1
                  for f, h in combinations(fs, 2) for j in range(0, 2000)),
              f'234: pairwise coprime, r = {r}')
    check(not is_sq(7) and is_sq(4 * 6 + 1) and is_sq(12 * 4 + 1)
          and S(24) == 70**2, '234: case 1, k = 4, 70^2')
    check([j for j in range(1, 5) if is_sq(6 * j + 1)] == [4],
          '234: case 2, least k with 6k + 1 square is 4')
    check([j for j in range(1, 5) if is_sq(4 * j + 1)] == [2],
          '234: case 2, the factor 4k + 1 alone gives only k >= 2')
    check(not is_sq(5) and not any(is_sq(3 * j + 1) and is_sq(2 * j + 1)
                                   for j in range(1, 4)), '234: case 3')
    check(not any(is_sq(3 * j + 2) for j in range(4)), '234: cases 4, 5')
    check(not any(is_sq(6 * j + 5) for j in range(4)), '234: case 6')
    check([m for m in range(2, 10**4 + 1) if is_sq(int(S(m)))] == [24],
          '234: n = 24 only, 1 < n <= 10^4')
    C = n**2 * (n + 1)**2 / 4
    check(C - C(n - 1) == n**3 and C(0) == 0, '234: remark, sum of cubes')
    check(not any(is_kth_power((m * (m + 1) // 2)**2, 3)
                  for m in range(2, 10**4 + 1)),
          '234: remark, not a cube for 1 < n <= 10^4')


# ---------------------------------------------------------------------------
# 235-242
# ---------------------------------------------------------------------------

def solutions_235_to_238():
    # 235 a) (pp. 128-129).
    N = 400
    powers = sorted(perfect_powers(N))
    check(powers[:8] == [4, 8, 9, 16, 25, 27, 32, 36], '235: ordered powers')
    reach = [False] * (N + 1)
    reach[0] = True
    for v in range(1, N + 1):
        reach[v] = any(reach[v - p] for p in powers if p <= v)
    excluded = [v for v in range(1, N + 1) if not reach[v]]
    printed = [1, 2, 3, 5, 6, 7, 10, 11, 13, 14, 15, 19, 23]
    corrected = [1, 2, 3, 5, 6, 7, 10, 11, 14, 15, 19, 23]
    refuted(excluded == printed, '235 a): printed list of 13 exceptions')
    check(excluded == corrected and 13 == 3**2 + 2**2,
          '235 a): corrected list of 12 (13 = 3^2 + 2^2)')
    T = PolynomialRing(ZZ, 'k')
    k = T.gen()
    check(4 * k + 1 == 3**2 + 4 * (k - 2) and 4 * k + 2 == 2 * 3**2
          + 4 * (k - 4) and 4 * k + 3 == 3**3 + 4 * (k - 6),
          '235 a): the three cases')
    # 235 b).
    check(3**2 - 2**3 == 1 and 3**3 - 5**2 == 2 and 2**7 - 5**3 == 3
          and 5**3 - 11**2 == 4 == 2**3 - 2**2 and 3**2 - 2**2 == 5
          and 2**7 - 11**2 == 7 and 2**4 - 2**3 == 8 and 5**2 - 4**2 == 9
          and 13**3 - 3**7 == 10, '235 b): printed equalities')
    big = perfect_powers(10**8)
    check(not any(p + 6 in big for p in big),
          '235: remark, 6 is not a difference of powers <= 10^8')

    # 236 (p. 129).
    Q = PolynomialRing(QQ, 'n')
    n = Q.gen()
    M = (2 * (4 * n**2 - 1), 4 * n * (2 * n + 1) * (n - 1),
         4 * n**2 * (2 * n - 1))
    Xe = (2 * n, (2 * n + 1) * (n - 1), n * (2 * n - 1))
    Ye = (2 * n + 1, 2 * n**2 - 1, 2 * n**2)
    Ze = (2 * n - 1, 2 * n * (n - 1), 2 * n**2 - 2 * n + 1)
    check(all(4 * n * Xe[i] == M[i] + (2 if i == 0 else 0) for i in range(3)),
          '236: [X^(2n)]^2 = a^2 M')
    check(all(2 * (2 * n - 1) * Ye[i] == M[i] + (2 if i == 1 else 0)
              for i in range(3)), '236: [Y^(2n-1)]^2 = b^2 M')
    check(all(2 * (2 * n + 1) * Ze[i] == M[i] + (2 if i == 2 else 0)
              for i in range(3)), '236: [Z^(2n+1)]^2 = c^2 M')
    for (aa, bb, cc) in ((3, 4, 5), (5, 12, 13)):
        for m in range(1, 4):
            X = (aa**(2 * m) * bb**((2 * m + 1) * (m - 1))
                 * cc**(m * (2 * m - 1)))
            Y = aa**(2 * m + 1) * bb**(2 * m * m - 1) * cc**(2 * m * m)
            Z = (aa**(2 * m - 1) * bb**(2 * m * (m - 1))
                 * cc**(2 * m * m - 2 * m + 1))
            check((X**(2 * m))**2 + (Y**(2 * m - 1))**2 == (Z**(2 * m + 1))**2,
                  f'236: triangle {aa}, {bb}, {cc}, n = {m}')

    # 237 (pp. 129-130).
    check(factorial(4) + 1 == 5**2 and all(factorial(m - 1) + 1 != m * m
                                           for m in (2, 3, 4)), '237: n = 5')
    check(all(m * m > 6 * m - 4 for m in range(6, 300)), '237: n^2 > 6n - 4')
    check(all(factorial(m - 1) + 1 > 2 * (m - 1) * (m - 2) > m * m
              for m in range(6, 200)), '237: the chain of inequalities')
    wilson = []
    for p in prime_range(7, 5001):
        f, mod = 1, p * p
        for j in range(2, p):
            f = f * j % mod
        if (f + 1) % mod == 0:
            wilson.append(p)
    check(wilson == [13, 563], '237: remark, n^2 | (n-1)! + 1: 13, 563')
    composite_ok = []
    for m in range(6, 1001):
        if not is_prime(m):
            f = 1
            for j in range(2, m):
                f = f * j % m
            if (f + 1) % m == 0:
                composite_ok.append(m)
    check(composite_ok == [], '237: remark, n | (n-1)! + 1 forces n prime')
    brocard = []
    f = 1
    for m in range(2, 1001):
        f *= m - 1
        if is_sq(f + 1):
            brocard.append((m, isqrt(f + 1)))
    check(brocard == [(5, 5), (6, 11), (8, 71)], '237: remark, Brocard')

    # 238 (p. 130).
    check(4 * (n - 1) * n / 2 * n * (n + 1) / 2 == (n**2 - 1) * n**2,
          '238: 4 t_(n-1) t_n = (n^2 - 1) n^2')
    check(not any(is_sq(tri(m - 1) * tri(m)) for m in range(2, 10**4)),
          '238: t_(n-1) t_n is never a square, n < 10^4')
    P = PolynomialRing(QQ, 'n, x, y')
    nn, x, y = P.gens()
    check(((2 * nn + 1) * x + 2 * nn * (nn + 1) * y)**2
          - nn * (nn + 1) * (2 * x + (2 * nn + 1) * y)**2
          == x**2 - nn * (nn + 1) * y**2, '238: Pell step')
    check((2 * nn + 1)**2 - nn * (nn + 1) * 4 == 1, '238: x = 2n + 1, y = 2')
    tn = nn * (nn + 1) / 2
    m = 2 * tn * y**2
    check(tn * (m * (m + 1) / 2) == (tn * y)**2 * (nn * (nn + 1) * y**2 + 1),
          '238: t_n t_(2 t_n y^2) = (t_n y)^2 x^2')
    check(tri(2) * tri(24) == 30**2 and tri(2) * tri(2400) == (3 * 20 * 49)**2
          and 5**2 - 6 * 2**2 == 1 and 49**2 - 6 * 20**2 == 1
          and 2 * 3 * 2**2 == 24 and 2 * 3 * 20**2 == 2400,
          '238: printed examples for n = 2')


def solutions_239_to_242():
    # 239 (p. 130).
    check(2**10 > 10**3 and 2**1945 == 2**5 * (2**10)**194
          and 2**5 * (2**10)**194 > 10 * 10**(3 * 194) and 3 * 194 == 582,
          '239: 2^1945 > 10^583')
    p = 5 * 2**1947 + 1
    check(len(str(p)) == len(str(10 * 2**1946)) == 587, '239: 587 digits')
    check(len(str(2**1946)) == 586, '239: 2^1946 has 586 digits')
    lg = RIF(1946) * RIF(2).log10()
    check(lg > QQ(5858) / 10 and lg < QQ(5859) / 10,
          '239: 1946 log_10 2 = 585.8...')
    a = next(c for c in range(3, 100) if jacobi_symbol(c, p) == -1)
    check(pw(a, (p - 1) // 2, p) == p - 1, '239: Proth, 5 * 2^1947 + 1 prime')

    def divides_fermat(q, m=1945):
        r = 2 % q
        for _ in range(m):
            r = r * r % q
        return r == q - 1
    check(divides_fermat(p), '239: 5 * 2^1947 + 1 divides F_1945')
    check(not any(divides_fermat(c * 2**1947 + 1) for c in (1, 2, 3, 4)),
          '239: no smaller number k * 2^1947 + 1 divides F_1945')

    # 240 (pp. 130-131).
    lg = RIF(11213) * RIF(2).log10()
    check(10**3375 < 2**11213 < 10**3376 and lg > 3375 and lg < 3376,
          '240: 3375 < 11213 log_10 2 < 3376')
    refuted(lg < 376, '240: printed "< 376"')
    check(lg > QQ(3375449) / 1000 and lg < QQ(337545) / 100,
          '240: 11213 log_10 2 = 3375.449...')
    check(len(str(2**11213 - 1)) == 3376, '240: 3376 digits')
    M, s = 2**11213 - 1, 4
    for _ in range(11213 - 2):
        s = (s * s - 2) % M
    check(s == 0, '240: 2^11213 - 1 is prime (Lucas-Lehmer)')

    # 241 (pp. 131-132).
    check(2**11212 * (2**11213 - 1) == 2**22425 - 2**11212, '241: identity')
    lg = RIF(22425) * RIF(2).log10()
    check(lg > QQ(6750597) / 1000 and lg < QQ(6750598) / 1000,
          '241: 22425 log_10 2 = 6750.597...')
    check(3 * 10**6750 < 2**22425 < 10**6751 and 2**44850 > 10 * 10**13500,
          '241: 10^0.597... > 10^(1/2) > 3')
    check(len(str(2**22425 - 2**11212)) == len(str(2**22425)) == 6751
          and len(str(2**11212)) < 6751, '241: 6751 digits')

    # 242 (p. 131).
    f720 = ZZ(factorial(720))
    check(factorial(3) == 6 and factorial(6) == 720
          and f720 > factorial(99) * 100**621 > 10**1242
          and len(range(100, 721)) == 621, '242: 720! > 99! * 100^621')
    check(len(str(f720)) > 1000, '242: more than a thousand digits')
    check([720 // 5**j for j in range(1, 5)] == [144, 28, 5, 1]
          and 144 + 28 + 5 + 1 == 178 and 720 // 2 == 360, '242: 178')
    check(f720.valuation(5) == 178 and f720.valuation(2) > 178
          and len(str(f720)) - len(str(f720).rstrip('0')) == 178,
          '242: 720! ends in 178 zeros')


# ---------------------------------------------------------------------------
# 243-250
# ---------------------------------------------------------------------------

def cf_period(D):
    a0 = isqrt(D)
    m, d, a = 0, 1, a0
    out = []
    while True:
        m = d * a - m
        d = (D - m * m) // d
        a = (a0 + m) // d
        out.append(a)
        if a == 2 * a0:
            return a0, out


def solutions_243_to_245():
    # 243 (pp. 131-133).
    for q in range(2, 501):
        f = factor(q)
        if len(f) != 1:
            continue
        p, kk = f[0]
        e = int(euler_phi(q))
        vals = {pw(x, e, q) for x in range(q)}
        check(vals == {0, 1}, f'243: x^phi({q}) mod {q}')
    check(all(2**(kk - 1) >= kk for kk in range(1, 80)), '243: p^(k-1) >= k')

    def images(q):
        """Value sets of all polynomial functions Z/q -> Z/q, q prime or 4.

        Mod a prime every function is a polynomial (interpolation); mod 4
        degree <= 3 suffices, since 4 | x(x-1)(x-2)(x-3)."""
        if is_prime(q):
            return {frozenset(v) for v in product(range(q), repeat=q)}
        return {frozenset(sum(c * x**i for i, c in enumerate(cs)) % q
                          for x in range(q))
                for cs in product(range(q), repeat=4)}
    for m, (p1, p2) in ((6, (2, 3)), (10, (2, 5)), (12, (4, 3)),
                        (15, (3, 5))):
        lift = {(r1, r2): int(crt([r1, r2], [p1, p2]))
                for r1 in range(p1) for r2 in range(p2)}
        # By the Chinese remainder theorem x mod m runs over all pairs, so
        # the values of f mod m are the lifts of all pairs of values.
        bad = [(s1, s2) for s1 in images(p1) for s2 in images(p2)
               if {lift[r1, r2] for r1 in s1 for r2 in s2} == {0, 1}]
        check(bad == [], f'243: no polynomial function mod {m} with values '
              'exactly 0 and 1')

    # 244 (pp. 132-134).
    R = PolynomialRing(ZZ, 'm, n')
    m, n = R.gens()
    D = ((4 * m**2 + 1) * n + m)**2 + 4 * m * n + 1
    a0 = (4 * m**2 + 1) * n + m
    check(a0 == (4 * m * n + 1) * m + n, '244: a_0 = (4mn + 1)m + n')
    refuted(a0.subs(m=1, n=1) == (4 * (m * n + 1) * m + n).subs(m=1, n=1),
            '244: printed a_0 = 4(mn + 1)m + n (m = n = 1)')
    check(a0.subs(m=1, n=1) == 6, '244: a_0 = 6 for m = n = 1')
    check(D - a0**2 == 4 * m * n + 1, '244: D - a_0^2 = 4mn + 1')
    check((a0 + 1)**2 - D == 2 * a0 - 4 * m * n, '244: D < (a_0 + 1)^2')
    check(D == ((4 * m * n + 1) * m - n)**2 + (4 * m * n + 1)**2,
          '244: D = [(4mn+1)m - n]^2 + (4mn+1)^2')
    check(2 * a0 - 2 * m * (4 * m * n + 1) == 2 * n
          and a0 - 2 * m * (4 * m * n + 1) == -((4 * m * n + 1) * m - n),
          '244: x_1 - a_1')
    def Dval(mm, nn):
        return ((4 * mm * mm + 1) * nn + mm)**2 + 4 * mm * nn + 1
    check(all(Dval(mm, nn) == D.subs(m=mm, n=nn) for mm in range(1, 5)
              for nn in range(1, 5)), '244: D as a function')
    for mm in range(1, 7):
        for nn in range(1, 7):
            aa, per = cf_period(Dval(mm, nn))
            check(aa == (4 * mm * mm + 1) * nn + mm
                  and per == [2 * mm, 2 * mm, 2 * aa],
                  f'244: period 2m, 2m, 2a_0 for m = {mm}, n = {nn}')
    period3 = {Dval(mm, nn) for mm in range(1, 40) for nn in range(1, 400)
               if Dval(mm, nn) <= 10**4}
    three = {DD for DD in range(2, 10**4 + 1)
             if not is_sq(DD) and len(cf_period(DD)[1]) == 3}
    check(three == period3, '244: remark, all D <= 10^4 with period 3')

    # 245 (p. 133).
    N = 10**5
    phi = list(range(N + 1))
    for p in range(2, N + 1):
        if phi[p] == p:
            for j in range(p, N + 1, p):
                phi[j] -= phi[j] // p
    d = [0] * (N + 1)
    for i in range(1, N + 1):
        for j in range(i, N + 1, i):
            d[j] += 1
    check([v for v in range(1, 31) if phi[v] == d[v]] == [1, 3, 8, 10, 18,
                                                          24, 30],
          '245: n = 1, 3, 8, 10, 18, 24, 30')
    check([phi[v] for v in (1, 3, 8, 10, 18, 24, 30)] == [1, 2, 4, 4, 6, 8, 8],
          '245: printed values')
    check(all(phi[v] > d[v] for v in range(31, N + 1)),
          '245: remark, phi(n) > d(n) for 30 < n <= 10^5')
    check(all(phi[v] == euler_phi(v) for v in (1, 360, 9973, 65536, 99999)),
          '245: sieve agrees with euler_phi')


def solutions_246_to_250():
    # 246 (pp. 133-134).
    K = PolynomialRing(QQ, 'k').fraction_field()
    k = K.gen()
    for s in range(0, 26):
        prod = K(1)
        for j in range(s + 1):
            prod *= 1 + 1 / (k + j)
        check(prod == 1 + (s + 1) / k, f'246: telescoping, s = {s}')
    for w in {QQ(p) / q for q in range(1, 9) for p in range(q + 1, 3 * q + 1)}:
        for g in range(0, 6):
            mm, nn = (w - 1).numerator(), (w - 1).denominator()
            c = g // nn + 1
            mm, nn = mm * c, nn * c
            prod = QQ(1)
            for j in range(mm):
                prod *= 1 + QQ(1) / (nn + j)
            check(nn > g and prod == w, f'246: w = {w}, g = {g}')

    # 247 (p. 134).
    def signed(signs):
        return sum(s * i * i for i, s in enumerate(signs, 1))
    base = {0: [1, 1, -1, 1, -1, -1, 1], 1: [1], 2: [-1, -1, -1, 1],
            3: [-1, 1], 4: [-1, -1, 1]}
    check(all(signed(s) == v for v, s in base.items()), '247: 0, 1, 2, 3, 4')
    T = PolynomialRing(ZZ, 'm')
    m = T.gen()
    check((m + 1)**2 - (m + 2)**2 - (m + 3)**2 + (m + 4)**2 == 4,
          '247: four squares give 4')
    check((m + 1)**2 - (m + 2)**2 - (m + 3)**2 + (m + 4)**2 - (m + 5)**2
          + (m + 6)**2 + (m + 7)**2 - (m + 8)**2 == 0, '247: eight give 0')
    reps = {v: base[v] for v in range(4)}
    for v in range(4, 201):
        reps[v] = reps[v - 4] + [1, -1, -1, 1]
    for v in range(0, 201):
        for sgn in (1, -1):
            s = [sgn * e for e in reps[v]]
            check(signed(s) == sgn * v, f'247: k = {sgn * v}')
            s8 = s + [1, -1, -1, 1, -1, 1, 1, -1]
            check(signed(s8) == sgn * v, f'247: k = {sgn * v}, m + 8')

    # 248 (pp. 134-135).
    check(all((4 * j + 2) % 2 == 0 for j in range(2)), '248: mod 2')
    check(all((4 * ((p - 1) // 2) + 2) % p == 0 for p in prime_range(3, 1000)),
          '248: x = k for p = 2k + 1')
    check(QQ(-2) / 4 not in ZZ, '248: 4x + 2 = 0 has no integer root')
    for aa in range(1, 13):
        for bb in range(-20, 21):
            local = all(any((aa * x + bb) % mod == 0 for x in range(mod))
                        for mod in range(1, 30))
            check(local == (bb % aa == 0), f'248 b): a = {aa}, b = {bb}')

    # 249 (p. 135).
    X = PolynomialRing(ZZ, 'x').gen()
    check(6 * X**2 + 5 * X + 1 == (3 * X + 1) * (2 * X + 1), '249: factors')
    for mod in range(1, 1001):
        al = int(ZZ(mod).valuation(2))
        m1 = mod // 2**al
        # 3x = -1 (mod 2^alpha), 2x = -1 (mod m_1).
        x = int(crt([-pow(3, -1, 2**al) % 2**al, -pow(2, -1, m1) % m1],
                    [2**al, m1]))
        check((3 * x + 1) % 2**al == 0 and (2 * x + 1) % m1 == 0
              and (6 * x * x + 5 * x + 1) % mod == 0, f'249: m = {mod}')

    # 250 a) (pp. 135-136).
    for p in prime_range(2, 62):
        check(all(q == 3 or (q - 1) % (2 * p) == 0
                  for q, _ in factor(2**p + 1)), f'250 a): 2^{p} + 1')
        if p > 2:
            check(all((dd - 1) % (2 * p) == 0 for dd in divisors(2**p - 1)),
                  f'250 a): divisors of 2^{p} - 1')
    # b), c), d).
    nT = PolynomialRing(QQ, 'n').gen()
    check(nT**2 * (nT**2 + 1) / 2 + (nT**2 + 1) * (nT**2 + 2) / 2
          == (nT**2 - 1)**2 + (2 * nT)**2, '250 b): t_(n^2) + t_(n^2+1)')
    kT = nT
    check(8 * kT * (8 * kT + 1) / 2 + 3 == 4 * kT * (8 * kT + 1) + 3,
          '250 c): t_(8k) + t_2')
    check({(a * a + b * b) % 4 for a in range(4) for b in range(4)}
          == {0, 1, 2}, '250 c): sums of two squares are not 3 (mod 4)')
    check(all(((9 * t + 7)**2 + 1) % 9 == 5 for t in range(9)),
          '250 d): (9t + 7)^2 + 1 = 5 (mod 9)')
    check({(2 * x + 1)**2 % 9 for x in range(9)} == {0, 1, 4, 7}
          and 6 not in {(a + b) % 9 for a in (0, 1, 4, 7)
                        for b in (0, 1, 4, 7)},
          '250 d): odd squares mod 9, no sum = 6')
    check(8 * (9 * kT + 5) + 2 == 9 * (8 * kT + 4) + 6, '250 d): 8(9k+5) + 2')
    tris = {tri(x) for x in range(0, 2000)}
    sq = {x * x for x in range(0, 1500)}

    def two_tri(v):
        return any(v - s in tris for s in tris if s <= v)

    def two_sq(v):
        return any(v - s in sq for s in sq if s <= v)
    check(not any(two_tri((9 * t + 7)**2 + 1) for t in range(0, 60)),
          '250 d): (9t + 7)^2 + 1 not t_x + t_y, t < 60')
    # e) printed 36k + 15 refuted, corrected 36k + 23.
    refuted(not two_tri(36 * 1 + 15), '250 e): printed 36k + 15 (k = 1)')
    check(51 == tri(9) + tri(3), '250 e): 51 = t_9 + t_3')
    check(all((36 * j + 23) % 9 == 5 and (36 * j + 23) % 4 == 3
              and not two_tri(36 * j + 23) and not two_sq(36 * j + 23)
              for j in range(300)), '250 e): 36k + 23, k < 300')
    # f) (p. 135).
    Xp = PolynomialRing(ZZ, 'x').gen()
    check((2 * Xp + 1)**2 + 1 == 2 * (Xp**2 + (Xp + 1)**2), '250 f): z = 2x+1')
    check(239**2 + 1 == 2 * 13**4 and 119**2 + 120**2 == 13**4,
          '250 f): x = 119, y = 13')
    fourth = []
    for x in range(1, 2 * 10**5 + 1):
        v = x * x + (x + 1)**2
        r = isqrt(isqrt(v))
        if r**4 == v:
            fourth.append(x)
    check(fourth == [119], '250 f): only x = 119, x <= 2 * 10^5')


def main():
    solutions_202_to_206()
    solutions_207_to_208()
    solutions_209_to_212()
    solutions_213_to_215()
    solutions_216_to_220()
    solutions_221_to_224()
    solutions_225_to_231()
    solution_232()
    solution_233()
    solution_234()
    solutions_235_to_238()
    solutions_239_to_242()
    solutions_243_to_245()
    solutions_246_to_250()
    print(f'ok miscellany: {COUNT[0]} checks')


if __name__ == '__main__':
    main()
