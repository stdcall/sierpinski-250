// В. Серпинский, «Теорема Шерка», printed pages 155–156, with its list of
// literature («ЛИТЕРАТУРА», four entries, the records in references.bib).
#import "main-defs.typ": *
#import "statements.typ": *
#import "bibliography-style.typ": bib-description

#article(
  author: [В.~Серпинский],
  note: note[Перевод извлечения из книги: W.~#nm(
      "Серпинский (Sierpiński W.)",
    )#spaced[Sierpiński]. Elementary theory of numbers. Warszawa, 1964,
    стр.~140—142. В переводе номера формул продолжают нумерацию формул
    предыдущей статьи. Ссылки на теоремы и формулы предыдущей статьи делаются
    без упоминания статьи.],
)[Теорема #nm("Шерк (Scherk H. F.)")Шерка] <sec:scherk>

#source(156)#theorem(
  numbered: false,
  title: [Х.~Ф.~#nm("Шерк (Scherk H. F.)")Шерка],
)[Для каждого натурального числа $n$ при соответствующем выборе знаков «$+$» или
  «$-$» имеем:
  $
    p_(2n) = 1 plus.minus p_1 plus.minus p_2 plus.minus dots
    plus.minus p_(2n-2) + p_(2n-1)
  $ <eq:scherk-even-index>
  и
  $
    p_(2n+1) = 1 plus.minus p_1 plus.minus p_2 plus.minus dots
    plus.minus p_(2n-1) + 2p_(2n) .
  $ <eq:scherk-odd-index>
]

Эти формулы были найдены#tr-note[Но не доказаны~— вопреки сказанному (по моей
  вине) на стр.~30 книги #nm("Серпинский (Sierpiński W.)")Серпинского «Что мы
  знаем и чего не знаем о простых числах» (М., 1963).] #nm(
  "Шерк (Scherk H. F.)",
)Шерком [@bib:Scherk1833] в 1830~г. Доказательство их опубликовал С.~С.~#nm(
  "Пиллаи (Pillai S. S.)",
)Пиллаи [@bib:Pillai1928] в 1928~г. Доказательство, предлагаемое здесь, было
опубликовано #nm("Серпинский (Sierpiński W.)")мною [@bib:Sierpinski1952] в
1952~г. Сходное доказательство опубликовал Э.~#nm(
  "Тойфель (Teuffel E.)",
)Тойфель [@bib:Teuffel1955] в 1955~г.

#proof[Будем говорить, что бесконечная последовательность $q_1, q_2, dots$
  обладает свойством $P$, если она есть возрастающая последовательность
  натуральных чисел, за исключением первого члена нечетных, такая, что
  $
    q_1=2, q_2=3, q_3=5, q_4=7, q_5=11, q_6=13, q_7=17
  $ <eq:property-p-initial-terms>
  и
  $ q_(n+1) < 2q_n $ <eq:property-p-doubling-bound>
  для $n=1, 2, dots$.

  В частности, принимая во внимание следствие~@cor:next-prime-below-double
  теоремы~@th:next-but-one-prime-below-double, заключаем, что последовательность
  $q_n=p_n$ (для $n=1, 2, dots$) обладает свойством $P$. Таким образом, чтобы
  доказать теорему #nm("Шерк (Scherk H. F.)")Шерка, достаточно доказать, что при
  соответствующем выборе знаков формулы~@eq:scherk-even-index
  и~@eq:scherk-odd-index имеют место для любой последовательности, обладающей
  свойством $P$.]

#lemma(numbered: false)[Если $q_1, q_2, dots$~— бесконечная последовательность,
  обладающая свойством $P$, то для $n>=3$ каждое натуральное нечетное число
  $<= q_(2n+1)$ при соответствующем выборе знаков «$+$» или «$-$» представимо в
  форме
  $
    plus.minus q_1 plus.minus q_2 plus.minus dots plus.minus q_(2n-1) + q_(2n) .
  $
]

#proof(head: [Доказательство леммы.])[На основании~@eq:property-p-initial-terms
  заключаем, что лемма справедлива для $n=3$. Действительно,
  $
    1 & = -q_1+q_2+q_3-q_4-q_5+q_6, quad & 11 & = q_1-q_2-q_3-q_4+q_5+q_6, \
    3 & = q_1-q_2-q_3+q_4-q_5+q_6,       & 13 & = q_1-q_2+q_3+q_4-q_5+q_6, \
    5 & = q_1+q_2+q_3-q_4-q_5+q_6,       & 15 & = -q_1+q_2+q_3+q_4-q_5+q_6, \
    7 & = -q_1-q_2-q_3-q_4+q_5+q_6,      & 17 & = q_1+q_2-q_3-q_4+q_5+q_6. \
    9 & = q_1+q_2-q_3+q_4-q_5+q_6,
  $
  Заметим, что для $n=2$ лемма не имеет места, так как ни при одной комбинации
  знаков «$+$» или «$-$» равенство
  $5 = plus.minus 2 plus.minus 3 plus.minus 5 + 7$ невозможно.

  Предположим теперь, что лемма справедлива для натурального числа $n>=3$, и
  пусть $2k-1$~— нечетное число $<= q_(2n+3)$. На
  основании~@eq:property-p-doubling-bound имеем $q_(2n+3)<2q_(2n+2)$ и поэтому
  $-q_(2n+2)<2k-1-q_(2n+2)<q_(2n+2)$.

  Следовательно, можно выбрать знак «$+$» или «$-$» так, чтобы было
  $0 <= plus.minus (2k-1-q_(2n+2)) < q_(2n+2)$.
  Согласно~@eq:property-p-doubling-bound имеем $q_(2n+2)<2q_(2n+1)$ и потому
  $
    -q_(2n+1) <= plus.minus (2k-1-q_(2n+2)) - q_(2n+1) < q_(2n+1);
  $
  #source(157)поэтому можно выбрать знак «$+$» или «$-$» так, что
  $
    0 <= plus.minus {plus.minus (2k-1-q_(2n+2)) - q_(2n+1)} <= q_(2n+1).
  $ <eq:scherk-lemma-middle-term>
  Так как каждое из чисел $q_(2n+1)$ и $q_(2n+2)$ нечетно, то число, занимающее
  в неравенствах~@eq:scherk-lemma-middle-term среднее положение, есть
  натуральное нечетное число $<= q_(2n+1)$. Следовательно, на основании
  индуктивного предположения, что лемма справедлива для числа $n$, мы можем
  заключить, что при соответствующем выборе знаков «$+$» или «$-$» имеет место
  равенство
  $
    plus.minus {plus.minus (2k-1-q_(2n+2)) - q_(2n+1)}
    = plus.minus q_1 plus.minus q_2 plus.minus dots plus.minus q_(2n-1)
    + q_(2n) .
  $
  Отсюда при соответствующем выборе знаков «$+$» или «$-$» получаем:
  $
    2k-1 = plus.minus q_1 plus.minus q_2 plus.minus dots plus.minus q_(2n)
    plus.minus q_(2n+1) + q_(2n+2),
  $
  что доказывает справедливость леммы для числа $n+1$ и одновременно при помощи
  индукции~— для всех натуральных чисел $n>=3$.]

#corollary(numbered: false)[При подходящем выборе знаков «$+$» или «$-$» имеем:
  $
    q_(2n+1) = plus.minus q_1 plus.minus q_2 plus.minus dots
    plus.minus q_(2n-1) + q_(2n) .
  $ <eq:scherk-corollary>
]

#proof(head: [Доказательство следствия.])[Так как $q_(2n+1)$~— нечетное
  натуральное число, то для $n>=3$ формула~@eq:scherk-corollary непосредственно
  следует из леммы. Для $n=1$ и $n=2$ прямой подсчет показывает, что если
  учесть~@eq:property-p-initial-terms, то $q_3=q_1+q_2$ и
  $q_5=q_1-q_2+q_3+q_4$.]

Докажем теперь справедливость формул~@eq:scherk-even-index
и~@eq:scherk-odd-index.

#proof(head: [Доказательство формулы~@eq:scherk-odd-index.])[Для $n>=3$ число
  $q_(2n+1)-q_(2n)-1$ согласно~@eq:property-p-doubling-bound есть нечетное
  натуральное число $<q_(2n+1)$. Поэтому, на основании леммы, при
  соответствующем выборе знаков «$+$» или «$-$» имеем
  $q_(2n+1)-q_(2n)-1 = plus.minus q_1 plus.minus q_2 plus.minus dots
  plus.minus q_(2n-1)+q_(2n)$, откуда (при $q_i=p_i$, $i=1, 2, dots$) следует
  формула~@eq:scherk-odd-index. Для $n=1$ и $n=2$ непосредственный подсчет
  показывает, что $q_3=1-q_1+2q_2$, $q_5=1-q_1+q_2-q_3+2q_4$. Таким образом,
  формула~@eq:scherk-odd-index справедлива для всех натуральных чисел $n$.]

#proof(head: [Доказательство формулы~@eq:scherk-even-index.])[На
  основании~@eq:property-p-doubling-bound имеем $q_(2n+2)<2q_(2n+1)$ и замечаем,
  что $q_(2n+2)-q_(2n+1)-1$ есть нечетное натуральное число $<q_(2n+1)$. Теперь,
  применяя лемму, для $n>=3$ при подходящем выборе знаков «$+$» или «$-$» имеем:
  $
    q_(2n+2)-q_(2n+1)-1 = plus.minus q_1 plus.minus q_2 plus.minus dots
    plus.minus q_(2n-1)+q_(2n),
  $
  откуда
  $
    q_(2n+2) = 1 plus.minus q_1 plus.minus q_2 plus.minus dots
    plus.minus q_(2n-1) + q_(2n) + q_(2n+1) .
  $ <eq:scherk-q-even-index>
  Кроме того, учитывая~@eq:property-p-initial-terms, имеем:
  $
    q_2=1+q_1, q_4=1-q_1+q_2+q_3, q_6=1+q_1-q_2-q_3+q_4+q_5,
  $
  что доказывает формулу~@eq:scherk-q-even-index для $n=0$, 1 и 2. Итак,
  формула~@eq:scherk-q-even-index верна для $n=0, 1, 2, dots$ и, следовательно
  (так как $q_i=p_i$, $i=1, 2, dots$), верна формула~@eq:scherk-even-index для
  $n=1, 2, 3, dots$. Таким образом, теорема #nm("Шерк (Scherk H. F.)")Шерка
  доказана.]

#literature[
  #bib-entry[#nm("Шерк (Scherk H. F.)")#bib-description(
      "Scherk1833",
    )] <bib:Scherk1833>
  #bib-entry[#nm("Пиллаи (Pillai S. S.)")#bib-description(
      "Pillai1928",
    )] <bib:Pillai1928>
  #bib-entry[#nm("Серпинский (Sierpiński W.)")#bib-description(
      "Sierpinski1952",
    )] <bib:Sierpinski1952>
  #bib-entry[#nm("Тойфель (Teuffel E.)")#bib-description(
      "Teuffel1955",
    )] <bib:Teuffel1955>
]
