"""Exact checks of section V: problems and solutions 142-201 (Sage).

Run: sage -python checks/sage/diophantine.py (plain asserts; do not use -O).
The last line of the output is "ok diophantine: N checks".

Book: W. Sierpinski, 250 problems in elementary number theory, Russian
translation (Moscow, Prosveshchenie, 1968).  Pages are the printed pages of
that edition: problems 142-201 on pp. 27-32, solutions on pp. 87-114.
Expected values are the book's, written below as literals read off the
printed text (identities, answers, lists of solutions, examples); our Typst
source is not parsed.  Where the book is wrong the printed reading is kept
as a refuted check (`refuted`: the printed reading must fail) next to the
corrected one.  Checks marked "not in the book" support editorial notes on
questions the book calls open.

What is checked, by solution (page of the solution):

142 (87)  the identity in Z[a, b]; the chain from (3, 2).
143 (88)  the four integer solutions (x | 7); the rational family
         x = 7/n, y = n - 98/n^2 in Q(n); y > 0 exactly for n >= 5 (the
         printed n > 5 is sufficient).
144, 145 (88)  the equation a x + b y = a m + b n has only (m, n) for
         m, n <= 7; the remark on two points (no linear equation, a
         quadratic one: our construction K L^2 + (x - m1)(x - m2), checked
         on a box); x + y = m + 1 has m solutions; integer solutions of a
         linear equation come in families (identity).
146 (88-89)  f = (x+y-m-1)(x+y+1) in Z[x, y, m]; m solutions for m <= 40;
         the remark: x^2 + y^2 = 2*5^(2k-2) has 2k - 1 and x^2 + y^2 =
         5^(2k-1) has 2k natural solutions, k <= 8 (the theorem is
         stated for every k; the printed "k = 1, 2, 3" is narrowed);
         Schinzel's circles (2x-1)^2 + 4y^2 = 5^(k-1) and (3x-1)^2 + 9y^2 =
         5^(2k) with 2k and 2k + 1 lattice points, k <= 6 (the cited theorem
         is only illustrated).
147 (89)  the identity modulo the equation in Z[x, y]; the chain from (2, 3).
148 (89)  (t+3)^3 + (t+4)^3 + (t+5)^3 - (t+6)^3 = 2t(t^2 + 9t + 21) (printed
         t^2 + 3t + 21 refuted), no other real root; the remark: the only
         positive rational x/r is 3 (n = 3), n <= 400.
149 (89)  sum_(i=1)^n (x+i)^3 = T(x+n) - T(x), T(m) = (m(m+1)/2)^2, and both
         families in Q[k]; the remark's examples, with x = 1133 for n = 1000
         (printed 1333 refuted); for n = 1000 the sum is a cube for
         -2000 <= x <= 5000 only at x = -501, -500, 1133.
150, 151 (89-90)  3x^3 + 15x^2 + 15x - 25 (no root mod 3, complete);
         3t(t^2 + 30t + 230) (printed 40t refuted), discriminant < 0.
152 (90)  the identity and factorization; no natural solutions for
         y <= 10^5; the rational family in Q(s), s = 3^n; x, y > 0 for
         2 <= n <= 40.
153 (90)  both identities in Z[k, l]; x, y, z > 1 for |n| <= 60.
154, 155 (90)  3^n + 1 mod 8 and 3^(2k+1) mod 4 (complete); the solutions
         for m <= 400, n <= 250.
156-161 (91-92)  the residue arguments (complete); no solutions of the
         systems for x, y <= 600; the identities printed in the statements
         of problems 157, 158 (pp. 28-29; the solutions cite them as "the
         identity") and their chains ((20, 29), (104, 181)); the example of
         161.
162, 163 (92)  residues; the factorizations; the Mordell curves
         x^2 = y^3 + k for k = 7 and k = (2c)^3 - 1, c = 1, 3, ..., 11, have
         no integral points (Sage, proven rank).
164 (92)  all natural solutions with x <= y, x <= z <= t, z <= 600 (t
         solved exactly) are (1, 5, 2, 3), (2, 2, 2, 2); the remark:
         Browkin's printed family x = z = 0, t = y refuted, the corrected
         x = -y, z = 0, t = -y^2 (the only one with z = 0) and Makowski's
         family for |y| <= 50.
165-167 (93)  the sum-product solutions for n <= 200; the bounds of 166 for
         every solution with a <= 2000, 2 <= n <= 7 (complete); 167: the
         identity, no solutions for p^(2n) <= 10^4, x <= 10^4, and
         x(x+1) = 36 y(y+1) at (8, 1) (the prime power is needed).
168 (93)  the natural solutions (1, 2), (5, 14): integral points of
         y^2 + y = x^3 + 3x^2 + 2x (Sage, proven rank 1), so Mordell's
         theorem quoted in the remark is confirmed.
169, 170 (93-94)  identities; 170 a) for D = -20, ..., 20 with the corrected
         condition m^2 > |D| n^2 (printed m^2 > D n^2 refuted at D = -1,
         m = n = 1: x = 0); b) and the remark (identity, |k| <= 30).
171 (94)  F_5 = 641 * 6700417, the only solution (640, 6700416).  Not in the
         book: 2^101 - 1 = 7432339208719 * 341117531003194129 (both prime),
         so x y + x + y + 2 = 2^101 has the solution x = 7432339208718; the
         prime 31065037602817 divides 2^(2^17) + 1, so x y + x + y = 2^(2^17)
         is solvable in natural numbers.
172-176 (94-95)  residues mod 8 (complete); identities; 7 is not a sum of
         three rational squares (residues, and the form x^2+y^2+z^2-7w^2 is
         anisotropic over Q_2); Euler's equation: no natural solutions with
         x, y <= 400, the negative family in Z[n]; the Pell family and the
         printed list of D.
177 (95-97)  y^2 = x^3 + (x+4)^2 has rank 0 and E(Q) = {O, (0, +-4)}, so
         x = 0, y = +-4 are all integer solutions; the steps of Schinzel's
         proof (identities, ab = 7, 464, t^3 + 2t + 7).
178-182 (97-100)  pairwise coprime solutions for |x|, |y|, |z| <= 25; the
         plane cubics x^2 z + y^2 x + z^2 y = m x y z and x^3 + y^3 + z^3 =
         m x y z for m = 1, 2: rank 0 and three rational points, all with a
         zero coordinate, so no solutions in nonzero integers (the remark to
         179 confirmed; 180, 182 stronger than printed); m = 3: the cubic is
         singular at (1 : 1 : 1), resp. reducible, natural solutions x = y =
         z (box); the lemma's identity; the remark's examples for 5 and 6.
         Not in the book: for m = 4 the cubic also has only the three
         trivial points (the book's open question: no solutions).
183-185 (100-102)  Schinzel's substitutions in Q(u, v, w); the family of 184
         in Q(n); the lemma of 185 (its second inequality is not strict:
         printed ">" refuted at a = c = 1, b = d = 2) and the value >= 4 on
         a box.
186-190 (102-107)  the 14 solutions (complete enumeration), the ten of
         1/y + 1/z + 1/t = 1/2; numbers of solutions for s <= 4 and l_3 = 1,
         l_4 = 6, l_5 = 72 with both constructions of 188; the triangular
         decompositions for s <= 80; 1/n for n <= 300.
191-198 (107-112)  complete searches for s = 2, 3, 4, 5 in 191, 192 (and
         for 1/x_4^2 + 1/x_5^2 = 1/4, the last step of the case s = 5, whose
         printed reason "x_4 >= 2 and x_5 >= 2" is completed in our text);
         the examples for s = 6, 7, 8 and the step s -> s + 3; the
         induction runs of 193, 197, 198; the inequality of 194; the
         decomposition of 1/2 in twelve terms (195) (not in the book: one in
         ten terms); 196 for m <= 6 and the representability of all large
         s for m = 2, 3, with the footnote's theorem for a, b <= 15.
199-201 (112-114)  the identity of 199 and the complete case analysis
         (abc = 8, a + b + c = 6); not in the book: Booker and Sutherland's
         further solution of x^3 + y^3 + z^3 = 3; 200: the exceptional n
         (complete for n <= 3000) and more than m solutions for n > 40m;
         201: complete for small n and exponents; not in the book: Elkies's
         and Frye's solutions of x^4 + y^4 + z^4 = t^4.

What these checks do NOT establish.  Identities in polynomial rings and
fields of rational functions hold for all values of the variables; residue
checks are complete for what they state; the elliptic curve checks rely on
Sage's proven ranks (proof=True) and on the isomorphism between a smooth
plane cubic with a rational point and its Weierstrass model, and are
complete for the curves named.  Everything else is a finite computation over
the stated ranges and does not prove the general statements, which rest on
the book's proofs (read for every problem).  The results the book quotes
without proof (Schinzel's circles, the remark to 148, Mordell's theorem in
168) are confirmed only as far as stated above (168: completely, by the
curve); Lebesgue's theorem 162 and problem 163 are confirmed by curves only
for the values of k named, the general cases rest on the book's proofs.
Nothing here compares our text with the printed book.
"""
from fractions import Fraction
from itertools import combinations, product
from math import gcd, isqrt

from sage.all import (
    QQ, ZZ, Curve, DiagonalQuadraticForm, EllipticCurve,
    EllipticCurve_from_cubic, PolynomialRing, is_prime, power_mod,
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


def is_square(n):
    return n >= 0 and isqrt(n)**2 == n


def is_pronic(v):
    """v = y(y+1) with an integer y >= 1."""
    return v > 0 and is_square(4 * v + 1)


def icbrt(v):
    """The integer cube root of v, or None."""
    r = ZZ(abs(v)).nth_root(3, truncate_mode=True)
    if not r[1]:
        return None
    return r[0] if v >= 0 else -r[0]


def unit_fraction_solutions(w, k, lo, distinct):
    """All lo <= x_1 <= ... <= x_k (strict if distinct) with sum 1/x_i = w.

    Complete: x_1 <= k/w since x_1 is the least term."""
    if k == 1:
        if w > 0 and w.numerator == 1 and w.denominator >= lo:
            return [(w.denominator,)]
        return []
    out = []
    x = max(lo, w.denominator // w.numerator + 1 if w.numerator else lo)
    while Fraction(k, x) >= w:
        rest = w - Fraction(1, x)
        if rest > 0:
            for tail in unit_fraction_solutions(rest, k - 1,
                                                x + 1 if distinct else x,
                                                distinct):
                out.append((x,) + tail)
        x += 1
    return out


def square_unit_solutions(w, k, lo):
    """All lo <= x_1 <= ... <= x_k with sum 1/x_i^2 = w (complete)."""
    if k == 1:
        if w > 0 and w.numerator == 1 and is_square(w.denominator) \
                and isqrt(w.denominator) >= lo:
            return [(isqrt(w.denominator),)]
        return []
    out = []
    x = lo
    while Fraction(k, x * x) >= w:
        rest = w - Fraction(1, x * x)
        if rest > 0:
            for tail in square_unit_solutions(rest, k - 1, x):
                out.append((x,) + tail)
        x += 1
    return out


def cubic_points(F, P0):
    """(rank, number of rational points) of the smooth plane cubic F = 0.

    P0 is a rational point; the cubic is isomorphic to the Weierstrass curve
    E, so for rank 0 the number of its rational points is |E(Q)_tors|."""
    assert not Curve(F).is_singular()
    E = EllipticCurve_from_cubic(F, P0, morphism=False)
    return E.rank(proof=True), E.torsion_order()


# ---------------------------------------------------------------------------

def solutions_142_to_147():
    # 142 (p. 87).
    R = PolynomialRing(ZZ, 'a, b')
    a, b = R.gens()
    check(3 * (55 * a + 84 * b)**2 - 7 * (36 * a + 55 * b)**2
          == 3 * a**2 - 7 * b**2, '142: identity')
    x, y, ok = 3, 2, True
    for _ in range(6):
        ok &= 3 * x * x - 7 * y * y + 1 == 0
        x, y = 55 * x + 84 * y, 36 * x + 55 * y
    check(ok, '142: chain from (3, 2)')

    # 143 (p. 88).
    sols = [(x, (7 - 2 * x**3) // x) for x in range(-1000, 1001)
            if x != 0 and (7 - 2 * x**3) % x == 0]
    check(sorted(sols) == sorted([(1, 5), (7, -97), (-1, -9), (-7, -99)]),
          '143: the four integer solutions (|x| <= 1000; x | 7)')
    N = PolynomialRing(QQ, 'n').fraction_field().gen()
    X, Y = 7 / N, N - 98 / N**2
    check(2 * X**3 + X * Y - 7 == 0, '143: x = 7/n, y = n - 98/n^2')
    check([n for n in range(1, 30) if n**3 > 98] == list(range(5, 30)),
          '143: y > 0 iff n >= 5 (printed n > 5 suffices)')

    # 144 (p. 88): a, b distinct primes > m + n.
    ok = True
    for m in range(1, 8):
        for n in range(1, 8):
            ps = [p for p in range(m + n + 1, 3 * (m + n) + 10) if is_prime(p)]
            a_, b_ = ps[0], ps[1]
            c = a_ * m + b_ * n
            nat = [(x, (c - a_ * x) // b_) for x in range(1, c // a_ + 1)
                   if (c - a_ * x) % b_ == 0 and c - a_ * x > 0]
            ok &= nat == [(m, n)]
    check(ok, '144: only (m, n), m, n <= 7')
    # Remark: (1, 1) and (3, 3) on a line force (2, 2) as well.
    ok = all(2 * a_ + 2 * b_ == c
             for a_, b_, c in product(range(-12, 13), repeat=3)
             if a_ + b_ == c and 3 * a_ + 3 * b_ == c)
    check(ok, '144: remark, no linear equation for (1, 1), (3, 3) only')
    # Quadratic equation through exactly two given points (our construction).
    ok = True
    pts = [(p, q) for p in range(1, 5) for q in range(1, 5)]
    for (m1, n1), (m2, n2) in combinations(pts, 2):
        if m1 == m2:
            m1, n1, m2, n2 = n1, m1, n2, m2
            swap = True
        else:
            swap = False
        K = (m2 - m1)**2 // 4 + 1
        sol = []
        for u in range(-6, 12):
            for v in range(-6, 12):
                xx, yy = (v, u) if swap else (u, v)
                L = (n2 - n1) * (xx - m1) - (m2 - m1) * (yy - n1)
                if K * L * L + (xx - m1) * (xx - m2) == 0:
                    sol.append((xx, yy))
        ok &= sorted(sol) == sorted([(m1, n1), (m2, n2)])
    check(ok, '144: remark, a quadratic equation with exactly two solutions')

    # 145 (p. 88).
    check(all(len([x for x in range(1, m + 1)]) == m
              and all(x + (m - x + 1) == m + 1 for x in range(1, m + 1))
              for m in range(1, 60)), '145: x + y = m + 1, m solutions')
    R5 = PolynomialRing(ZZ, 'a, b, x0, y0, t')
    a, b, x0, y0, t = R5.gens()
    check(a * (x0 + b * t) + b * (y0 - a * t) == a * x0 + b * y0,
          '145: remark, solutions come in infinite families')

    # 146 (pp. 88-89).
    R = PolynomialRing(ZZ, 'x, y, m')
    x, y, m = R.gens()
    check(x**2 + y**2 + 2 * x * y - m * x - m * y - m - 1
          == (x + y - m - 1) * (x + y + 1), '146: factorization')
    check(all(len([(u, v) for u in range(1, mm + 2) for v in range(1, mm + 2)
                   if u * u + v * v + 2 * u * v - mm * u - mm * v
                   - mm - 1 == 0])
              == mm for mm in range(1, 41)), '146: m solutions, m <= 40')

    def nat_two_squares(n):
        return len([u for u in range(1, isqrt(n) + 1) if is_square(n - u * u)
                    and n - u * u > 0])
    check(all(nat_two_squares(2 * 5**(2 * k - 2)) == 2 * k - 1
              and nat_two_squares(5**(2 * k - 1)) == 2 * k
              for k in range(1, 9)), '146: remark, a_(2k-1), a_(2k), k <= 8')

    def lattice(A, B, rhs, r):
        # integer (x, y) with (A x - 1)^2 + (B y)^2 = rhs, |x|, |y| <= r
        return len([(u, v) for u in range(-r, r + 1) for v in range(-r, r + 1)
                    if (A * u - 1)**2 + (B * v)**2 == rhs])
    check(all(lattice(2, 2, 5**(k - 1), 3 + isqrt(5**(k - 1))) == 2 * k
              and lattice(3, 3, 5**(2 * k), 3 + 5**k // 3) == 2 * k + 1
              for k in range(1, 6)),
          '146: Schinzel circles with 2k, 2k + 1 lattice points, k <= 5')

    # 147 (p. 89).
    R = PolynomialRing(ZZ, 'x, y')
    x, y = R.gens()
    # The new pair satisfies the equation iff the old one does.
    check((2 * y + 3 * x - 1)**2 + (2 * y + 3 * x + 1)**2
          - (3 * y + 4 * x)**2 - 1
          == (x - 1)**2 + (x + 1)**2 - y**2 - 1, '147: identity')
    u, v, ok = 2, 3, True
    for _ in range(8):
        ok &= (u - 1)**2 + (u + 1)**2 == v * v + 1
        u, v = 2 * v + 3 * u, 3 * v + 4 * u
    check(ok, '147: chain from (2, 3)')


def solutions_148_to_153():
    T = PolynomialRing(ZZ, 't').gen()
    X = PolynomialRing(ZZ, 'x').gen()
    # 148 (p. 89).
    lhs = (T + 3)**3 + (T + 4)**3 + (T + 5)**3 - (T + 6)**3
    check(lhs == 2 * T * (T**2 + 9 * T + 21), '148: 2t(t^2 + 9t + 21)')
    refuted(lhs == 2 * T * (T**2 + 3 * T + 21), '148: printed 2t(t^2+3t+21)')
    check(9**2 - 4 * 21 < 0, '148: t^2 + 9t + 21 has no real root')
    check(X**3 + (X + 1)**3 + (X + 2)**3 - (X + 3)**3
          == 2 * (X - 3) * (X**2 + 3 * X + 3), '148: in x, root x = 3')
    U = PolynomialRing(QQ, 'u').gen()
    found = []
    for n in range(1, 401):
        f = sum((U + i)**3 for i in range(n)) - (U + n)**3
        found += [(n, r) for r, _ in f.roots(QQ) if r > 0]
    check(found == [(3, 3)], '148: remark, x/r = 3, n = 3 only (n <= 400)')

    # 149 (p. 89): T(m) = 1^3 + ... + m^3 as a polynomial.
    M = PolynomialRing(QQ, 'k').gen()

    def Tq(m):
        return (m * (m + 1) / 2)**2
    check(Tq(M) - Tq(M - 1) == M**3, '149: T(m) - T(m-1) = m^3')
    check(Tq(M - 1) - Tq(-M) == 0, '149: n = 2k - 1, x = -k, y = 0')
    check(Tq(M) - Tq(-M) == M**3, '149: n = 2k, x = -k, y = k')

    def S(x, n):
        return sum((x + i)**3 for i in range(1, n + 1))
    check(all(S(-k, 2 * k - 1) == 0 and S(-k, 2 * k) == k**3
              for k in range(1, 60)), '149: both families, k < 60')

    def Ti(m):
        return (m * (m + 1) // 2)**2
    check(S(-3, 8) == 6**3 and S(-11, 25) == 20**3, '149: n = 8, n = 25')
    check(Ti(1133 + 1000) - Ti(1133) == 16830**3, '149: n = 1000, x = 1133')
    refuted(icbrt(Ti(1333 + 1000) - Ti(1333)) is not None,
            '149: printed x = 1333 for n = 1000')
    cubes = [x for x in range(-2000, 5001)
             if icbrt(Ti(x + 1000) - Ti(x)) is not None]
    check(cubes == [-501, -500, 1133], '149: n = 1000, -2000 <= x <= 5000')

    # 150 (p. 89).
    f = sum((X + i)**3 for i in range(1, 5)) - (X + 5)**3
    check(f == 3 * X**3 + 15 * X**2 + 15 * X - 25, '150: the polynomial')
    check(all(f(r) % 3 != 0 for r in range(3)), '150: no root mod 3')

    # 151 (p. 90).
    g = sum((T + i)**3 for i in range(11, 15)) - (T + 20)**3
    check(g == 3 * T * (T**2 + 30 * T + 230), '151: 3t(t^2 + 30t + 230)')
    refuted(g == 3 * T * (T**2 + 40 * T + 230), '151: printed 40t')
    check(30**2 - 4 * 230 < 0, '151: no real (so no rational) root')
    check(11**3 + 12**3 + 13**3 + 14**3 == 20**3, '151: x = 10')

    # 152 (p. 90).
    R = PolynomialRing(ZZ, 'x, y')
    x, y = R.gens()
    check((2 * (2 * y + 1))**2 - (2 * x + 1)**2 - 3
          == 4 * (4 * y * (y + 1) - x * (x + 1)), '152: identity')
    check((4 * y + 2)**2 - (2 * x + 1)**2
          == (4 * y - 2 * x + 1) * (4 * y + 2 * x + 3), '152: factorization')
    check(not any(is_pronic(4 * v * (v + 1)) for v in range(1, 10**5 + 1)),
          '152: no natural solutions, y <= 10^5')
    s = PolynomialRing(QQ, 's').fraction_field().gen()
    xr, yr = (s - 3 / s - 2) / 4, (s + 3 / s - 4) / 8
    check(xr * (xr + 1) == 4 * yr * (yr + 1), '152: rational family')
    check(xr(9) == QQ(5) / 3 and yr(9) == QQ(2) / 3, '152: n = 2')
    vals = [(xr(QQ(3)**n), yr(QQ(3)**n)) for n in range(1, 41)]
    check(vals[0] == (0, 0) and all(p > 0 and q > 0 for p, q in vals[1:])
          and len({p for p, _ in vals}) == 40, '152: x, y > 0 for n > 1')

    # 153 (p. 90).
    R = PolynomialRing(ZZ, 'k, l')
    k, l = R.gens()
    check(2 * k - 1 == (2 * l**2 - k)**2 + (2 * l)**2 - (2 * l**2 - k + 1)**2,
          '153: odd identity')
    check(2 * k == (2 * l**2 + 2 * l - k)**2 + (2 * l + 1)**2
          - (2 * l**2 + 2 * l - k + 1)**2, '153: even identity')
    ok = True
    for n in range(-60, 61):
        kk = (n + 1) // 2 if n % 2 else n // 2
        for ll in range(max(1, kk + 1), max(1, kk + 1) + 6):
            if n % 2:
                xyz = (2 * ll**2 - kk, 2 * ll, 2 * ll**2 - kk + 1)
            else:
                xyz = (2 * ll**2 + 2 * ll - kk, 2 * ll + 1,
                       2 * ll**2 + 2 * ll - kk + 1)
            ok &= min(xyz) > 1 and xyz[0]**2 + xyz[1]**2 - xyz[2]**2 == n
    check(ok, '153: x, y, z > 1 for |n| <= 60, natural l > k')


def solutions_154_to_163():
    # 154 (p. 90).
    check([(3**n + 1) % 8 for n in range(1, 5)] == [4, 2, 4, 2]
          and 3**2 % 8 == 1, '154: 3^n + 1 = 4, 2 mod 8 (complete)')
    check([(m, n) for m in range(1, 401) for n in range(1, 251)
           if 2**m - 3**n == 1] == [(2, 1)], '154: only m = 2, n = 1')
    # 155 (p. 90).
    check(3**3 % 4 == 3 and 3**2 % 4 == 1, '155: 3^(2k+1) = 3 mod 4')
    check([(a, b) for a in range(1, 40) for b in range(a + 1, 40)
           if 2**b - 2**a == 2] == [(1, 2)], '155: powers of 2 at distance 2')
    check([(n, m) for n in range(1, 251) for m in range(1, 401)
           if 3**n - 2**m == 1] == [(1, 1), (2, 3)], '155: the two solutions')

    sq4 = {r * r % 4 for r in range(4)}

    def system_box(k, N=600):
        return [(x, y) for x in range(1, N + 1) for y in range(1, N + 1)
                if is_square(x * x + k * y * y)
                and is_square(k * x * x + y * y)]

    # 156 (p. 91): coprime x, y; squares mod 4.
    ok = all((x * x + 2 * y * y) % 4 not in sq4
             or (2 * x * x + y * y) % 4 not in sq4
             for x in range(4) for y in range(4) if x % 2 or y % 2)
    check(ok, '156: residues mod 4 (complete)')
    check(system_box(2) == [], '156: no solutions, x, y <= 600')

    # 157 (p. 91).
    R = PolynomialRing(ZZ, 'x, y')
    x, y = R.gens()
    check((2 * x + 1)**2 - 2 * y**2 + 1 == 2 * (x**2 + (x + 1)**2 - y**2),
          '157: equivalent equation')
    check((2 * (3 * x + 2 * y + 1) + 1)**2 - 2 * (4 * x + 3 * y + 2)**2
          == (2 * x + 1)**2 - 2 * y**2, '157: identity')
    u, v, chain = 3, 5, []
    for _ in range(6):
        chain.append((u, v))
        u, v = 3 * u + 2 * v + 1, 4 * u + 3 * v + 2
    check(all(a * a + (a + 1)**2 == b * b for a, b in chain)
          and chain[1] == (20, 29), '157: (3, 5) -> (20, 29) -> ...')

    # 158 (p. 91).
    check((2 * y)**2 - 3 * (2 * x + 1)**2 - 1
          == 4 * (y**2 - ((x + 1)**3 - x**3)), '158: equivalent equation')
    check((2 * (7 * y + 12 * x + 6))**2 - 3 * (2 * (4 * y + 7 * x + 3) + 1)**2
          == (2 * y)**2 - 3 * (2 * x + 1)**2, '158: identity')
    u, v, chain = 7, 13, []
    for _ in range(6):
        chain.append((u, v))
        u, v = 4 * v + 7 * u + 3, 7 * v + 12 * u + 6
    check(all((a + 1)**3 - a**3 == b * b for a, b in chain)
          and chain[1] == (104, 181), '158: (7, 13) -> (104, 181) -> ...')

    # 159 (p. 91).
    check(x**2 + 5 * y**2 + 5 * x**2 + y**2 == 6 * (x**2 + y**2), '159: sum')
    check(all((z * z + t * t) % 3 != 0 for z in range(3) for t in range(3)
              if z or t), '159: 3 | z^2 + t^2 only if 3 | z, t (complete)')
    check(system_box(5) == [], '159: no solutions, x, y <= 600')
    # 160 (p. 91).
    check(all((z * z + t * t) % 7 != 0 for z in range(7) for t in range(7)
              if z or t), '160: 7 | z^2 + t^2 only if 7 | z, t (complete)')
    check(system_box(6) == [], '160: no solutions, x, y <= 600')
    # 161 (p. 92).
    check(3**2 + 7 * 1**2 == 4**2 and 7 * 3**2 + 1**2 == 8**2,
          '161: 3, 1, 4, 8')

    # 162 (p. 92): Lebesgue, x^2 = y^3 + 7.
    sq8 = {r * r % 8 for r in range(8)}
    check(all((yy**3 + 7) % 8 not in sq8 for yy in range(0, 8, 2)),
          '162: y even gives 7 mod 8 (complete)')
    check(y**3 + 8 == (y + 2) * ((y - 1)**2 + 3), '162: y^3 + 2^3')
    check(all(((2 * kk)**2 + 3) % 4 == 3 for kk in range(4)),
          '162: (2k)^2 + 3 = 3 mod 4')
    check(all((a * a + 1) % p != 0 for p in range(3, 200, 4) if is_prime(p)
              for a in range(p)),
          '162: p = 4t + 3 never divides x^2 + 1, p < 200')
    E = EllipticCurve([0, 0, 0, 0, 7])
    check(E.rank(proof=True) == 0 and E.integral_points() == [],
          '162: y^2 = x^3 + 7 has no integral points')

    # 163 (p. 92).
    R = PolynomialRing(ZZ, 'c, y')
    c, yy = R.gens()
    check((2 * c)**3 + yy**3 == (yy + 2 * c) * ((yy - c)**2 + 3 * c**2),
          '163: factorization')
    check(all(cc * cc % 8 == 1 for cc in range(1, 8, 2)), '163: c^2 = 1 mod 8')
    check(all(((a - b)**2 + 3 * b * b) % 4 == 3
              for a in range(1, 4, 2) for b in range(1, 4, 2)),
          '163: y, c odd: (y - c)^2 + 3c^2 = 3 mod 4')
    check(all((8 * cc**3 + b**3 - 1) % 8 == 7 for cc in range(1, 8, 2)
              for b in range(0, 8, 2)), '163: y even: x^2 = -1 mod 8')
    ok = True
    for cc in range(1, 12, 2):
        E = EllipticCurve([0, 0, 0, 0, 8 * cc**3 - 1])
        E.rank(proof=True)
        ok &= E.integral_points() == []
    check(ok, '163: x^2 = y^3 + (2c)^3 - 1, c = 1, 3, ..., 11: no points')


def solutions_164_to_170():
    # 164 (p. 92): t (x z - 1) = z + x^2.
    sols = []
    for z in range(1, 601):
        for x in range(1, z + 1):
            num, den = z + x * x, x * z - 1
            if den > 0 and num % den == 0:
                t = num // den
                y = z * t - x
                if t >= z and y >= x and x + y == z * t and z + t == x * y:
                    sols.append((x, y, z, t))
    check(sols == [(1, 5, 2, 3), (2, 2, 2, 2)], '164: z <= 600 (t exact)')
    def meissner(x, y, z, t):
        return x + y == z * t and z + t == x * y
    ys = range(-50, 51)
    refuted(all(meissner(0, v, 0, v) for v in ys),
            '164: printed Browkin family x = z = 0, t = y (only y = 0)')
    check([v for v in ys if meissner(0, v, 0, v)] == [0],
          '164: x = z = 0, t = y is a solution only for y = 0')
    check(all(meissner(-v, v, 0, -v * v) for v in ys),
          '164: x = -y, z = 0, t = -y^2')
    # With z = 0 the second equation forces t = x y.
    check([(x0, v, x0 * v) for v in ys for x0 in range(-60, 61)
           if meissner(x0, v, 0, x0 * v)]
          == [(-v, v, -v * v) for v in ys], '164: the only family with z = 0')
    check(all(meissner(-1, v, 1 - v, -1) for v in ys),
          '164: Makowski, x = t = -1, z = 1 - y')

    # 165 (p. 93).
    ok = True
    for n in range(3, 201):
        xs = [1] * (n - 2) + [2, n]
        prod = 1
        for v in xs:
            prod *= v
        ok &= sum(xs) == prod
    check(ok and 2 + 2 == 2 * 2 and 1 + 1 + 1 + 3 + 3 == 9 == 3 * 3,
          '165: n <= 200; (2, 2); (1, 1, 1, 3, 3)')

    # 166 (p. 93): every solution with a <= 2000 obeys the printed bounds.
    A, ok, cnt = 2000, True, 0
    for n in range(2, 8):
        x = 2
        while x**n - (x - 1)**n <= A:
            for y in range(1, x):
                a = x**n - y**n
                if a <= A:
                    cnt += 1
                    if n % 2:
                        ok &= x**(n - 1) + y**(n - 1) < a
                    else:
                        ok &= x**(n // 2) + y**(n // 2) <= a \
                            and x**(n // 2) < a and y**(n // 2) < a
            x += 1
    check(ok and cnt > 1000, '166: bounds, a <= 2000, 2 <= n <= 7')

    # 167 (p. 93).
    R = PolynomialRing(ZZ, 'P, x, y')
    P, x, y = R.gens()
    check(P**2 * (2 * y + 1)**2 - (2 * x + 1)**2 - (P**2 - 1)
          == 4 * (P**2 * y * (y + 1) - x * (x + 1)), '167: identity')
    check((P * (2 * y + 1) + (2 * x + 1)) * (P * (2 * y + 1) - (2 * x + 1))
          == P**2 * (2 * y + 1)**2 - (2 * x + 1)**2, '167: factorization')
    Qs = sorted({p**(2 * e) for p in range(2, 101) if is_prime(p)
                 for e in range(1, 7) if p**(2 * e) <= 10**4})
    check(not any(v * (v + 1) % q == 0 and is_pronic(v * (v + 1) // q)
                  for q in Qs for v in range(1, 10**4 + 1)),
          '167: no solutions, p^(2n) <= 10^4, x <= 10^4')
    check(8 * 9 == 36 * 1 * 2, '167: x(x+1) = 6^2 y(y+1) at (8, 1)')

    # 168 (p. 93): y^2 + y = x^3 + 3x^2 + 2x.
    E = EllipticCurve([0, 3, 1, 2, 0])
    check(E.rank(proof=True) == 1, '168: rank 1 (proved)')
    pts = sorted(tuple(Pt.xy()) for Pt in E.integral_points(both_signs=True))
    check([q for q in pts if q[0] > 0 and q[1] > 0] == [(1, 2), (5, 14)],
          '168: natural solutions (1, 2), (5, 14) only (Mordell)')
    check(2 * 3 == 1 * 2 * 3 and 14 * 15 == 5 * 6 * 7, '168: 6 and 210')

    # 169 (p. 93).
    R = PolynomialRing(ZZ, 'x, y')
    x, y = R.gens()
    check((x - 2 * y)**2 - 2 * (x - y)**2 == -(x**2 - 2 * y**2), '169')

    # 170 a) (p. 93).
    R = PolynomialRing(ZZ, 'm, n, D')
    m, n, D = R.gens()
    check((m**2 + D * n**2)**2 - D * (2 * m * n)**2 == (m**2 - D * n**2)**2,
          '170: identity')
    ok = True
    for d in range(-20, 21):
        for nn in range(1, 6):
            ms = [mm for mm in range(1, 200) if mm * mm > abs(d) * nn * nn][:3]
            for mm in ms:
                xx, yy, zz = mm**2 + d * nn**2, 2 * mm * nn, mm**2 - d * nn**2
                ok &= min(xx, yy, zz) > 0 and xx**2 - d * yy**2 == zz**2
    check(ok, '170: m^2 > |D| n^2 gives natural x, y, z, |D| <= 20')
    refuted(all(mm**2 + d * nn**2 > 0 for d in [-1] for nn in [1] for mm in [1]
                if mm * mm > d * nn * nn),
            '170: printed m^2 > D n^2 (D = -1, m = n = 1 gives x = 0)')
    # 170 b) and the remark (p. 94).
    N = PolynomialRing(ZZ, 'n').gen()
    check(1 + (2 * N)**2 + (2 * N**2)**2 == (2 * N**2 + 1)**2, '170 b)')
    check(1 + 4**2 + 8**2 == 9**2 and 1 + 6**2 + 18**2 == 19**2,
          '170 b): examples')
    R = PolynomialRing(QQ, 'k, x')
    k, x = R.gens()
    check(k + x**2 + ((k + x**2 - 1) / 2)**2 == ((k + x**2 + 1) / 2)**2,
          '170: remark identity')
    ok = True
    for kk in range(-30, 31):
        for xx in range(abs(kk) + 2, abs(kk) + 14):
            if (xx - kk) % 2:
                yy, zz = (kk + xx * xx - 1) // 2, (kk + xx * xx + 1) // 2
                ok &= yy > 0 and kk + xx * xx + yy * yy == zz * zz
    check(ok, '170: remark, |k| <= 30')


def solutions_171_to_177():
    # 171 (p. 94).
    F5 = 2**32 + 1
    check(F5 == 641 * 6700417 and is_prime(641) and is_prime(6700417),
          '171: F_5 = 641 * 6700417')
    sols = [(d - 1, F5 // d - 1) for d in ZZ(F5).divisors()
            if 1 < d and d * d <= F5]
    check(sols == [(640, 6700416)], '171: the only solution x = 640')
    # Not in the book: the remark's equations are settled now.
    M101 = 2**101 - 1
    p1, p2 = 7432339208719, 341117531003194129
    check(M101 == p1 * p2 and is_prime(p1) and is_prime(p2),
          '171: 2^101 - 1 = 7432339208719 * 341117531003194129')
    x0, y0 = p1 - 1, p2 - 1
    check(x0 * y0 + x0 + y0 + 2 == 2**101,
          '171: x y + x + y + 2 = 2^101, x = 7432339208718 (not in the book)')
    q = 31065037602817
    check(is_prime(q) and power_mod(2, 2**17, q) == q - 1
          and q == 59251857 * 2**19 + 1,
          '171: 31065037602817 | 2^(2^17) + 1 (not in the book)')
    F17 = ZZ(2)**(2**17) + 1
    x1, y1 = q - 1, F17 // q - 1
    check(F17 % q == 0 and x1 * y1 + x1 + y1 == ZZ(2)**(2**17) and y1 > x1,
          '171: x y + x + y = 2^(2^17) is solvable (not in the book)')

    # 172 (p. 94).
    check(all((xx * xx - 2 * yy * yy) % 8 != 3 for xx in range(8)
              for yy in range(8)), '172: x^2 - 2y^2 = 3 mod 8 impossible')
    check({(3 + 2 * yy * yy) % 8 for yy in range(0, 8, 2)} == {3}
          and {(3 + 8 * k * k + 8 * k + 2) % 8 for k in range(8)} == {5},
          '172: residues 3 (y even) and 5 (y odd)')

    # 173 (p. 94).
    X = PolynomialRing(ZZ, 'x').gen()
    check(X * (X + 1) * (X + 2) * (X + 3) + 1 == (X**2 + 3 * X + 1)**2, '173')

    # 174 (pp. 94-95).
    R = PolynomialRing(ZZ, 'x, y, z')
    x, y, z = R.gens()
    check((2 * x + 1)**2 + (2 * y + 1)**2 + (2 * z + 1)**2 - 7
          == 4 * (x**2 + y**2 + z**2 + x + y + z - 1), '174: equivalence')
    sq8 = {r * r % 8 for r in range(8)}
    check(all((a + b + c) % 8 != 7 for a in sq8 for b in sq8 for c in sq8),
          '174: no three squares sum to 7 mod 8')
    check(all(a % 2 == b % 2 == c % 2 == 0 for a in range(4) for b in range(4)
              for c in range(4) if (a * a + b * b + c * c) % 4 == 0),
          '174: 4 | a^2 + b^2 + c^2 only if a, b, c even')
    check(DiagonalQuadraticForm(ZZ, [1, 1, 1, -7]).is_anisotropic(2),
          '174: x^2 + y^2 + z^2 - 7w^2 anisotropic over Q_2')

    # 175 (p. 95): Euler.
    R = PolynomialRing(ZZ, 'x, y, z')
    x, y, z = R.gens()
    check((4 * x - 1) * (4 * y - 1) - ((2 * z)**2 + 1)
          == 4 * (4 * x * y - x - y - z**2), '175: (4x-1)(4y-1)')
    check(not any(is_square(4 * a * b - a - b) for a in range(1, 401)
                  for b in range(a, 401)), '175: no natural solutions <= 400')
    N = PolynomialRing(ZZ, 'n').gen()
    xn, yn, zn = -1, -5 * N**2 - 2 * N, -5 * N - 1
    check(4 * xn * yn - xn - yn == zn**2, '175: x = -1, y = -5n^2 - 2n')

    # 176 (p. 95).
    R = PolynomialRing(ZZ, 'm, x, y, D')
    m, x, y, D = R.gens()
    check((2 * m**2 + 1)**2 - (m**2 + 1) * (2 * m)**2 == 1, '176: base')
    check((x**2 + D * y**2)**2 - D * (2 * x * y)**2 == (x**2 - D * y**2)**2,
          '176: identity')
    check([mm * mm + 1 for mm in range(1, 10)]
          == [2, 5, 10, 17, 26, 37, 50, 65, 82], '176: the printed D')
    ok = True
    for mm in range(1, 10):
        d, u, v = mm * mm + 1, 2 * mm * mm + 1, 2 * mm
        for _ in range(3):
            ok &= u * u - d * v * v == 1
            u, v = u * u + d * v * v, 2 * u * v
    check(ok, '176: iterates for m <= 9')

    # 177 (pp. 95-97): y^2 = x^3 + (x + 4)^2 = x^3 + x^2 + 8x + 16.
    E = EllipticCurve([0, 1, 0, 8, 16])
    check(E.rank(proof=True) == 0, '177: rank 0 (proved)')
    tors = sorted(tuple(Pt) for Pt in E.torsion_points())
    check(tors == [(0, -4, 1), (0, 1, 0), (0, 4, 1)],
          '177: E(Q) = {O, (0, 4), (0, -4)}: x = 0, y = +-4 only')
    check(y**2 - (x + 4)**2 == (y - x - 4) * (y + x + 4),
          '177: x^3 = (y - x - 4)(y + x + 4)')
    R2 = PolynomialRing(ZZ, 'a, b')
    a, b = R2.gens()
    check(b**3 - a**3 == (b - a) * ((b - a)**2 + 3 * a * b), '177: b^3 - a^3')
    check(b**2 + a * b + a**2 == (b + a)**2 - a * b, '177: (b+a)^2 - ab')
    check(7**3 + 11**2 == 464 and not is_square(464), '177: x = 7, 464')
    T = PolynomialRing(ZZ, 't').gen()
    check((T**3 + 2 * T + 7).roots(ZZ) == [], '177: t^3 + 2t + 7 = 0')
    check(all((2 * xx + 8) % 16 == 8 for xx in range(-256, 257, 8)),
          '177: 8 | x gives 2x + 8 = 8 mod 16, so 16 does not divide d')


def solutions_178_to_185():
    R = PolynomialRing(QQ, 'X, Y, Z')
    X, Y, Z = R.gens()
    trivial = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]

    def cyc(m):
        return X**2 * Z + Y**2 * X + Z**2 * Y - m * X * Y * Z

    # 178 (p. 97).
    vals = set()
    rng = [v for v in range(-25, 26) if v]
    for x in rng:
        for y in rng:
            if gcd(x, y) != 1:
                continue
            for z in rng:
                if gcd(x, z) == 1 and gcd(y, z) == 1:
                    s = Fraction(x, y) + Fraction(y, z) + Fraction(z, x)
                    if s.denominator == 1 and s > 0:
                        vals.add((int(s), x, y, z))
    check(vals == {(3, 1, 1, 1), (3, -1, -1, -1)},
          '178: only m = 3, x = y = z = +-1 (|x|, |y|, |z| <= 25)')
    check(Fraction(1, 1) + Fraction(1, -1) + Fraction(-1, 1) == -1,
          '178: mixed signs give m = -1')

    # 179 (pp. 97-98) and the remark: no solutions in nonzero integers.
    check(all(cyc(1)(*p) == 0 for p in trivial), '179: three trivial points')
    check(cubic_points(cyc(1), [1, 0, 0]) == (0, 3),
          '179: remark, x/y + y/z + z/x = 1 only at the trivial points')
    # 180 (pp. 98-99).
    U = PolynomialRing(QQ, 'u, v, w')
    u, v, w = U.gens()
    check(u**3 + v**3 + w**3 - 3 * u * v * w == QQ(1) / 2 * (u + v + w)
          * ((u - v)**2 + (v - w)**2 + (w - u)**2), '180: lemma identity')
    check(cubic_points(cyc(2), [1, 0, 0]) == (0, 3),
          '180: x/y + y/z + z/x = 2: no nonzero integer solutions')

    # 181 (p. 99).
    check(Curve(cyc(3)).is_singular() and all(
        d(1, 1, 1) == 0 for d in [cyc(3).derivative(V) for V in (X, Y, Z)]),
          '181: the cubic for m = 3 is singular at (1 : 1 : 1)')
    sols = [(x, y, z) for x in range(1, 41) for y in range(1, 41)
            for z in range(1, 41) if x * x * z + y * y * x + z * z * y
            == 3 * x * y * z]
    check(sols == [(x, x, x) for x in range(1, 41)], '181: x = y = z (<= 40)')
    check(Fraction(1, 2) + Fraction(2, 4) + Fraction(4, 1) == 5,
          '181: remark, m = 5: 1, 2, 4')
    check(Fraction(2, 12) + Fraction(12, 9) + Fraction(9, 2) == 6,
          '181: remark, m = 6: 2, 12, 9')
    # Not in the book: m = 4 has only the trivial points (settles the remark).
    check(all(cyc(4)(*p) == 0 for p in trivial)
          and cubic_points(cyc(4), [1, 0, 0]) == (0, 3),
          '181: x/y + y/z + z/x = 4 has no nonzero integer solutions')

    # 182 (pp. 99-100).
    F = R.fraction_field()
    x, y, z = F(X), F(Y), F(Z)
    check(x**2 * y / (y**2 * z) == x**3 / (x * y * z)
          and y**2 * z / (z**2 * x) == y**3 / (x * y * z)
          and z**2 * x / (x**2 * y) == z**3 / (x * y * z),
          '182: Schinzel substitution')

    def cubes(m):
        return X**3 + Y**3 + Z**3 - m * X * Y * Z
    triv = [(1, -1, 0), (1, 0, -1), (0, 1, -1)]
    for mm in (1, 2):
        check(all(cubes(mm)(*p) == 0 for p in triv)
              and cubic_points(cubes(mm), [1, -1, 0]) == (0, 3),
              '182: m = %d: no nonzero integer solutions' % mm)
    check(cubes(3) == (X + Y + Z) * ((X - Y)**2 + (Y - Z)**2 + (Z - X)**2) / 2,
          '182: m = 3 factors, natural solutions x = y = z')

    # 183 (p. 100).
    V = PolynomialRing(QQ, 'u, v, w').fraction_field()
    u, v, w = V.gens()
    xx, yy, zz = u**2 * v, v**2 * w, w**2 * u
    check(xx / yy + yy / zz - zz / xx == (u**3 + v**3 - w**3) / (u * v * w),
          '183: T_1 gives T_2')
    check(x / y + y / z - z / x
          == (x**2 * z + y**2 * x - z**2 * y) / (x * y * z)
          and (x**2 * z) * (y**2 * x) * (z**2 * y) == (x * y * z)**3,
          '183: a b (a + b) = (x y z)^3')

    # 184 (pp. 100-101).
    n = PolynomialRing(QQ, 'n').fraction_field().gen()
    a1, a2, a3, a4 = -n**2, n**2 * (n**2 - 1), (n**2 - 1)**2, -n * (n**2 - 1)
    check(a1 / a2 + a2 / a3 + a3 / a4 + a4 / a1 == 1, '184: the family')
    check(all(all(f(k) != 0 for f in (a1, a2, a3, a4)) for k in range(2, 50)),
          '184: nonzero for n > 1')
    st = [(p, q, r, s) for p in range(1, 9) for q in range(1, 9)
          for r in range(1, 9) for s in range(1, 9)]
    check(all(Fraction(p, q) + Fraction(q, r) + Fraction(r, s) + Fraction(s, p)
              > 1 for p, q, r, s in st), '184: natural values > 1 (<= 8)')

    # 185 (pp. 101-102).
    W = PolynomialRing(ZZ, 'a, c')
    a, c = W.gens()
    check((a + c)**2 - 4 * a * c == (a - c)**2, '185: (u + v)^2 - 4uv')
    # The second inequality of the lemma is not strict (a = c, b = d).
    a_, b_, c_, d_ = 1, 2, 1, 2
    check(4**2 * (a_ + c_)**2 * (b_ + d_)**2 >= 4**4 * a_ * b_ * c_ * d_
          and (a_ + b_ + c_ + d_)**4 > 4**2 * (a_ + c_)**2 * (b_ + d_)**2,
          '185: corrected >= 4^4 abcd, and the first inequality strict')
    refuted(4**2 * (a_ + c_)**2 * (b_ + d_)**2 > 4**4 * a_ * b_ * c_ * d_,
            '185: printed strict 4^2(a+c)^2(b+d)^2 > 4^4 abcd (a=c=1, b=d=2)')
    ok = True
    for p, q, r, s in st:
        val = Fraction(p, q) + Fraction(q, r) + Fraction(r, s) + Fraction(s, p)
        ok &= val >= 4 and (val == 4) == (p == q == r == s)
    check(ok, '185: value >= 4, = 4 iff x = y = z = t (<= 8)')


def solutions_186_to_190():
    # 186 (pp. 102-104).
    sols = unit_fraction_solutions(Fraction(1), 4, 1, False)
    printed = [(2, 3, 7, 42), (2, 3, 8, 24), (2, 3, 9, 18), (2, 3, 10, 15),
               (2, 3, 12, 12), (2, 4, 5, 20), (2, 4, 6, 12), (2, 4, 8, 8),
               (2, 5, 5, 10), (2, 6, 6, 6), (3, 3, 4, 12), (3, 3, 6, 6),
               (3, 4, 4, 6), (4, 4, 4, 4)]
    check(sols == printed, '186: the 14 solutions (complete)')
    half = unit_fraction_solutions(Fraction(1, 2), 3, 1, False)
    check(half == [(3, 7, 42), (3, 8, 24), (3, 9, 18), (3, 10, 15),
                   (3, 12, 12),
                   (4, 5, 20), (4, 6, 12), (4, 8, 8), (5, 5, 10), (6, 6, 6)],
          '186: the 10 solutions of 1/y + 1/z + 1/t = 1/2')
    F = Fraction
    check(F(1, 6) - F(1, 11) == F(5, 66) and F(1, 4) - F(1, 7) == F(3, 28)
          and F(3, 10) - F(1, 6) == F(2, 15) and 1 / (F(1, 3) - F(1, 5))
          == F(15, 2) and F(2, 3) - F(1, 4) == F(5, 12),
          '186: the non-solutions 5/66, 3/28, 2/15, 15/2')
    check(F(4, 5) < 1, '186: x <= 4')

    # 187 (pp. 104-105): finitely many, counted for s <= 4.
    check([len(unit_fraction_solutions(F(1), s, 1, False))
           for s in range(1, 5)] == [1, 1, 3, 14],
          '187: 1, 1, 3, 14 solutions for s = 1, ..., 4')

    # 188 (pp. 105-106).
    dist = {s: unit_fraction_solutions(F(1), s, 2, True) for s in (3, 4, 5)}
    check([len(dist[s]) for s in (3, 4, 5)] == [1, 6, 72]
          and dist[3] == [(2, 3, 6)], '188: l_3 = 1, l_4 = 6, l_5 = 72')
    check(F(1, 3) + F(1, 4) + F(1, 5) < 1 and F(1, 2) + F(1, 4) + F(1, 5) < 1,
          '188: bounds for s = 3')
    doubled = {s: {(2,) + tuple(2 * v for v in sol) for sol in dist[s]}
               for s in (3, 4)}
    check(doubled[3] <= set(dist[4]) and doubled[4] <= set(dist[5])
          and len(doubled[4]) == 6, '188: t = (2, 2x_1, ..., 2x_s)')
    check((2, 3, 7, 42) in dist[4] and (2, 3, 8, 24) in dist[4],
          '188: l_4 > 1 by 2, 3, 7, 42 and 2, 3, 8, 24')
    extra = {(2, 3) + tuple(6 * v for v in sol) for sol in dist[3]}
    check(extra <= set(dist[5]) and not (extra & doubled[4])
          and len(extra | doubled[4]) == len(dist[4]) + 1,
          '188: (2, 3, 6x_1, ...) is new, l_5 >= l_4 + 1')

    # 189 (pp. 106-107): triangular numbers.
    def t(n):
        return n * (n + 1) // 2

    def triangular(s):
        if s == 1:
            return [1]
        if s == 3:
            return [2] * 3
        if s == 4:
            return [2, 2, 3, 3]
        if s % 2:
            k = (s + 1) // 2
            return list(range(2, k)) + [k] * (k + 1)
        k = s // 2
        if k == 3:
            return [3] * 6
        return [3, 3] + list(range(3, k)) + [k] * (k + 1)
    check(all(len(triangular(s)) == s
              and sum(F(1, t(n)) for n in triangular(s)) == 1
              for s in range(1, 81) if s != 2), '189: s <= 80, s != 2')
    check(not any(F(1, t(p)) + F(1, t(q)) == 1 for p in range(1, 60)
                  for q in range(p, 60)) and F(1, 3) + F(1, 3) < 1,
          '189: s = 2 impossible')
    k = PolynomialRing(QQ, 'k').fraction_field().gen()
    check(1 / (k * (k + 1) / 2) == 2 * (1 / k - 1 / (k + 1)), '190: 1/t_k')
    # 190 (p. 107).
    check(all(sum(F(1, t(j)) for j in range(n, 2 * n)) == F(1, n)
              for n in range(1, 301)), '190: 1/n, n <= 300')


def solutions_191_to_198():
    F = Fraction
    # 191 (p. 107).
    check(square_unit_solutions(F(1), 4, 1) == [(2, 2, 2, 2)],
          '191: only 2, 2, 2, 2 (complete)')
    check(F(1, 9) + F(3, 4) == F(31, 36) < 1, '191: 31/36')

    # 192 (pp. 107-108).
    check([len(square_unit_solutions(F(1), s, 1)) for s in (1, 2, 3, 5)]
          == [1, 0, 0, 0], '192: s = 1 only x_1 = 1; none for s = 2, 3, 5')
    check(F(5, 9) < 1 and F(4, 9) < F(3, 4) and F(3, 9) < F(1, 2)
          and F(3, 4) - F(1, 4) == F(1, 2), '192: the bounds for s = 5')
    check(square_unit_solutions(F(1, 4), 2, 2) == [],
          '192: 1/x_4^2 + 1/x_5^2 = 1/4 has no solutions')

    def sq(xs):
        return sum(F(1, v * v) for v in xs)
    base = {4: [2] * 4, 6: [2, 2, 2, 3, 3, 6], 7: [2, 2, 2, 4, 4, 4, 4],
            8: [2, 2, 2, 3, 3, 7, 14, 21]}
    check(all(sq(v) == 1 for v in base.values()), '192: s = 4, 6, 7, 8')
    sols = dict(base)
    for s in range(6, 40):
        if s + 3 not in sols:
            prev = sols[s]
            sols[s + 3] = prev[:-1] + [2 * prev[-1]] * 4
    check(all(len(sols[s]) == s and sq(sols[s]) == 1 for s in range(6, 43)),
          '192: the step s -> s + 3 gives every s from 6 to 42')

    # 193 (pp. 108-109).
    check(F(1, 144) == F(1, 225) + F(1, 400), '193: 1/12^2 = 1/15^2 + 1/20^2')
    xs, ok = [12, 15, 20], True
    for s in range(2, 11):
        ok &= sq(xs[1:]) == F(1, xs[0]**2) and len(set(xs)) == len(xs) \
            and xs[0] < min(xs[1:])
        xs = [12 * xs[0]] + [20 * v for v in xs[1:]] + [15 * xs[0]]
    check(ok, '193: induction run, s = 2, ..., 10')
    check(F(1, 144) < F(2, 225), '193: 1/(12^2 x_0^2) < 2/(15^2 x_0^2)')

    # 194 (p. 109).
    check(all(sum(F(1, j * j) for j in range(2, n + 2)) < 1 - F(1, n + 1)
              for n in range(1, 201)), '194: the bound, n <= 200')

    # 195 (p. 110).
    twelve = [2, 3, 4, 6, 7, 9, 12, 14, 21, 36, 45, 60]
    check(sq(twelve) == F(1, 2), '195: twelve terms')
    check(sq([7, 14, 21]) == F(1, 36) and sq([45, 60]) == F(1, 36**2),
          '195: the printed checks')
    check(sq([2, 3, 4, 5, 7, 12, 15, 20, 28, 35]) == F(1, 2),
          '195: ten terms (not in the book)')

    # 196 (pp. 110-111).
    ok = True
    for m in range(1, 7):
        ok &= 2**m * F(1, 2**m) == 1
        ok &= all(F(1, tt**m) == a**m * F(1, (a * tt)**m)
                  for a in range(1, 6) for tt in range(1, 6))
        if m > 1:
            ok &= gcd(2**m - 1, (2**m - 1)**m - 1) == 1
    check(ok, '196: s = 2^m, the step identity, coprimality (m <= 6)')
    ok = True
    for a in range(1, 16):
        for b in range(1, 16):
            if gcd(a, b) == 1:
                rep = {a * x + b * y for x in range(1, 3 * b + 2)
                       for y in range(1, 3 * a + 2)}
                ok &= all(n in rep for n in range(a * b + 1, 2 * a * b + 1)) \
                    and a * b not in rep
    check(ok, '196: footnote, n > ab is ax + by, x, y >= 1 (a, b <= 15)')
    for m in (2, 3):
        p, q = 2**m - 1, (2**m - 1)**m - 1
        bound = 2**m + p * q
        reach = {2**m + p * k + q * l for k in range(1, q + 300)
                 for l in range(1, p + 300)}
        check(all(s in reach for s in range(bound + 1, bound + 500)),
              '196: every s > %d is reached for m = %d' % (bound, m))
    xs = [2] * 4
    for a in (2, 3, 3, 2):
        xs = xs[:-1] + [a * xs[-1]] * a**2
    check(len(xs) == 4 + 3 + 8 + 8 + 3 and sum(F(1, v * v) for v in xs) == 1,
          '196: m = 2, a run of steps')

    # 197 (p. 111).
    xs, ok = [15, 20, 12], True
    for s in range(2, 12):
        ok &= sq(xs[:-1]) == F(1, xs[-1]**2)
        xs = [12 * v for v in xs[:-2]] + [15 * xs[-2], 20 * xs[-2],
                                         12 * xs[-1]]
    check(ok and sq([1]) == F(1, 1), '197: s = 1, 2 and the induction run')

    # 198 (pp. 111-112).
    def cu(xs):
        return sum(F(1, v**3) for v in xs)
    check(3**3 + 4**3 + 5**3 == 6**3 and cu([12, 15, 20]) == F(1, 1000),
          '198: s = 3')
    check(1 + 5**3 + 7**3 + 12**3 == 13**3
          and cu([5 * 7 * 13, 5 * 12 * 13, 7 * 12 * 13, 5 * 7 * 12 * 13])
          == F(1, (5 * 7 * 12)**3), '198: s = 4')
    ok = True
    for start in ([12, 15, 20, 10],
                  [5 * 7 * 13, 5 * 12 * 13, 7 * 12 * 13, 5 * 7 * 12 * 13,
                   5 * 7 * 12]):
        xs = start
        for _ in range(5):
            ok &= cu(xs[:-1]) == F(1, xs[-1]**3)
            ts = xs[-2]
            xs = [10 * v for v in xs[:-2]] + [12 * ts, 15 * ts, 20 * ts,
                                              10 * xs[-1]]
    check(ok, '198: the step s -> s + 2 (s up to 13)')


def solutions_199_to_201():
    # 199 (p. 112).
    R = PolynomialRing(ZZ, 'x, y, z')
    x, y, z = R.gens()
    check((x + y + z)**3 - (x**3 + y**3 + z**3)
          == 3 * (x + y) * (x + z) * (y + z), '199: identity')
    divs = [d for d in range(-8, 9) if d and 8 % d == 0]
    abc = sorted({(a, b, 8 // (a * b)) for a in divs for b in divs
                  if 8 % (a * b) == 0 and a + b + 8 // (a * b) == 6})
    sols = sorted((3 - a, 3 - b, 3 - c) for a, b, c in abc)
    check(sols == sorted([(1, 1, 1), (-5, 4, 4), (4, -5, 4), (4, 4, -5)]),
          '199: the four solutions (complete case analysis)')
    box = sorted((a, b, 3 - a - b) for a in range(-300, 301)
                 for b in range(-300, 301)
                 if a**3 + b**3 + (3 - a - b)**3 == 3)
    check(box == sols, '199: no others with |x|, |y| <= 300')
    # Not in the book: a third representation of 3 (Booker, Sutherland).
    u, v, w = (569936821221962380720, -569936821113563493509,
               -472715493453327032)
    check(u**3 + v**3 + w**3 == 3 and u + v + w != 3,
          '199: Booker-Sutherland solution of x^3 + y^3 + z^3 = 3')

    # 200 (p. 113).
    rep = {}
    for n in range(1, 3001):
        rep[n] = [(a, (n - 3 * a) // 5) for a in range(1, n // 3 + 1)
                  if (n - 3 * a) % 5 == 0 and n - 3 * a > 0]
    check([n for n in range(1, 3001) if not rep[n]]
          == [1, 2, 3, 4, 5, 6, 7, 9, 10, 12, 15], '200: exceptional n')
    check(all((k - 5, 3) in rep[3 * k] for k in range(6, 1000))
          and all((k - 3, 2) in rep[3 * k + 1] for k in range(4, 999))
          and all((k - 1, 1) in rep[3 * k + 2] for k in range(2, 999))
          and (1, 1) in rep[8], '200: the three formulas, n = 8')
    check(all(len(rep[n]) > m for m in range(1, 60)
              for n in range(40 * m + 1, min(40 * m + 300, 3000) + 1)),
          '200: more than m solutions for n > 40m (m < 60, n <= 3000)')

    # 201 (pp. 113-114).
    def is_power(v, n):
        if n == 1:
            return v == 1
        while v % n == 0:
            v //= n
        return v == 1
    a_sols = [(n, xx, yy) for n in range(1, 21) for xx in range(1, 26)
              for yy in range(xx, 26) if is_power(n**xx + n**yy, n)]
    check(a_sols == [(2, xx, xx) for xx in range(1, 26)]
          and all(2**xx + 2**xx == 2**(xx + 1) for xx in range(1, 26)),
          '201 a): n = 2, y = x, z = x + 1 (n <= 20, x, y <= 25)')
    b_sols = [(n, xx, yy, zz) for n in range(1, 13) for xx in range(1, 16)
              for yy in range(xx, 16) for zz in range(yy, 16)
              if is_power(n**xx + n**yy + n**zz, n)]
    check(b_sols == sorted([(2, xx, xx, xx + 1) for xx in range(1, 15)]
                           + [(3, xx, xx, xx) for xx in range(1, 16)]),
          '201 b): n = 2: x, x, x + 1; n = 3: x, x, x (n <= 12, exp <= 15)')
    check(all(2**xx + 2**xx + 2**(xx + 1) == 2**(xx + 2)
              and 3**xx * 3 == 3**(xx + 1) for xx in range(1, 30)),
          '201 b): the two families')
    check(not any(is_power(4**xx + 4**yy + 4**zz, 4) for xx in range(1, 41)
                  for yy in range(xx, 41) for zz in range(yy, 41)),
          '201 c): 4^x + 4^y + 4^z = 4^t impossible (exponents <= 40)')
    # Not in the book: Euler's conjecture for fourth powers is false.
    check(2682440**4 + 15365639**4 + 18796760**4 == 20615673**4,
          '201: Elkies 1988 (not in the book)')
    check(95800**4 + 217519**4 + 414560**4 == 422481**4,
          '201: Frye 1988 (not in the book)')


def main():
    solutions_142_to_147()
    solutions_148_to_153()
    solutions_154_to_163()
    solutions_164_to_170()
    solutions_171_to_177()
    solutions_178_to_185()
    solutions_186_to_190()
    solutions_191_to_198()
    solutions_199_to_201()
    print('ok diophantine: %d checks' % COUNT[0])


if __name__ == '__main__':
    main()
