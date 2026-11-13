"""Exact checks of section III: problems and solutions 54-75 (Sage).

Run: sage -python checks/sage/progressions.py (plain asserts; do not use -O).
The last line of the output is "ok progressions: N checks".

Book: W. Sierpinski, 250 problems in elementary number theory, Russian
translation (Moscow, Prosveshchenie, 1968).  Pages are the printed pages of
that edition: problems 54-75 on pp. 19-21, solutions 54-75 on pp. 55-63.
Expected values are the book's, written below as literals read off the
printed text (identities, residues, factorizations, examples, answers); our
Typst source is not parsed.  Where the book is wrong the printed reading is
kept as a refuted check (`refuted`: the printed reading must fail) next to
the corrected one.

What is checked, by solution (page of the solution):

54 (55)  the identity l(m!k+1) - k(m!l+1) = l - k in Z[M, k, l]; the m
         numbers m!k + 1 pairwise coprime for m <= 12.
55 (55)  v_2(2^k t + 2^(k-1)) = k - 1 and k | d(n) for k <= 12, t <= 200.
56 (55-56)  the three products and the difference in Z[x]; the remark: 4x(x+1)+1
         = (2x+1)^2 in Z[x] and no four distinct squares <= 600^2 in
         arithmetic progression (Fermat's theorem only illustrated); the
         geometric progressions of triangular numbers, with t_119 = 35*204
         (printed t_84 refuted) and n(n+1)/2 = 7140 only for n = 119.
57 (56)  (b+r)^2 - (b-r)^2 - b^2 = b(4r - b) in Z[b, r]; all right triangles
         with sides in progression and hypotenuse <= 1000 are multiples of
         3, 4, 5.
58 (56)  parity of t_n by n mod 4 and t_n mod 3 by n mod 3 (complete residue
         checks), t_(3u+1) = 9u(u+1)/2 + 1 in Q[u]; differences 1 and 2 do
         not work, 3k + 2 does.
59 (56)  the criterion (b a square mod a) against the residues x mod a for
         a <= 40, b <= 80 (complete: x^2 mod a depends on x mod a).
60 (57)  Schinzel's construction for s <= 10 on exponent vectors (k Q is a
         p_k-th power, Q_k^(p_k) = k Q) and on the integers for s <= 4.
61 (57)  the identity a k + b = p^2 y (p - b) + p in Z[p, b, y] (with
         a x = 1 + p^2 y); p exactly divides a k + b for a, b <= 30.
62 (57-58)  perfect powers are never 2 mod 4 (residues); the remark: the only
         consecutive perfect powers <= 10^10 are 8, 9.
63 (58)  the "simpler proof": q_j^2 | a(x+j) + b for a, b <= 12, m <= 6.
64 (58)  (P, Q) = (R, P) = (R, Q) = 1 and (a(km + PR) + b, m) = 1 for
         coprime a, b <= 24, m <= 40, k <= 3 (the corrected (R, Q) = 1 in the
         third case is a reasoning step, read, not computed).
65 (58-59)  the construction of k for a <= 30, b <= 50 and six prefixes N.
66 (59)  all three-term increasing progressions of distinct Fibonacci values
         u_1, ..., u_80 are u_(l-2), u_l, u_(l+1), no four-term ones; the
         printed "k = l - 2" fails for the index triples (2, 3, 4), (1, 4, 5)
         (u_1 = u_2), which give the same numbers.
67 (59-60)  the printed residues for m = 2, ..., 7, every residue occurring
         in the period; the fourteen residues mod 8, period 12, residues
         0, 1, 2, 3, 5, 7.
68 (60)  the period mod 11 is the printed one, 4, 6, 7, 9 absent.
69 (60-61)  the induction run for coprime a, b <= 10 (eight terms).
70 (61)  a(c t_n + 1) + b = d c^(n phi(a_1) + 1) in Z[d, a_1, c, t] and the
         prime divisors for a, b <= 20, n <= 3.
71 (61)  the identity a t + b = q_1...q_s (a k + 1) and the induction run for
         s <= 4 on three progressions.
72, 73 (61-62)  one of p, p + 10, p + 20 (p + 100, p + 200) divisible by 3;
         only 3, 13, 23 below 10^5; 33, 203, 1003 factorizations; every pair
         printed in the remarks.
74 (62-63)  Thebault's theorem for progressions of n <= 8 odd primes below
         5000; 23, 67, 89, 199 the first primes 22k + 1; the printed
         factorizations; 199 + 210k prime for k <= 9 and minimal last term
         2089 among all ten-term prime progressions (exhaustive); the remark:
         4943 + 60060k prime for k <= 12.  Since then a thirteen-term
         progression with difference 30030 has been found (14933623 + 30030k,
         D. W. Wilson, 1999), and B. Green and T. Tao proved that the primes
         contain arbitrarily long progressions (Ann. of Math. 167 (2008)); the
         example is checked here.
75 (63)  30k + 7 is neither a sum nor a difference of two primes for
         k <= 10^4 (the parity argument is complete).

What these checks do NOT establish.  Identities in polynomial rings hold for
all values of the variables; residue checks (58, 62, 67 mod 8, 68, 72, 73)
are complete for what they state.  Everything else is a finite computation
over the stated ranges and does not prove the general statements, which rest
on the book's proofs (read for every problem).  The theorems quoted by the
book (Fermat on four squares, Makowski, Rotkiewicz, Thebault, Schinzel's
hypothesis, Dirichlet) are only illustrated.  Solution 63 opens with "this
follows directly from problem 60"; it does not follow from the statement of
problem 60, and the book's own second proof (checked) is complete.  Nothing
here compares our text with the printed book.
"""
from itertools import combinations
from math import gcd, isqrt

from sage.all import (
    QQ, ZZ, PolynomialRing, crt, divisors, euler_phi, factor, factorial,
    fibonacci, is_prime, nth_prime, prime_divisors, prime_range,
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


def tri(n):
    return n * (n + 1) // 2


def is_perfect_power(n):
    """n = x^e with natural x and e > 1 (1 = 1^2 counts)."""
    return ZZ(n).is_perfect_power() or n == 1


# ---------------------------------------------------------------------------

def solutions_54_to_58():
    # 54 (p. 55): m!k + 1, k = 1, ..., m pairwise coprime.
    R = PolynomialRing(ZZ, 'M, k, l')
    M, k, l = R.gens()
    check(l * (M * k + 1) - k * (M * l + 1) == l - k, '54: identity')
    for m in range(2, 13):
        f = factorial(m)
        terms = [f * j + 1 for j in range(1, m + 1)]
        check(all(gcd(x, y) == 1 for x, y in combinations(terms, 2)),
              '54: pairwise coprime, m = %d' % m)

    # 55 (p. 55): n = 2^k t + 2^(k-1) = 2^(k-1)(2t+1).
    ok = True
    for kk in range(1, 13):
        for t in range(201):
            n = ZZ(2)**kk * t + ZZ(2)**(kk - 1)
            ok &= n.valuation(2) == kk - 1 and len(divisors(n)) % kk == 0
    check(ok, '55: k | d(n), k <= 12, t <= 200')

    # 56 (p. 56): y = 5x + 2, z = 7x + 3.
    X = PolynomialRing(ZZ, 'x').gen()
    y, z = 5 * X + 2, 7 * X + 3
    check(y * (y + 1) == 25 * X**2 + 25 * X + 6, '56: y(y+1)')
    check(z * (z + 1) == 49 * X**2 + 49 * X + 12, '56: z(z+1)')
    check(y * (y + 1) - X * (X + 1) == z * (z + 1) - y * (y + 1)
          == 24 * X**2 + 24 * X + 6, '56: common difference')
    # Remark: 4x(x+1) + 1 = (2x+1)^2; no four distinct squares in AP.
    check(4 * X * (X + 1) + 1 == (2 * X + 1)**2, '56: (2x+1)^2')
    four = False
    for a in range(1, 601):
        for b in range(a + 1, 601):
            d = b * b - a * a
            c2, e2 = b * b + d, b * b + 2 * d
            if isqrt(c2)**2 == c2 and isqrt(e2)**2 == e2:
                four = True
    check(not four, '56: no four distinct squares in AP (first two <= 600^2)')
    # Geometric progressions of triangular numbers.
    check((tri(1), tri(3), tri(8)) == (1, 6, 36) and 6**2 == 1 * 36,
          '56: 1, 6, 36')
    check(tri(8) == 6**2 and tri(20) == 6 * 35 and tri(49) == 35**2,
          '56: t_8, t_20, t_49')
    check(tri(119) == 35 * 204 == 7140 and tri(288) == 204**2
          and tri(49) * tri(288) == tri(119)**2, '56: t_49, t_119, t_288')
    refuted(tri(84) == 35 * 204, '56: printed t_84 = 35*204 (t_84 = 3570)')
    check([n for n in range(1, 1000) if tri(n) == 7140] == [119],
          '56: n(n+1)/2 = 7140 only for n = 119')

    # 57 (p. 56): (b-r)^2 + b^2 = (b+r)^2 iff b = 4r.
    B = PolynomialRing(ZZ, 'b, r')
    b, r = B.gens()
    check((b + r)**2 - (b - r)**2 - b**2 == b * (4 * r - b), '57: identity')
    triangles = [(x, x + s, x + 2 * s) for x in range(1, 1000)
                 for s in range(1, (1000 - x) // 2 + 1)
                 if x * x + (x + s)**2 == (x + 2 * s)**2]
    check(triangles and all(t[0] % 3 == 0 and t[1] == 4 * (t[0] // 3)
                            and t[2] == 5 * (t[0] // 3) for t in triangles)
          and len(triangles) == 1000 // 5, '57: all are 3r, 4r, 5r (<= 1000)')

    # 58 (p. 57): t_n mod 2 depends on n mod 4, t_n mod 3 on n mod 3.
    check([tri(n) % 2 for n in range(8)] == [0, 1, 1, 0, 0, 1, 1, 0],
          '58: t_n odd for n = 4u+1, even for n = 4u (period 4)')
    check(all(tri(n) % 2 == tri(n % 4) % 2 for n in range(2000)),
          '58: parity has period 4')
    check(all(tri(n) % 3 == [0, 1, 0][n % 3] for n in range(3000)),
          '58: t_n = 0, 1, 0 mod 3 for n = 0, 1, 2 mod 3')
    U = PolynomialRing(QQ, 'u').gen()
    check((3 * U + 1) * (3 * U + 2) / 2 == 9 * U * (U + 1) / 2 + 1,
          '58: t_(3u+1) = 9u(u+1)/2 + 1')
    check(all(any(tri(n) % 2 == c for n in range(4)) for c in (0, 1)),
          '58: both progressions with difference 2 contain triangulars')
    check(all(tri(n) % 3 != 2 for n in range(3)), '58: 3k + 2 avoids them')


def solutions_59_to_63():
    # 59 (p. 57): squares in ak + b iff b is a square residue mod a.
    ok = True
    for a in range(1, 41):
        residues = {x * x % a for x in range(a)}
        for b in range(1, 81):
            hits = [x for x in range(1, 40 * a) if x * x >= b
                    and (x * x - b) % a == 0]
            # x = x_0 + a j (x_0^2 = b mod a) gives a term for j >= 9.
            ok &= ((b % a) in residues) == (len(hits) >= 30)
            ok &= ((b % a) in residues) or not hits
    check(ok, '59: criterion for a <= 40, b <= 80')

    # 60 (p. 58): Schinzel; exponent vectors of k Q over primes <= s.
    for s in range(1, 11):
        ps = [nth_prime(i) for i in range(1, s + 1)]
        P = ZZ.prod(ps)
        a = [None] + [crt(0, -1, P // ps[j - 1], ps[j - 1]) % P
                      for j in range(1, s + 1)]
        small = list(prime_range(s + 1))

        def vec(n):
            return [ZZ(n).valuation(q) for q in small]

        Qv = [sum(a[n] * vec(n)[i] for n in range(1, s + 1))
              for i in range(len(small))]
        for kk in range(1, s + 1):
            pk = ps[kk - 1]
            ok = (a[kk] + 1) % pk == 0 and all(
                a[n] % pk == 0 for n in range(1, s + 1) if n != kk)
            kQ = [vec(kk)[i] + Qv[i] for i in range(len(small))]
            Qk = [((a[kk] + 1) * vec(kk)[i]
                   + sum(a[n] * vec(n)[i] for n in range(1, s + 1)
                         if n != kk)) // pk for i in range(len(small))]
            ok &= all(e % pk == 0 for e in kQ) and [pk * e for e in Qk] == kQ
            check(ok, '60: k Q = Q_k^(p_k), s = %d, k = %d' % (s, kk))
    for s in range(2, 5):
        ps = [nth_prime(i) for i in range(1, s + 1)]
        P = ZZ.prod(ps)
        a = [None] + [crt(0, -1, P // ps[j - 1], ps[j - 1]) % P
                      for j in range(1, s + 1)]
        Q = ZZ.prod(ZZ(n)**a[n] for n in range(1, s + 1))
        terms = [kk * Q for kk in range(1, s + 1)]
        check(all(t.nth_root(ps[kk - 1], truncate_mode=True)[1]
                  for kk, t in enumerate(terms, 1)) and len(set(terms)) == s,
              '60: kQ perfect powers on the integers, s = %d' % s)

    # 61 (p. 58): a k + b = p + p^2 y (p - b).
    R = PolynomialRing(ZZ, 'p, b, y')
    p, b, y = R.gens()
    check((p - b) * (1 + p**2 * y) + b == p**2 * y * (p - b) + p,
          '61: identity (a x = 1 + p^2 y)')
    ok = True
    for a_ in range(1, 31):
        for b_ in range(1, 31):
            q = ZZ(a_ + b_).next_prime()
            x = ZZ(a_).inverse_mod(q * q)
            if (a_ * x - 1) // (q * q) == 0:
                x += q * q
            yy = (a_ * x - 1) // (q * q)
            k = (q - b_) * x
            n = a_ * k + b_
            ok &= yy > 0 and n == q * q * yy * (q - b_) + q
            ok &= n % q == 0 and n % (q * q) != 0 and not is_perfect_power(n)
    check(ok, '61: p || ak + b for a, b <= 30')

    # 62 (p. 58): powers x^e (e >= 2) are 0, 1 or odd mod 4, never 2.
    check(all((x**e) % 4 != 2 for x in range(4) for e in range(2, 6)),
          '62: no power is 2 mod 4 (residues)')
    check(all(any((n + i) % 4 == 2 for i in range(4)) for n in range(4)),
          '62: one of four consecutive numbers is 2 mod 4')
    limit = 10**10
    powers = set()
    for e in prime_range(2, 34):
        x = 2
        while x**e <= limit:
            powers.add(x**e)
            x += 1
    srt = sorted(powers)
    pairs = [(u, v) for u, v in zip(srt, srt[1:]) if v - u == 1]
    check(pairs == [(8, 9)], '62: only 8, 9 consecutive powers <= 10^10')

    # 63 (p. 59): x with a x = -b - a j (mod q_j^2), j = 1, ..., m.
    ok = True
    for a_ in range(1, 13):
        for b_ in range(1, 13):
            for m in range(2, 7):
                qs, q = [], ZZ(a_)
                while len(qs) < m:
                    q = q.next_prime()
                    qs.append(q)
                mods = [qj**2 for qj in qs]
                rems = [((-b_ - a_ * j) * ZZ(a_).inverse_mod(mods[j - 1]))
                        % mods[j - 1] for j in range(1, m + 1)]
                x = crt(rems, mods)
                if x == 0:
                    x = ZZ.prod(mods)
                ok &= all((a_ * (x + j) + b_) % mods[j - 1] == 0
                          and not is_prime(a_ * (x + j) + b_)
                          for j in range(1, m + 1))
    check(ok, '63: m consecutive composite terms, a, b <= 12, m <= 6')


def solutions_64_to_66():
    # 64 (p. 59): P, Q, R.
    ok = True
    for a in range(1, 25):
        for b in range(1, 25):
            if gcd(a, b) != 1:
                continue
            for m in range(2, 41):
                pm = prime_divisors(m)
                P = ZZ.prod([q for q in pm if a % q == 0])
                Q = ZZ.prod([q for q in pm if b % q == 0])
                R = ZZ.prod([q for q in pm if a % q and b % q])
                ok &= gcd(P, Q) == gcd(R, P) == gcd(R, Q) == 1
                ok &= gcd(a * P * R + b, m) == 1
                ok &= all(gcd(a * (k * m + P * R) + b, m) == 1
                          for k in range(4))
    check(ok, '64: (a(km + PR) + b, m) = 1, a, b <= 24, m <= 40')

    # 65 (pp. 59-60): leading digits.
    ok = True
    for a in range(1, 31):
        for b in range(1, 51):
            t, r = divmod(b, a)
            for N in (1, 7, 12, 99, 314, 2718):
                n = 1
                while 10**n <= 2 * a * (t + 1):
                    n += 1
                x = QQ(N * 10**n) / a - t
                k = x.floor() + 1
                ok &= x > 1 and k - 1 <= x and k + 1 < QQ((N + 1) * 10**n) / a - t
                v = a * k + b
                ok &= N * 10**n < a * (k + t) <= v < a * (k + t + 1) \
                    < (N + 1) * 10**n
                ok &= str(v).startswith(str(N))
    check(ok, '65: first digits of ak + b, a <= 30, b <= 50')

    # 66 (p. 60): three-term progressions of Fibonacci values.
    u = [None] + [fibonacci(i) for i in range(1, 81)]
    values = sorted(set(u[1:]))
    vset = set(values)
    aps = [(x, y, 2 * y - x) for x, y in combinations(values, 2)
           if 2 * y - x in vset]
    expected = sorted((u[l - 2], u[l], u[l + 1]) for l in range(3, 80))
    check(sorted(aps) == expected, '66: u_(l-2), u_l, u_(l+1) only (u <= u_80)')
    check(all(u[l - 2] + u[l + 1] == 2 * u[l] and u[l] - u[l - 2] == u[l - 1]
              for l in range(3, 80)), '66: difference u_(l-1)')
    check(not [t for t in aps if 2 * t[2] - t[1] in vset],
          '66: no four-term progression')
    triples = [(k, l, m) for k in range(1, 30) for l in range(k + 1, 30)
               for m in range(l + 1, 31)
               if u[k] < u[l] < u[m] and u[k] + u[m] == 2 * u[l]]
    check(all(m == l + 1 and l > 2 for k, l, m in triples),
          '66: m = l + 1, l > 2 for every index triple')
    refuted(all(k == l - 2 for k, l, m in triples),
            '66: printed k = l - 2 for every index triple')
    check([t for t in triples if t[0] != t[1] - 2] == [(1, 4, 5), (2, 3, 4)]
          and u[1] == u[2], '66: exceptions only through u_1 = u_2')


def pisano(m):
    a, b, seq = 1, 1, []
    while True:
        seq.append(a)
        a, b = b, (a + b) % m
        if (a, b) == (1, 1):
            return seq


def solutions_67_to_71():
    # 67 (pp. 60-61): residues of u_1, u_2, ... mod m.
    printed = {2: [1, 1, 0], 3: [1, 1, 2, 0], 4: [1, 1, 2, 3, 1, 0],
               5: [1, 1, 2, 3, 0, 3, 3, 1, 4],
               6: [1, 1, 2, 3, 5, 2, 1, 3, 4, 1, 5, 0],
               7: [1, 1, 2, 3, 5, 1, 6, 0, 6, 6, 5, 4]}
    for m, pre in printed.items():
        check([fibonacci(i) % m for i in range(1, len(pre) + 1)] == pre,
              '67: printed residues mod %d' % m)
        check(set(pisano(m)) == set(range(m)),
              '67: every residue mod %d occurs in the period' % m)
    check([fibonacci(i) % 8 for i in range(1, 15)]
          == [1, 1, 2, 3, 5, 0, 5, 5, 2, 7, 1, 0, 1, 1], '67: residues mod 8')
    check(len(pisano(8)) == 12 and set(pisano(8)) == {0, 1, 2, 3, 5, 7},
          '67: period 12, residues 0, 1, 2, 3, 5, 7')
    check(all(fibonacci(n) % 8 not in (4, 6) for n in range(1, 2000)),
          '67: 8k + 4, 8k + 6 contain no u_n (n < 2000)')

    # 68 (p. 61): period mod 11.
    check(pisano(11) == [1, 1, 2, 3, 5, 8, 2, 10, 1, 0],
          '68: printed period mod 11')
    check(set(range(11)) - set(pisano(11)) == {4, 6, 7, 9} and gcd(11, 4) == 1,
          '68: 4, 6, 7, 9 absent; (11, 4) = 1')

    # 69 (pp. 61-62): induction through problem 64.
    ok = True
    for a in range(1, 11):
        for b in range(1, 11):
            if gcd(a, b) != 1:
                continue
            ks = [1]
            while len(ks) < 8:
                m = ZZ.prod(a * k + b for k in ks)
                k = ks[-1] + 1
                while gcd(a * k + b, m) != 1:
                    k += 1
                ks.append(k)
            ok &= all(gcd(a * x + b, a * y + b) == 1
                      for x, y in combinations(ks, 2))
    check(ok, '69: eight pairwise coprime terms, a, b <= 10')

    # 70 (p. 62): a(c t_n + 1) + b = d c^(n phi(a_1) + 1).
    R = PolynomialRing(ZZ, 'd, a1, c, C')
    d, a1, c, C = R.gens()
    # a = d a1, a + b = d c, a1 t = C - 1 with C = c^(n phi(a1)).
    check(d * c * (C - 1) + d * c == d * c * C, '70: identity')
    ok = True
    for a in range(1, 21):
        for b in range(1, 21):
            dd = gcd(a, a + b)
            aa, cc = a // dd, (a + b) // dd
            ok &= gcd(aa, cc) == 1 and cc > 1
            for n in range(1, 4):
                N = n * euler_phi(aa)
                t = (cc**N - 1) // aa
                ok &= (cc**N - 1) % aa == 0 and t > 0
                v = a * (cc * t + 1) + b
                ok &= v == dd * cc**(N + 1)
                ok &= set(prime_divisors(v)) == set(prime_divisors(dd * cc))
    check(ok, '70: same prime divisors as dc, a, b <= 20, n <= 3')

    # 71 (p. 62): a t + b = q_1...q_s (a k + 1), t = q_1...q_s k + k_0.
    R = PolynomialRing(ZZ, 'a, q, k, k0')
    a, q, k, k0 = R.gens()
    b = q - a * k0          # a k_0 + b = q = q_1 ... q_s
    check(a * (q * k + k0) + b == q * (a * k + 1), '71: identity')
    for a_, b_ in ((3, 2), (10, 3), (7, 1)):
        k0_ = next(x for x in range(1000) if is_prime(a_ * x + b_))
        for s in range(2, 5):
            qq = factor(a_ * k0_ + b_)
            qs = [pr for pr, e in qq]
            kk = next(x for x in range(1, 10**5) if is_prime(a_ * x + 1)
                      and a_ * x + 1 > max(qs))
            q_ = ZZ.prod(qs)
            k0_ = q_ * kk + k0_
            v = a_ * k0_ + b_
            fv = factor(v)
            check(len(fv) == s and all(e == 1 for _, e in fv),
                  '71: product of %d distinct primes in %dk + %d'
                  % (s, a_, b_))


def solutions_72_to_75():
    pr = set(prime_range(10**5 + 3000))
    # 72 (pp. 62-63): difference 10.
    check(all({(p + 10 * i) % 3 for i in range(3)} == {0, 1, 2}
              for p in range(3)), '72: p, p+10, p+20 cover residues mod 3')
    aps = [p for p in pr if p < 10**5 and p + 10 in pr and p + 20 in pr]
    check(aps == [3], '72: only 3, 13, 23 (p < 10^5)')
    check(33 == 3 * 11, '72: 33 = 3*11')
    pairs10 = [(7, 17), (13, 23), (19, 29), (31, 41), (37, 47), (61, 71),
               (73, 83), (79, 89)]
    check(all(is_prime(x) and is_prime(y) and y - x == 10
              for x, y in pairs10), '72: the remark pairs')

    # 73 (p. 63): difference 100 and 1000.
    check(all({(p + 100 * i) % 3 for i in range(3)} == {0, 1, 2}
              for p in range(3)), '73: p, p+100, p+200 cover residues mod 3')
    check(203 == 7 * 29 and 1003 == 17 * 59, '73: 203, 1003')
    check(not [p for p in pr if p < 10**5 and p + 100 in pr
               and p + 200 in pr], '73: no such progression (p < 10^5)')
    pairs1000 = [(13, 1013), (19, 1019), (31, 1031), (61, 1061), (97, 1097),
                 (103, 1103), (1039, 2039)]
    check(all(is_prime(x) and is_prime(y) and y - x == 1000
              for x, y in pairs1000), '73: the remark pairs')

    # 74 (pp. 63-64): ten primes in progression.
    small = [p for p in prime_range(3, 5000)]
    sset = set(small)
    ok = True
    for n in range(3, 9):
        need = ZZ.prod(prime_range(n))
        for i, p in enumerate(small):
            for q in small[i + 1:]:
                d = q - p
                if p + (n - 1) * d >= 5000:
                    break
                if all(p + j * d in sset for j in range(2, n)):
                    ok &= d % need == 0
    check(ok, '74: Thebault, n <= 8 odd primes below 5000')
    check(210 % 11 == 1 and 221 == 13 * 17, '74: 210 = 1 mod 11; 221')
    check([p for p in prime_range(3, 200) if p % 22 == 1] == [23, 67, 89, 199],
          '74: primes 22k + 1 up to 199')
    check(23 + 5 * 210 == 1073 == 29 * 37 and 67 + 3 * 210 == 697 == 17 * 41
          and 89 + 210 == 299 == 13 * 23, '74: printed composite terms')
    check([199 + 210 * j for j in range(10)]
          == [199, 409, 619, 829, 1039, 1249, 1459, 1669, 1879, 2089]
          and all(is_prime(199 + 210 * j) for j in range(10)),
          '74: 199, ..., 2089')
    best = []
    for L in prime_range(3, 2090):
        for d in range(2, L // 9 + 1, 2):
            if all(is_prime(L - j * d) for j in range(1, 10)):
                best.append((L, L - 9 * d, d))
    check(best == [(2089, 199, 210)], '74: least last term 2089 (exhaustive)')
    check(all(is_prime(4943 + 60060 * j) for j in range(13))
          and 60060 == 2 * 30030, '74: remark, 4943 + 60060k, k <= 12')
    # Not in the book: a thirteen-term progression with difference 30030
    # (D. W. Wilson, 1999), unknown in 1964.
    check(all(is_prime(14933623 + 30030 * j) for j in range(13)),
          '74: 14933623 + 30030k prime for k <= 12')

    # 75 (p. 64): 30k + 7.
    check(all(not is_prime(30 * k + 5) and not is_prime(30 * k + 9)
              and 30 * k + 5 == 5 * (6 * k + 1) and 30 * k + 9 == 3 * (10 * k + 3)
              for k in range(1, 10**4 + 1)), '75: k <= 10^4')


def main():
    solutions_54_to_58()
    solutions_59_to_63()
    solutions_64_to_66()
    solutions_67_to_71()
    solutions_72_to_75()
    print('ok progressions: %d checks' % COUNT[0])


if __name__ == '__main__':
    main()
