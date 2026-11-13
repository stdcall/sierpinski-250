"""Exact checks of the translator's notes 1-15 and of the essay, p. 8 (Sage).

Run: sage -python checks/sage/notes.py (plain asserts; do not use -O).
The last line of the output is "ok notes: N checks".

Book: W. Sierpinski, 250 problems in elementary number theory, Russian
translation (Moscow, Prosveshchenie, 1968).  Pages are the printed pages of
that edition: the translator's notes on pp. 136-146, the essay of
I. G. Melnikov on pp. 3-14.  Expected values are the book's, written below
as literals read off the printed text; our Typst source is not parsed.  Where
the book is wrong the printed reading is kept as a refuted check next to the
corrected one.

What is checked:

note 1 (p. 137)  formula (1) in Q[x]; f is primitive and irreducible; the
         gcd of its values is 6 (complete: f/6 is an integer combination of
         binomial coefficients); f(0) = 18, f(1) = 30.
note 2 (pp. 137-138)  Bertrand's two forms for n <= 10^6; the thresholds
         n_0(1/4) = 24 (Schur), n_0(1/8) = 48 (Breusch), n_0(1/13) = 118 and
         n_0(0,073) = 119 (Rohrbach, Weis) hold for n <= 10^6 and are the
         least possible.
note 3 (pp. 138-140)  every identity of both proofs, (5), (7), (9), (10), the
         new solution with z = |a - 4n + 1| in Z[m, n, a] (the printed
         z = 2|a - 4n + 1| refuted on an integer solution of (8)), and the
         last step; Goldbach's theorem by residues mod 9 (complete); the two
         theorems of Euler for m, n <= 300; Fermat's theorem for primes
         4k - 1 < 1000.
note 5 (pp. 140-142)  2^340 = 1 (mod 341); F_0, ..., F_4 prime, 641 | F_5;
         Fermat's examples 2^11 - 1 = 23 * 89, 223 | 2^37 - 1,
         47 | 2^23 - 1 and 2n | 2^n - 2 (odd primes n < 1000; n = 2 fails,
         hence the footnote); the chain 2^n - 1 | 2^(2^n - 2) - 1; Euler's
         form of the odd prime divisors of a^(2^n) + b^(2^n) for coprime
         a, b <= 12, n <= 3; the primes 64k + 1 up to 641.
note 7 (p. 143)  the Chinese remainder theorem in the printed form for all
         residues modulo (3, 4, 5) and (7, 9, 10, 11).
note 10 (pp. 144-145)  the substitution u = 2y + 1, v = 2x + 2 in Z[x, y];
         the field Q(theta), theta^3 - 4 theta + 2 = 0: Z[theta] is the ring of
         integers, class number 1, -1, theta - 1, 2 theta - 1 generate the
         units; the factorization (4); all integral points of
         Y^2 = X^3 - 16X + 16 (X = 2v, Y = 4u), hence v = 0, +-2, 4, 12 and
         the two solutions x = 1, 5; Watson's theorem for x <= 10^5.
notes 11, 12 (p. 145)  1/3 = 2^-2 + ... + 60^-2; Graham's ten-term
         expansion of 1/2 (Pacific J. Math. 14 (1964), p. 92), which is not
         the twelve-term expansion of solution 195; the printed expansion of
         5/37 refuted (also with Graham's misprint 296^-2), and why no change
         outside the terms divisible by 37 can mend it; 1/8 <= 5/37 < zeta(3)
         - 1; a correct thirteen-term expansion; all twenty expansions of
         5/37 by distinct divisors of 8880 (the lcm of the printed bases),
         of which it is the only shortest.
note 13 (pp. 145-146)  the identities of Lander and Parkin (k = 4, n = 5),
         of Elkies and of Frye (k = 3, n = 4).
note 14 (p. 146)  squares among u_1, ..., u_2000: only u_1, u_2, u_12.
note 15 (p. 146)  Euler's four rational y with 2y^4 - 1 a square; the only
         natural y <= 2 * 10^5 are 1 and 13.
essay (p. 8)  the number of integer pairs (x, y) with x^2 - y^2 = n is
         2|e - o| (e, o: numbers of even and odd divisors) for n < 1000;
         the signed 2(e - o) refuted for every odd n; Sierpinski's two
         formulas for the summatory function (as reported in the Jahrbuch,
         38 (1907), p. 226) for x <= 300.

What these checks do NOT establish.  Polynomial identities and residue
checks are complete for what they state; everything else is finite.  The
cited theorems (Dirichlet, Chebyshev, Schur, Breusch, Rohrbach-Weis beyond
10^6, Mordell, Watson, Schinzel, Graham, Ljunggren, Euler's conjecture,
Cohn-Wyler) are only illustrated; integral points are computed by Sage's
elliptic-logarithm method.  Nothing here compares our text with the book.
"""
from fractions import Fraction
from itertools import product
from math import gcd, isqrt

from sage.all import (
    QQ, RIF, ZZ, EllipticCurve, NumberField, PolynomialRing, binomial, crt,
    factor, fibonacci, is_prime, prime_range,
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


def is_sq(n):
    return n >= 0 and isqrt(n)**2 == n


def sieve(limit):
    flags = bytearray([1]) * (limit + 1)
    flags[0] = flags[1] = 0
    for p in range(2, isqrt(limit) + 1):
        if flags[p]:
            flags[p * p::p] = bytearray(len(range(p * p, limit + 1, p)))
    return flags


def note_1():
    R = PolynomialRing(QQ, 'x')
    x = R.gen()
    f = x**3 + 3 * x**2 + 8 * x + 18
    check(f == 6 * (x * (x + 1) * (x + 2) / 6 + x + 3), 'note 1: formula (1)')
    check(f.is_irreducible() and gcd(gcd(1, 3), gcd(8, 18)) == 1,
          'note 1: f is primitive and irreducible over Q')
    check(f / 6 == x**3 / 6 + x**2 / 2 + QQ(4) / 3 * x + 3, 'note 1: f(x)/6')
    check(f(0) == 18 and f(1) == 30 and gcd(18, 30) == 6, 'note 1: N = 6')
    check(all(int(f(v)) % 6 == 0 and int(f(v)) // 6
              == binomial(v + 2, 3) + v + 3 for v in range(-50, 51)),
          'note 1: f(x)/6 = C(x+2, 3) + x + 3 is integer-valued')


def note_2():
    N = 10**6
    flags = sieve(2 * N)
    primes = [p for p in range(2 * N + 1) if flags[p]]
    nxt = [0] * (N + 2)
    j = 0
    for v in range(N + 2):
        while primes[j] <= v:
            j += 1
        nxt[v] = primes[j]          # least prime > v
    # For an integer p: p > n/2 iff p > [n/2].
    check(all(nxt[v // 2] < v - 2 for v in range(8, N + 1)),
          'note 2: Bertrand, a prime in (n/2, n - 2) for 7 < n <= 10^6')
    check(all(nxt[v] < 2 * v - 2 for v in range(4, N + 1)),
          'note 2: a prime in (n, 2n - 2) for 3 < n <= 10^6')

    def works(v, num, den):
        """A prime in (v, (1 + num/den) v]."""
        return nxt[v] * den <= (den + num) * v
    for (num, den, n0, who) in ((1, 4, 24, 'Schur'), (1, 8, 48, 'Breusch'),
                                (1, 13, 118, 'Rohrbach-Weis'),
                                (73, 1000, 119, 'Rohrbach-Weis')):
        check(all(works(v, num, den) for v in range(n0, N + 1))
              and not works(n0 - 1, num, den),
              f'note 2: {who}, n_0({num}/{den}) = {n0} (least, n <= 10^6)')


def note_3():
    R = PolynomialRing(ZZ, 'm, n, a')
    m, n, a = R.gens()
    # Goldbach's proof.
    check(4 * m * n - m - 1 == (4 * n - 1) * m - 1, 'note 3: (2) = (3)')
    check((4 * m * (n - a + m) - m - 1) - (a - 2 * m)**2
          == (4 * m * n - m - 1) - a**2, 'note 3: (5)')
    check((4 * n - 1) * (m - 2 * a + 4 * n - 1) - 1 - (a - (4 * n - 1))**2
          == (4 * n - 1) * m - 1 - a**2, 'note 3: the step to (7)')
    check(all(not is_sq(4 * mm * nn - mm - 1) for mm in range(1, 301)
              for nn in range(1, 301)), 'note 3: 4mn - m - 1, m, n <= 300')
    # Euler's proof.
    check(4 * (4 * m * n - m - n) - 4 * a**2
          == (4 * m - 1) * (4 * n - 1) - 1 - 4 * a**2, 'note 3: (9)')
    check((4 * m - 1 - 8 * a + 4 * (4 * n - 1)) * (4 * n - 1) - 1
          - 4 * (a - 4 * n + 1)**2
          == (4 * m - 1) * (4 * n - 1) - 1 - 4 * a**2, 'note 3: (10)')
    mp = m - 2 * a + 4 * n - 1
    check(4 * mp - 1 == 4 * m - 1 - 8 * a + 4 * (4 * n - 1)
          and 4 * mp * n - mp - n - (a - 4 * n + 1)**2
          == 4 * m * n - m - n - a**2,
          'note 3: (10) is (8) for m - 2a + 4n - 1 and z = |a - 4n + 1|')
    # An integer solution of (8): m = n = a = 0; printed z = 2|a - 4n + 1|.
    mm, nn, aa = 0, 0, 0
    m2 = mm - 2 * aa + 4 * nn - 1
    check(4 * mm * nn - mm - nn == aa**2
          and 4 * m2 * nn - m2 - nn == (aa - 4 * nn + 1)**2,
          'note 3: corrected z on m = n = a = 0')
    refuted(4 * m2 * nn - m2 - nn == (2 * (aa - 4 * nn + 1))**2,
            'note 3: printed z = 2|a - 4n + 1|')
    S = PolynomialRing(ZZ, 'a, p, q')
    A, p, q = S.gens()
    check((2 * A + p) * (2 * A + q) == 4 * A**2 + 2 * A * (p + q) + p * q,
          'note 3: (4m-1)(4n-1) = 4a^2 + 2a(p+q) + pq')
    check(all(not is_sq(4 * mm * nn - mm - nn) for mm in range(1, 301)
              for nn in range(1, 301)), 'note 3: 4mn - m - n, m, n <= 300')
    squares9 = {v * v % 9 for v in range(9)}
    check(all(((3 * mm + 2) * nn * nn + 3) % 9 not in squares9
              for mm in range(3) for nn in range(9)),
          'note 3: Goldbach, (3m + 2)n^2 + 3 is never a square (mod 9)')
    check(all(not any((v * v + 1) % p == 0 for v in range(p))
              for p in prime_range(3, 1000) if p % 4 == 3),
          'note 3: Fermat, p = 4k - 1 never divides x^2 + 1, p < 1000')


def note_5():
    check(pow(2, 340, 341) == 1 and 341 == 11 * 31, 'note 5: 341')
    check([2**(2**v) + 1 for v in range(5)] == [3, 5, 17, 257, 65537]
          and all(is_prime(2**(2**v) + 1) for v in range(5)),
          'note 5: F_0, ..., F_4 are prime')
    check(2**11 - 1 == 23 * 89 and (2**37 - 1) % 223 == 0
          and (2**23 - 1) % 47 == 0, "note 5: Fermat's examples")
    check(all((d - 1) % (2 * v) == 0 for v, d in ((11, 23), (11, 89),
                                                  (37, 223), (23, 47))),
          'note 5: the divisors have the form 2kn + 1')
    check(all((2**p - 2) % (2 * p) == 0 for p in prime_range(3, 1000)),
          'note 5: 2n | 2^n - 2 for odd primes n < 1000')
    refuted((2**2 - 2) % (2 * 2) == 0,
            'note 5: n = 2 (hence "Нужно: простое нечетное")')
    for v in (2, 3, 5, 7, 11, 13):
        M = 2**v - 1
        check(pow(2, 2**v - 2, M) == 1
              and 2**(2**v - 1) - 2 == 2 * (2**(2**v - 2) - 1),
              f'note 5: 2^n - 1 | 2^(2^n - 2) - 1, n = {v}')
    for e in range(1, 4):
        for x in range(1, 13):
            for y in range(1, x + 1):
                if gcd(x, y) == 1:
                    s = x**(2**e) + y**(2**e)
                    check(all(p == 2 or (p - 1) % 2**(e + 1) == 0
                              for p, _ in factor(s)),
                          f'note 5: odd prime divisors of a^(2^n) + b^(2^n)')
    form = [p for p in prime_range(2, 642) if p % 64 == 1]
    check(form == [193, 257, 449, 577, 641], 'note 5: primes 64k + 1')
    F5 = 2**32 + 1
    check([p for p in form if F5 % p == 0] == [641]
          and F5 == 641 * 6700417, 'note 5: 641 | F_5, fifth trial')


def note_7():
    for mods in ((3, 4, 5), (7, 9, 10, 11)):
        L = 1
        for v in mods:
            L *= v
        for rs in product(*[range(v) for v in mods]):
            x = int(crt(list(rs), list(mods)))
            # a_i x_i + r_i = x for all i with integer x_i.
            check(all((x - r) % v == 0 for r, v in zip(rs, mods)),
                  f'note 7: {mods}')


def note_10():
    P = PolynomialRing(ZZ, 'x, y')
    x, y = P.gens()
    u, v = 2 * y + 1, 2 * x + 2
    check(2 * u**2 - (v**3 - 4 * v + 2)
          == 8 * (y * (y + 1) - x * (x + 1) * (x + 2)),
          'note 10: (2) becomes (3) for u = 2y + 1, v = 2x + 2')
    R = PolynomialRing(QQ, 't')
    t = R.gen()
    K = NumberField(t**3 - 4 * t + 2, 'theta')
    th = K.gen()
    check((t**3 - 4 * t + 2).is_irreducible(), 'note 10: cubic field')
    check(K.maximal_order() == K.order(th),
          'note 10: the integers are a + b theta + c theta^2')
    check(K.class_number() == 1, 'note 10: unique factorization')
    U = K.unit_group()
    eps, eta = th - 1, 2 * th - 1
    check(eps.is_unit() and eta.is_unit(), 'note 10: eps, eta are units')
    e1, e2 = U.log(eps), U.log(eta)
    check(U.gens_orders()[0] == 2 and abs(e1[1] * e2[2] - e1[2] * e2[1]) == 1,
          'note 10: -1, eps, eta generate the unit group')
    V = PolynomialRing(K, 'v')
    vv = V.gen()
    check((vv - th) * (vv**2 + th * vv + th**2 - 4) == vv**3 - 4 * vv + 2,
          'note 10: factorization (4)')
    E = EllipticCurve([0, 0, 0, -16, 16])
    pts = E.integral_points(both_signs=True)
    vs = sorted({ZZ(Pt[0]) // 2 for Pt in pts
                 if ZZ(Pt[0]) % 2 == 0 and ZZ(Pt[1]) % 4 == 0})
    check(vs == [-2, 0, 2, 4, 12], 'note 10: v = 0, +-2, 4, 12 only')
    sols = sorted({((w - 2) // 2, (isqrt(int((w**3 - 4 * w + 2) // 2)) - 1)
                    // 2) for w in vs if w >= 4})
    check(sols == [(1, 2), (5, 14)] and 6 == 2 * 3 == 1 * 2 * 3
          and 210 == 14 * 15 == 5 * 6 * 7,
          'note 10: x = 1, y = 2; x = 5, y = 14')
    found = []
    for xx in range(1, 10**5 + 1):
        w = xx * (xx + 1) * (xx + 2)
        yy = (isqrt(4 * w + 1) - 1) // 2
        if yy * (yy + 1) == w:
            found.append(xx)
    check(found == [1, 5], 'note 10: y(y+1) = x(x+1)(x+2), x <= 10^5')
    check([xx for xx in range(1, 10**5 + 1)
           if is_sq(xx * (xx + 1) * (2 * xx + 1) // 6)] == [1, 24],
          'note 10: Watson, x = 1, 24 (x <= 10^5)')


def recip(bases, e):
    return sum(Fraction(1, b**e) for b in bases)


def note_12():
    check(recip([2, 4, 10, 12, 20, 30, 60], 2) == Fraction(1, 3),
          'note 12: 1/3')
    graham_half = [2, 3, 4, 5, 6, 15, 18, 36, 60, 180]
    book_half = [2, 3, 4, 6, 7, 9, 12, 14, 21, 36, 45, 60]
    check(recip(graham_half, 2) == Fraction(1, 2),
          "note 12: Graham's ten-term expansion of 1/2")
    check(recip(book_half, 2) == Fraction(1, 2),
          'note 12: the twelve-term expansion of solution 195')
    refuted(graham_half == book_half,
            'note 12: printed "это же разложение числа 1/2"')
    printed = [2, 5, 10, 15, 16, 74, 111, 185, 240, 296, 444, 1480]
    S = recip(printed, 3)
    refuted(S == Fraction(5, 37), 'note 12: printed expansion of 5/37')
    check(S == Fraction(6815053, 50653000), 'note 12: its sum')
    graham = recip([b for b in printed if b != 296], 3) + Fraction(1, 296**2)
    refuted(graham == Fraction(5, 37), "note 12: Graham's reading 296^-2")

    def v37(q):
        q = QQ(q.numerator) / q.denominator
        return q.valuation(37)
    mult = [b for b in printed if b % 37 == 0]
    check(v37(recip(mult, 3)) == -3
          and v37(recip([b for b in printed if b % 37], 3)) >= 0
          and v37(Fraction(5, 37)) == -1,
          'note 12: the terms 74, ..., 1480 alone have 37-adic valuation -3')
    zeta3 = RIF(3).zeta()
    check(QQ(1) / 8 <= QQ(5) / 37 and QQ(5) / 37 < zeta3 - 1,
          "note 12: 5/37 in [1/8, zeta(3) - 1), Graham's Corollary 2")
    good = [2, 5, 10, 12, 15, 16, 40, 148, 296, 370, 740, 1776, 2220]
    check(recip(good, 3) == Fraction(5, 37), 'note 12: a correct expansion')
    # All expansions of 5/37 by distinct divisors d > 1 of L = 8880.
    L = 8880
    check(L == 2**4 * 3 * 5 * 37
          and all(L % b == 0 for b in printed), 'note 12: L = lcm of bases')
    cands = sorted(d for d in range(2, L + 1) if L % d == 0)
    w = [(L // d)**3 for d in cands]
    W = 5 * L**3 // 37
    check(37 * W == 5 * L**3, 'note 12: integral target')
    # The 18 smallest weights: a table of all subset sums; the others by a
    # depth-first search pruned by the range of the remaining sum.
    half = len(cands) - 18
    items = [(0, [])]
    for j in range(half, len(cands)):
        items += [(s + w[j], sub + [cands[j]]) for s, sub in items]
    table = {}
    for s, sub in items:
        table.setdefault(s, []).append(sub)
    small_total = sum(w[half:])
    suffix = [0] * (half + 1)
    for i in range(half - 1, -1, -1):
        suffix[i] = suffix[i + 1] + w[i]
    sols = []

    def dfs(i, rem, chosen):
        if rem < 0 or rem > suffix[i] + small_total:
            return
        if i == half:
            for sub in table.get(rem, ()):
                sols.append(sorted(chosen + sub))
            return
        dfs(i + 1, rem - w[i], chosen + [cands[i]])
        dfs(i + 1, rem, chosen)
    dfs(0, W, [])
    check(len(sols) == 20 and all(recip(s, 3) == Fraction(5, 37)
                                  for s in sols),
          'note 12: twenty expansions by divisors of 8880')
    shortest = min(len(s) for s in sols)
    check(shortest == 13 and [s for s in sols if len(s) == 13] == [good],
          'note 12: the thirteen-term expansion is the only shortest one')


def note_13():
    check(27**5 + 84**5 + 110**5 + 133**5 == 144**5,
          'note 13: Lander, Parkin (k = 4, n = 5)')
    check(2682440**4 + 15365639**4 + 18796760**4 == 20615673**4,
          'note 13: Elkies (k = 3, n = 4)')
    check(95800**4 + 217519**4 + 414560**4 == 422481**4,
          'note 13: Frye (k = 3, n = 4)')


def note_14_15():
    check([v for v in range(1, 2001) if is_sq(int(fibonacci(v)))]
          == [1, 2, 12], 'note 14: squares u_1, u_2, u_12 (n <= 2000)')
    for yq in (QQ(1), QQ(13), QQ(1525) / 1343, QQ(2165017) / 2372159):
        check((2 * yq**4 - 1).is_square(), f'note 15: y = {yq}')
    check(2 * 13**4 - 1 == 239**2, 'note 15: z = 239')
    check([yy for yy in range(1, 2 * 10**5 + 1) if is_sq(2 * yy**4 - 1)]
          == [1, 13], 'note 15: natural y <= 2 * 10^5')


def essay():
    def reps(n):
        """Integer pairs (x, y) with x^2 - y^2 = n: divisor pairs d * e = n
        with d = e (mod 2), d of either sign."""
        return sum(2 for d in range(1, n + 1)
                   if n % d == 0 and (d + n // d) % 2 == 0)

    def even_odd(n):
        ds = [d for d in range(1, n + 1) if n % d == 0]
        return sum(1 for d in ds if d % 2 == 0), sum(1 for d in ds if d % 2)
    brute = {}
    for n in range(1, 200):
        c = 0
        for x in range(0, n + 1):
            y2 = x * x - n
            if y2 >= 0 and is_sq(y2):
                c += (1 if x == 0 else 2) * (1 if y2 == 0 else 2)
        brute[n] = c
    r = [0] + [reps(n) for n in range(1, 1000)]
    eo = [(0, 0)] + [even_odd(n) for n in range(1, 1000)]
    check(all(brute[n] == r[n] for n in range(1, 200)),
          'essay: divisor count = direct count, n < 200')
    check(all(r[n] == 2 * abs(eo[n][0] - eo[n][1]) for n in range(1, 1000)),
          'essay: 2|e - o| representations, n < 1000')
    for n in range(1, 1000, 2):
        refuted(r[n] == 2 * (eo[n][0] - eo[n][1]),
                f'essay: printed 2(e - o), n = {n}')
    check(all(r[n] == 2 * (eo[n][0] - eo[n][1]) for n in range(2, 1000, 2)),
          'essay: 2(e - o) for even n')
    theta = [0] + [sum(eo[k]) for k in range(1, 1000)]
    for X in range(1, 301):
        phi = sum(r[1:X + 1])
        f1 = (2 * isqrt(X) - 2 * ((X - 1) // 2) * ((X + 1) // 2)
              + 4 * sum(isqrt(X + n * n) for n in range(1, (X - 1) // 2 + 1)))
        f2 = (2 * sum(theta[1:X + 1])
              - 2 * sum(theta[2 * k] for k in range(1, X // 2 + 1))
              + 2 * sum(theta[1:X // 4 + 1]))
        check(phi == f1 == f2, f"essay: Sierpinski's formulas, x = {X}")


def main():
    note_1()
    note_2()
    note_3()
    note_5()
    note_7()
    note_10()
    note_12()
    note_13()
    note_14_15()
    essay()
    print(f'ok notes: {COUNT[0]} checks')


if __name__ == '__main__':
    main()
