#set document(
  title: "250 задач по элементарной теории чисел",
  author: "В. Серпинский",
  date: none,
)
#import "book-style.typ": appendix-text, book-style
#import "frontmatter/cover.typ": cover
#import "frontmatter/frontispiece.typ": frontispiece
#cover()
#frontispiece()
#show: book-style
// The cover and the portrait insert stand outside the pagination: the title
// is page 1.
#counter(page).update(1)
#import "frontmatter/title.typ": title-page, verso-page
#title-page()
#verso-page()
#include "00-essay.typ"
#include "01-preface.typ"
#include "10-problems.typ"
#include "11-problems-divisibility.typ"
#include "12-problems-coprime.typ"
#include "13-problems-progressions.typ"
#include "14-problems-primes.typ"
#include "15-problems-diophantine.typ"
#include "16-problems-miscellany.typ"
#include "20-solutions.typ"
#include "21-solutions-divisibility.typ"
#include "22-solutions-coprime.typ"
#include "23-solutions-progressions.typ"
#include "24-solutions-primes.typ"
#include "25-solutions-diophantine.typ"
#include "26-solutions-miscellany.typ"
#include "30-translator-notes.typ"
#include "40-appendix.typ"
// The articles of the appendix are printed in petit.
#appendix-text[
  #include "41-appendix-bertrand.typ"
  #include "42-appendix-scherk.typ"
]
#include "80-bibliography.typ"
#include "90-index.typ"
// The contents, the imprint and the catalogue card close the book, as
// printed.
#import "frontmatter/backmatter.typ": catalogue-card, contents, imprint
#contents()
#imprint()
#catalogue-card()
