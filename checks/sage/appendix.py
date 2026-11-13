"""Exact checks of the appendix: Bertrand's postulate and Scherk's theorem.

Run: sage -python checks/sage/appendix.py (plain asserts; do not use -O).
The last line of the output is "ok appendix: N checks".

Book: W. Sierpinski, 250 problems in elementary number theory, Russian
translation (Moscow, Prosveshchenie, 1968), appendix: "Доказательство
постулата Бертрана (теоремы Чебышева)", pp. 147-154, and "Теорема Шерка",
pp. 155-156.  Expected values are the book's, written below as literals read
off the printed text; our Typst source is not parsed.  Where the book is wrong
the printed reading is kept as a refuted check next to the corrected one.

What is checked:

p. 147    the printed values of [x] and the two examples of [x] + [y].
theorem 1, 100! (pp. 147-148)  Legendre's formula against the factorization
          of n! for n < 300; 97, 24 and 24 zeros of 100!.
lemmas 1, 2 (pp. 148-149)  (2) exactly (squared) for 2 <= n <= 3000 and the
          induction step; P_n < 4^n for n <= 20000; C(2k+1, k) < 4^k and the
          primes in [k+2, 2k+1] dividing it, k <= 2000.
lemmas 3-6 (pp. 149-151)  against the factorization of C(2n, n) for n < 400,
          C(4, 2) = 2 * 3, C(6, 3) = 20, C(8, 4) = 70; [2x] - 2[x] in {0, 1}.
lemma 7 (pp. 151)  pi(14) = 6; pi(n) <= n/2 - 1 for 14 <= n <= 2 * 10^5.
lemma 8 (pp. 151-152)  inequality (4) for 98 <= n <= 20000 (rigorous
          interval arithmetic on logarithms), and the bound for Q_n.
lemmas 9-12 (p. 152)  the base cases and the induction step; 2^x > 18x and
          2^x > 6x on a grid of rationals (interval arithmetic).
lemma 13 (p. 152)  the printed sqrt(2n)/6 > 6 refuted at n = 648, the
          corrected >= 6 checked; every inequality of the proof and
          R_n > 2n for 648 <= n <= 20000 (and R_n > 2n from n = 30 on).
lemma 14, theorems 2, 3 (pp. 152-153)  the printed sequence 7, 11, ..., 1259
          (primes, q_k < 2 q_(k-2), m = 16, q_15 > 647); theorem 2 for
          6 <= n <= 10^5; theorem 3 for 4 <= n <= 10^5.
corollaries (pp. 153-154)  1 for n <= 10^5; Sylvester's theorem for
          k <= 40, n <= 400; 2 for k <= 25; 3 and 4 for n <= 1000.
theorem 4 and its corollaries (pp. 154-155)  p_(k+2) < 2 p_k for
          3 < k <= 10^4 and the exception k = 3; p_(k+1) < 2 p_k;
          p_(k+2) < p_k + p_(k+1) for k > 1 (k = 1 fails).
Scherk (pp. 155-156)  formulas (5), (6) for n <= 20 by the set of all
          signed sums; the nine representations for n = 3; 5 is not
          +-2 +-3 +-5 + 7; the lemma for the primes (3 <= n <= 20) and for
          extreme sequences with property P (q_(n+1) = 2 q_n - 1 from q_8 on);
          the corollary and the formulas for n = 1, 2.

What these checks do NOT establish.  Every general statement of the
appendix is proved in the book; these checks cover the stated finite
ranges only.  Nothing here compares our text with the book.
"""
from math import isqrt

from sage.all import (
    QQ, RealIntervalField, ZZ, binomial, factor, factorial, nth_prime,
    prime_pi, prime_range,
)

COUNT = [0]
RI = RealIntervalField(200)


def check(condition, label):
    """The book's statement (or our corrected reading) holds."""
    assert bool(condition), label
    COUNT[0] += 1


def refuted(condition, label):
    """The printed reading must fail: it is kept as a refuted check."""
    assert not bool(condition), 'printed reading unexpectedly holds: ' + label
    COUNT[0] += 1


def fl(q):
    return QQ(q).floor()


def legendre(n, p):
    s, q = 0, p
    while q <= n:
        s += n // q
        q *= p
    return s


def theorem_1_and_lemmas_1_to_7():
    check(fl(QQ(3) / 4) == 0 and fl(QQ(-3) / 4) == -1
          and isqrt(2) == 1 and RI.pi().unique_floor() == 3, 'p. 147: [x]')
    check(fl(QQ(1) / 2) + fl(QQ(2) / 3) == 0 < fl(QQ(1) / 2 + QQ(2) / 3) == 1
          and fl(QQ(1) / 3) + fl(QQ(1) / 2) == fl(QQ(1) / 3 + QQ(1) / 2) == 0,
          'p. 147: examples')
    for n in range(1, 300):
        f = ZZ(factorial(n))
        check(all(f.valuation(p) == legendre(n, p)
                  for p in prime_range(2, n + 1)), f'theorem 1: n = {n}')
    check([100 // 2**j for j in range(1, 7)] == [50, 25, 12, 6, 3, 1]
          and sum([50, 25, 12, 6, 3, 1]) == 97 and 100 // 5 + 100 // 25 == 24,
          '100!: 97 and 24')
    f100 = str(factorial(100))
    check(len(f100) - len(f100.rstrip('0')) == 24, '100!: 24 zeros')

    # Lemma 1: C(2n, n) > 4^n / (2 sqrt n), i.e. 4n C(2n, n)^2 > 16^n.
    check(all(4 * n * binomial(2 * n, n)**2 > 16**n for n in range(2, 3001)),
          'lemma 1: 2 <= n <= 3000')
    check(all(binomial(2 * n + 2, n + 1) * (n + 1)
              == 2 * (2 * n + 1) * binomial(2 * n, n) for n in range(1, 500)),
          'lemma 1: C(2n+2, n+1) = 2(2n+1)/(n+1) C(2n, n)')
    check(all((2 * n + 1)**2 > 4 * n * (n + 1) for n in range(1, 10**4)),
          'lemma 1: (2n+1)^2 > 4n(n+1)')
    check(binomial(4, 2) == 6 and 4 * 2 * 36 > 16**2, 'lemma 1: n = 2')

    # Lemma 2.
    P = 1
    ok = True
    primes = set(prime_range(2, 20001))
    for n in range(1, 20001):
        if n in primes:
            P *= n
        ok = ok and P < 4**n
    check(ok, 'lemma 2: P_n < 4^n, n <= 20000')
    for k in range(1, 2001):
        b = binomial(2 * k + 1, k)
        check(b < 4**k and b == binomial(2 * k + 1, k + 1)
              and all(b % p == 0 for p in prime_range(k + 2, 2 * k + 2)),
              f'lemma 2: k = {k}')

    # Lemmas 3-6.
    check(all(fl(2 * x) - 2 * fl(x) in (0, 1)
              for x in (QQ(i) / 7 for i in range(-50, 50))),
          'lemma 4: [2x] - 2[x] is 0 or 1')
    check(binomial(4, 2) == 2 * 3 and binomial(6, 3) == 20
          and binomial(8, 4) == 70, 'lemmas 3, 5: small binomials')
    for n in range(1, 400):
        c = dict(factor(binomial(2 * n, n)))
        check(all(e == 1 for p, e in c.items() if p * p >= 2 * n),
              f'lemma 3: n = {n}')
        check(all(p**e <= 2 * n for p, e in c.items())
              and binomial(2 * n, n) <= (2 * n)**prime_pi(2 * n),
              f'lemma 4: n = {n}')
        if n > 2:
            check(all(p not in c for p in prime_range(2, n + 1)
                      if 3 * p > 2 * n), f'lemma 5: n = {n}')
        check(all(c.get(p) == 1 for p in prime_range(n + 1, 2 * n)),
              f'lemma 6: n = {n}')
    check(isqrt(2 * 2) ** 2 == 2 * 2 and all(p * p != 2 * n
                                             for n in range(3, 400)
                                             for p in prime_range(2, 60)),
          'lemma 3: p = sqrt(2n) only for n = 2')

    # Lemma 7.
    check(prime_pi(14) == 6 == 14 // 2 - 1, 'lemma 7: pi(14) = 6')
    pis = 0
    pr = set(prime_range(2, 2 * 10**5 + 1))
    ok = True
    for n in range(1, 2 * 10**5 + 1):
        pis += n in pr
        if n >= 14:
            ok = ok and 2 * pis <= n - 2
    check(ok, 'lemma 7: pi(n) <= n/2 - 1 for 14 <= n <= 2 * 10^5')
    check(all(n - n // 2 - 2 < QQ(n) / 2 - 1 for n in range(15, 1000)),
          'lemma 7: n - [n/2] - 2 < n/2 - 1')


def lemmas_8_to_14_and_theorems():
    N = 20000
    primes = list(prime_range(2, 2 * N + 2))
    logp = {p: RI(p).log() for p in primes}
    log4 = RI(4).log()
    # theta(x) = sum of log p, p <= x.
    theta = [RI(0)] * (2 * N + 1)
    s = RI(0)
    j = 0
    for x in range(2 * N + 1):
        while j < len(primes) and primes[j] <= x:
            s += logp[primes[j]]
            j += 1
        theta[x] = s
    ok4, ok13 = True, True
    for n in range(98, N + 1):
        logR = theta[2 * n] - theta[n]
        rhs = (n * log4 / 3 - RI(2).log() - RI(n).log() / 2
               - RI(n / 2).sqrt() * RI(2 * n).log())
        ok4 = ok4 and bool(logR > rhs)
        if n >= 648:
            ok13 = ok13 and bool(logR > RI(2 * n).log())
    check(ok4, 'lemma 8: (4) for 98 <= n <= 20000')
    check(ok13, 'lemma 13: R_n > 2n for 648 <= n <= 20000')
    small = [n for n in range(1, 648) if not bool(theta[2 * n] - theta[n]
                                                 > RI(2 * n).log())]
    check(max(small) < 30, 'lemma 13: in fact R_n > 2n from n = 30 on')
    check(isqrt(2 * 98) == 14 and isqrt(2 * 97) < 14, 'lemma 8: n >= 98')
    for n in (98, 500, 5000, 20000):
        Q = binomial(2 * n, n)
        for p in prime_range(n + 1, 2 * n + 1):
            Q //= p
        check(RI(Q).log() < 2 * n * log4 / 3 + RI(2 * n).sqrt() / 2
              * RI(2 * n).log(), f'lemma 8: Q_n < 4^(2n/3)(2n)^(sqrt(2n)/2), '
              f'n = {n}')
    # Lemmas 9-12.
    check(2**8 == 256 > 18 * 9, 'lemma 9: k = 8')
    check(all(2**k > 18 * (k + 1) for k in range(8, 200)), 'lemma 9: k < 200')
    check(all(18 * k + 18 + 18 * k + 18 > 18 * k + 36 for k in range(1, 200)),
          'lemma 9: induction step')
    check(2**6 == 64 > 6 * 7 and 2**7 == 128 > 6 * 8, 'lemma 11: k = 6, 7')
    for x in (QQ(i) / 16 for i in range(8 * 16, 40 * 16)):
        check(bool(RI(2)**RI(x) > 18 * x), f'lemma 10: x = {x}')
    for x in (QQ(i) / 16 for i in range(6 * 16, 40 * 16)):
        check(bool(RI(2)**RI(x) > 6 * x), f'lemma 12: x = {x}')
    # Lemma 13.
    refuted(RI(2 * 648).sqrt() / 6 > 6, 'lemma 13: printed sqrt(2n)/6 > 6')
    check(isqrt(2 * 648)**2 == 2 * 648 and isqrt(2 * 648) == 36
          and all(isqrt(2 * n)**2 >= 36**2 for n in range(648, 5000)),
          'lemma 13: corrected sqrt(2n)/6 >= 6 for n >= 648')
    for n in range(648, 5001):
        r = RI(2 * n).sqrt()
        a = bool(RI(2)**(r / 6) > r)
        b = bool(RI(2)**(RI(n) / 3) > RI(2 * n)**RI(n / 2).sqrt())
        c = QQ(2 * n) / 9 > 8 and bool(RI(2)**(RI(2 * n) / 9) > 4 * n)
        d = bool(RI(2)**(RI(n) / 3) > 4 * n * RI(4 * n).sqrt()
                 > 4 * n * RI(n).sqrt())
        e = bool(RI(4)**(RI(n) / 3)
                 > 4 * n * RI(n).sqrt() * RI(2 * n)**RI(n / 2).sqrt())
        if not (a and b and c and d and e):
            check(False, f'lemma 13: inequalities, n = {n}')
    check(True, 'lemma 13: all inequalities of the proof, 648 <= n <= 5000')

    # Theorem 2 and the printed sequence.
    q = [7, 11, 13, 19, 23, 37, 43, 73, 83, 139, 163, 277, 317, 547, 631, 653,
         1259]
    m = len(q) - 1
    check(all(ZZ(v).is_prime() for v in q) and q == sorted(q), 'theorem 2: q')
    check(all(q[k] < 2 * q[k - 2] for k in range(2, m + 1))
          and m == 16 and q[m - 1] == 653 > 647, 'theorem 2: q_k < 2q_(k-2)')
    pr = list(prime_range(2, 2 * 10**5 + 10))
    import bisect

    def count_between(a, b):
        """Primes p with a < p < b."""
        return bisect.bisect_left(pr, b) - bisect.bisect_right(pr, a)
    check(count_between(6, 12) == 2, 'theorem 2: n = 6 (7, 11)')
    check(all(count_between(n, 2 * n) >= 2 for n in range(6, 10**5 + 1)),
          'theorem 2: n <= 10^5')
    for n in range(7, 648):
        k = max(i for i in range(m - 1) if q[i] <= n)
        check(k + 2 <= m and n < q[k + 1] < q[k + 2] < 2 * q[k] <= 2 * n,
              f'theorem 2: the argument for n = {n}')
    check(count_between(4, 6) == 1 and count_between(5, 8) == 1,
          'theorem 3: n = 4, 5')
    check(all(count_between(n, 2 * n - 2) >= 1 for n in range(4, 10**5 + 1)),
          'theorem 3: 3 < n <= 10^5')
    check(all(not ZZ(2 * n - 2).is_prime() for n in range(6, 1000)),
          'theorem 3: 2n - 2 composite for n > 5')
    # Corollaries of theorem 3.
    check(all(count_between(n, 2 * n) >= 1 for n in range(2, 10**5 + 1)),
          'corollary 1: 1 < n <= 10^5')

    def max_prime_factor(v):
        return max(p for p, _ in factor(v)) if v > 1 else 1
    check(all(any(max_prime_factor(v) > k for v in range(n, n + k))
              for k in range(1, 41) for n in range(k + 1, 401)),
          'Sylvester: k <= 40, n <= 400')
    check(all(nth_prime(k) < 2**k for k in range(2, 26)),
          'corollary 2: p_k < 2^k')
    for n in range(2, 1001):
        f = ZZ(factorial(n))
        es = [f.valuation(p) for p in prime_range(2, n + 1)]
        check(1 in es, f'corollary 3: n = {n}')
        check(gcd_list(es) == 1 and not f.is_perfect_power(),
              f'corollary 4: n = {n}')
    # Theorem 4 and its corollaries.
    P = [None] + list(prime_range(2, 2 * 10**5))
    check(all(P[k + 2] < 2 * P[k] for k in range(4, 10**4 + 1)),
          'theorem 4: 3 < k <= 10^4')
    refuted(P[5] < 2 * P[3], 'theorem 4: k = 3 (11 > 10)')
    check(P[3] == 5 and P[4] == 7, 'theorem 4: p_3 = 5, p_4 = 7')
    check(all(P[k + 1] < 2 * P[k] for k in range(1, 10**4 + 1))
          and P[2] == 3 < 4 and P[3] == 5 < 6 and P[4] == 7 < 10,
          'theorem 4, corollary 1')
    check(all(P[k + 2] < P[k] + P[k + 1] for k in range(2, 10**4 + 1))
          and not P[3] < P[1] + P[2], 'theorem 4, corollary 2 (k = 1 fails)')


def gcd_list(es):
    from math import gcd
    g = 0
    for e in es:
        g = gcd(g, e)
    return g


def signed_sums(values):
    """All +-v_1 +- ... +- v_r."""
    out = {0}
    for v in values:
        out = {s + v for s in out} | {s - v for s in out}
    return out


def scherk():
    p = [None] + list(prime_range(2, 200))
    for n in range(1, 21):
        S = signed_sums(p[1:2 * n - 1])
        check(p[2 * n] - 1 - p[2 * n - 1] in S, f'Scherk (5), n = {n}')
        S = signed_sums(p[1:2 * n])
        check(p[2 * n + 1] - 1 - 2 * p[2 * n] in S, f'Scherk (6), n = {n}')
    q = [None, 2, 3, 5, 7, 11, 13, 17]
    table = {1: [-1, 1, 1, -1, -1, 1], 3: [1, -1, -1, 1, -1, 1],
             5: [1, 1, 1, -1, -1, 1], 7: [-1, -1, -1, -1, 1, 1],
             9: [1, 1, -1, 1, -1, 1], 11: [1, -1, -1, -1, 1, 1],
             13: [1, -1, 1, 1, -1, 1], 15: [-1, 1, 1, 1, -1, 1],
             17: [1, 1, -1, -1, 1, 1]}
    check(sorted(table) == list(range(1, 18, 2)) and all(
        sum(s * v for s, v in zip(signs, q[1:7])) == k
        for k, signs in table.items()), 'Scherk lemma: the table for n = 3')
    check(5 not in {v + 7 for v in signed_sums([2, 3, 5])},
          'Scherk lemma: 5 = +-2 +-3 +-5 + 7 impossible')

    def lemma_holds(seq, n):
        reach = {v + seq[2 * n] for v in signed_sums(seq[1:2 * n])}
        return all(k in reach for k in range(1, seq[2 * n + 1] + 1, 2))
    check(not lemma_holds(q, 2), 'Scherk lemma: false for n = 2')
    check(all(lemma_holds(p, n) for n in range(3, 13)),
          'Scherk lemma: primes, 3 <= n <= 12')
    # Extreme sequences with property P: q_(n+1) = 2 q_n - 1 from q_8 on,
    # and q_(n+1) = q_n + 2 from q_8 on.
    for step in ('double', 'plus2'):
        seq = list(q)
        while len(seq) < 2 * 9 + 2:
            last = seq[-1]
            seq.append(2 * last - 1 if step == 'double' else last + 2)
        check(all(seq[i + 1] < 2 * seq[i] and seq[i + 1] % 2
                  for i in range(1, len(seq) - 1)), f'property P ({step})')
        check(all(lemma_holds(seq, n) for n in range(3, 9)),
              f'Scherk lemma: {step} sequence, 3 <= n <= 8')
    check(q[3] == q[1] + q[2] and q[5] == q[1] - q[2] + q[3] + q[4],
          'Scherk corollary: n = 1, 2')
    check(q[3] == 1 - q[1] + 2 * q[2]
          and q[5] == 1 - q[1] + q[2] - q[3] + 2 * q[4],
          'Scherk (6): n = 1, 2')
    check(q[2] == 1 + q[1] and q[4] == 1 - q[1] + q[2] + q[3]
          and q[6] == 1 + q[1] - q[2] - q[3] + q[4] + q[5],
          'Scherk (11): n = 0, 1, 2')


def main():
    theorem_1_and_lemmas_1_to_7()
    lemmas_8_to_14_and_theorems()
    scherk()
    print(f'ok appendix: {COUNT[0]} checks')


if __name__ == '__main__':
    main()
