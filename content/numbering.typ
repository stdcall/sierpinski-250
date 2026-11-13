// The counters of the book, as printed:
// - problems count 1–250 through the book; a solution takes the number of
//   its problem;
// - formulas restart at each problem, solution and translator's note; in the
//   appendix they run through both articles (the note on the title of the
//   second article says so);
// - theorems and lemmas count through the appendix, corollaries restart at
//   each theorem («следствие 1 теоремы 4»);
// - the translator's notes count 1–15;
// - the entries of a list of literature count in their list.
// Problem and solution sections are numbered headings of level 2: the heading
// counter restarts at each chapter (main-defs.typ, unnumbered-chapter).
#let problems = counter("book-problem")
#let formulas = counter("book-formula")
#let theorems = counter("book-theorem")
#let lemmas = counter("book-lemma")
#let corollaries = counter("book-corollary")
#let endnotes = counter("book-endnote")
#let bib-entries = counter("book-bib-entry")
#let family-counter(family) = (
  pr: problems,
  sol: problems,
  eq: formulas,
  th: theorems,
  lem: lemmas,
  cor: corollaries,
  trn: endnotes,
  bib: bib-entries,
).at(family, default: counter("numbered:" + family))

// Every numbered object leaves a record, `<numbered>`, with its family and
// its number; a reference prints the number of the record it reaches, the
// lint checks that every label reaches one of its family.
// `number`: given where it is not the counter's own (a solution has the
// number of its problem).
#let record(family, number: auto, ..extra) = context [#metadata((
  kind: "numbered",
  family: family,
  number: if number == auto {
    (family-counter(family).get().first(),)
  } else { number },
  ..extra.named(),
))<numbered>]
#let record-number(record) = record.value.number
// The record of the object a label is set on: the first record inside it
// (a problem's own record precedes those of its formulas).
#let numbered-record(target) = {
  let found = query(target)
  if found.len() != 1 { return none }
  query(selector(<numbered>).within(target)).at(0, default: none)
}
// The number of a formula as printed, "3" (without the parentheses).
#let formula-number(location) = str(formulas.at(location).first())
// Displays tagged with a sign instead of a number, as printed: the label of
// the display and its tag, «(*)». A tag does not count; a reference
// `@eq:…` prints the tag in parentheses.
#let formula-tags = (
  "eq:power-plus-one-factored": "*",
)
