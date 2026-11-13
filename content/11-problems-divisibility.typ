// I. Делимость чисел: problems 1–43, printed pages 16–18.
#import "main-defs.typ": *
#import "statements.typ": *

#problem-section[Делимость чисел] <sec:divisibility>

#source(17)#problem[Найти все натуральные числа $n$, для которых число $n^2+1$
  делится на $n+1$.] <pr:n-squared-plus-one-div-n-plus-one>

#problem[Найти все целые числа $x != 3$, такие, что $x-3 divides x^3-3$#tr-note[
    Символ $a divides b$ читается так: «$a$ делит $b$» и означает, что число $b$
    делится на число $a$ без остатка.].] <pr:x-minus-3-div-x-cubed-minus-3>

#problem[Доказать, что если $7 divides a^2+b^2$, где $a$ и $b$~— целые числа, то
  $7 divides a$ и $7 divides b$.] <pr:seven-divides-sum-of-squares>

#problem[Доказать, что существует бесконечно много натуральных чисел $n$, для
  которых число $4n^2+1$ делится одновременно на 5 и на
  13.] <pr:infinitely-many-n-with-4n2-plus-1-div-5-13>

#problem[Доказать, что для натуральных $n$ имеем
  $169 divides 3^(3n+3)-26n-27$.] <pr:three-pow-3n-plus-3-minus-26n-27-div-169>

#problem[Доказать, что $19 divides 2^(2^(6k+2))+3$ для
  $k=0, 1, 2, dots$.] <pr:nineteen-divides-double-power-of-two-plus-3>

#problem[Доказать утверждение М.~#nm("Крайчик (Kraitchik M.)")Крайчика о том,
  что $13 divides 2^70+3^70$.] <pr:kraitchik-2-pow-70-plus-3-pow-70>

#problem[Доказать, что $F_n divides 2^(F_n)-2$, где $F_n = 2^(2^n)+1$,
  $n=1, 2, dots$.] <pr:fermat-numbers-divide-2-pow-fn-minus-2>

#problem[Доказать, что существует бесконечное число натуральных чисел $n$, для
  которых $n divides 2^n+1$.] <pr:infinitely-many-n-div-2-pow-n-plus-1>

#problem[Доказать, что если $k$~— нечетное число, а $n$~— натуральное, то
  $2^(n+2) divides k^(2^n)-1$.] <pr:k-pow-2-pow-n-minus-1-for-odd-k>

#problem[Доказать, что $11 dot 31 dot 61 divides
  20^15-1$.] <pr:product-11-31-61-divides-20-pow-15-minus-1>

#problem[Доказать, что для натуральных $m$ и $a>1$ имеем#tr-note[Символ $(a, b)$
    означает наибольший общий делитель чисел $a$ и $b$.]:
  $ ((a^m-1)/(a-1), a-1) = (a-1, m). $
] <pr:gcd-of-geometric-sum-and-a-minus-1>

#problem[Доказать, что для каждого натурального числа $n$ число
  $3 dot (1^5+2^5+dots+n^5)$ делится на число
  $1^3+2^3+dots+n^3$.] <pr:sum-of-fifth-powers-div-by-sum-of-cubes>

#problem[Найти все натуральные числа $n>1$, для которых число
  $1^n+2^n+dots+(n-1)^n$ делится на
  $n$.] <pr:n-divides-sum-of-n-th-powers-below-n>

#source(18)#problem[Исследовать, для каких натуральных $n$ которое из двух чисел
  $a_n = 2^(2n+1)-2^(n+1)+1$ и $b_n = 2^(2n+1)+2^(n+1)+1$ делится и которое не
  делится на 5.] <pr:divisibility-by-5-of-an-and-bn>

#problem[Доказать, что для каждого натурального числа $n$ существует такое
  натуральное число $x$, что каждый из членов бесконечной последовательности
  $ x+1, quad x^x+1, quad x^(x^x)+1, quad x^(x^(x^x))+1, quad dots $
  делится на $n$.] <pr:power-towers-plus-1-all-div-n>

#problem[Доказать, что существует бесконечно много нечетных чисел $n$, для
  которых ни при каком четном $x$ ни одно из чисел бесконечной
  последовательности
  $ x^x+1, quad x^(x^x)+1, quad x^(x^(x^x))+1, quad dots $
  не делится на $n$.] <pr:odd-n-dividing-no-even-power-tower-plus-1>

#problem[Доказать, что для всех натуральных $n$ имеем
  $n^2 divides (n+1)^n-1$.] <pr:n-squared-div-n-plus-1-pow-n-minus-1>

#problem[Доказать, что для всех натуральных $n$ имеем $(2^n-1)^2 divides
  2^((2^n-1)n)-1$.] <pr:two-pow-n-minus-1-squared-divisibility>

#problem[Доказать, что существует бесконечно много натуральных чисел $n$, таких,
  что $n divides 2^n+1$, и найти все такие простые числа
  $n$.] <pr:n-div-2-pow-n-plus-1-prime-solutions>

#problem(star: true)[Найти все нечетные числа $n$, такие, что
  $n divides 3^n+1$.] <pr:odd-n-div-3-pow-n-plus-1>

#problem(star: true)[Доказать, что для каждого натурального числа $a>1$
  существует бесконечно много натуральных чисел $n$, таких, что
  $n divides a^n+1$.] <pr:infinitely-many-n-div-a-pow-n-plus-1>

#problem(star: true)[Доказать, что существует бесконечно много натуральных чисел
  $n$, для которых $n divides 2^n+2$.] <pr:infinitely-many-n-div-2-pow-n-plus-2>

#problem[Найти все натуральные числа $a$, для которых число $a^10+1$ делится на
  10.] <pr:a-pow-10-plus-1-div-by-10>

#problem(star: true)[Доказать, что не существует натурального числа $n>1$, для
  которого $n divides 2^n-1$.] <pr:no-n-over-1-div-2-pow-n-minus-1>

#problem[Найти все натуральные числа $n$, для которых
  $3 divides n dot 2^n+1$.] <pr:three-div-n-2-pow-n-plus-1>

#problem[Доказать, что для каждого простого нечетного числа $p$ существует
  бесконечно много натуральных чисел $n$, для которых
  $p divides n dot 2^n+1$.] <pr:odd-prime-p-div-n-2-pow-n-plus-1>

#problem[Доказать, что для каждого натурального числа $n$ существуют натуральные
  числа $x>n$ и $y$, такие, что $x^x divides y^y$, но
  $x divides.not y$#tr-note[Читается: «$x$ не делит
    $y$».].] <pr:x-pow-x-div-y-pow-y-but-x-not-div-y>

#problem[Доказать, что существует бесконечное число натуральных чисел $n$, для
  которых число $n^2-3$ делится на точный квадрат, больший единицы, и найти
  наименьшее из таких натуральных чисел
  $n$.] <pr:n-squared-minus-3-with-square-divisor>

#problem(star: true)[Доказать, что для нечетных $n$ имеем
  $n divides 2^(n!)-1$.] <pr:odd-n-div-2-pow-n-factorial-minus-1>

#problem[Доказать, что в бесконечной последовательности
  $ 2^n-3 wide (n=2, 3, 4, dots) $
  существует бесконечно много членов, делящихся на 5, и бесконечно #source(19)
  много делящихся на 13, но ни один член этой последовательности не делится на
  $5 dot 13$.] <pr:two-pow-n-minus-3-div-5-and-13-never-65>

#problem(star: true)[Найти два наименьших составных числа $n$, таких, что
  $n divides 2^n-2$ и
  $n divides 3^n-3$.] <pr:least-pseudoprimes-to-bases-2-and-3>

#problem(star: true)[Найти наименьшее натуральное число $n$, такое, что
  $n divides 2^n-2$, но
  $n divides.not 3^n-3$.] <pr:least-pseudoprime-base-2-not-base-3>

#problem[Найти наименьшее натуральное число $n$, такое, что
  $n divides.not 2^n-2$, но
  $n divides 3^n-3$.] <pr:least-pseudoprime-base-3-not-base-2>

#problem[Для каждого натурального числа $a$ найти составное число $n$, такое,
  что $n divides a^n-a$.] <pr:composite-n-div-a-pow-n-minus-a>

#problem[Доказать, что если для целых чисел $a$, $b$ и $c$ имеем
  $9 divides a^3+b^3+c^3$, то по крайней мере одно из чисел $a$, $b$, $c$
  делится на 3.] <pr:nine-div-sum-of-three-cubes>

#problem[Доказать, что если для целых чисел $a_k$ $(k=1, 2, 3, 4, 5)$ имеем:
  $ 9 divides a_1^3+a_2^3+a_3^3+a_4^3+a_5^3, $
  то $3 divides a_1 a_2 a_3 a_4 a_5$.] <pr:nine-div-sum-of-five-cubes>

#problem[Доказать, что если $x$, $y$ и $z$~— натуральные числа, $(x, y)=1$ и
  $x^2+y^2=z^4$, то $7 divides x y$, и что условие $(x, y)=1$ является здесь
  необходимым.] <pr:seven-div-xy-if-x2-plus-y2-eq-z4>

#problem(star: true)[Доказать, что существует бесконечно много пар натуральных
  чисел $x$, $y$, таких, что
  $
    x(x+1) divides y(y+1), quad x divides.not y, quad x+1 divides.not y,
    quad x divides.not y+1, quad x+1 divides.not y+1,
  $
  и найти пару наименьших таких чисел $x$,
  $y$.] <pr:x-x-plus-1-divides-y-y-plus-1-nontrivially>

#problem[Для каждого натурального числа $s <= 25$, а также для числа $s=100$
  найти наименьшее натуральное число $n_s$, имеющее сумму цифр, равную $s$ (в
  десятичной системе счисления), и делящееся на
  $s$.] <pr:least-multiple-of-s-with-digit-sum-s>

#problem(star: true)[Доказать, что для каждого натурального числа $s$ существует
  натуральное число $n$ с суммой цифр $s$ (в десятичной системе счисления),
  делящееся на $s$.] <pr:multiple-of-s-with-digit-sum-s-exists>

#problem(star: true)[Доказать:

  а) что каждое натуральное число имеет натуральных делителей вида $4k+1$ не
  меньше, чем вида $4k+3$;

  б) что существует бесконечно много натуральных чисел, имеющих натуральных
  делителей вида $4k+1$ столько же, сколько и вида $4k+3$;

  в) что существует бесконечно много натуральных чисел, имеющих натуральных
  делителей вида $4k+1$ более, чем вида $4k+3$.
] <pr:divisors-4k-plus-1-versus-4k-plus-3>

#problem[Доказать, что если $a$, $b$ и $c$~— произвольные целые числа, а $n$~—
  натуральное число $>3$, то существует целое число $k$, такое, что ни одно из
  чисел $k+a$, $k+b$ и $k+c$ не делится на
  $n$.] <pr:k-with-k-plus-a-b-c-not-div-n>
