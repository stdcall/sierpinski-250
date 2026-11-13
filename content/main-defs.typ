#import "numbering.typ": *

// Anchor N marks the beginning of printed page N − 1 of the edition. The
// title and its verso carry no anchor; the imprint on the last page is
// `#source(161)`.
#let source(n) = context [#metadata((
  kind: "source",
  file-page: n,
  printed-page: str(n - 1),
  position: here().position(),
))]

// The book's type sizes: body text and petit (remarks, notes, the appendix,
// the index, the contents); the first line of a paragraph is indented by the
// same amount in both, as printed.
#let body-size = 11pt
#let petit-size = 9pt
#let paragraph-indent = 7mm

// Numbers in references are semibold, but never lighter than a bold text
// around them.
#let number-text(body) = context {
  let weight = text.weight
  let heavy = (
    weight in ("bold", "extrabold", "black")
      or (type(weight) == int and weight > 600)
  )
  text(weight: if heavy { weight } else { "semibold" }, style: "normal", body)
}

// Keep a reference's invisible position with its first visible word.
// Descriptive references may wrap over several lines.
#let caption-link(body, destination) = {
  if type(body) == str { body = text(body) }
  if body.func() in ([ ].func(), linebreak, parbreak, h, v, metadata) {
    return body
  }
  if body.func() == text and body.has("text") {
    let visible = body.text.match(regex("\\S(?:[\\s\\S]*\\S)?"))
    if visible == none { return body }
    return [#body.text.slice(0, visible.start)#link(
        destination,
        body.text.slice(visible.start, visible.end),
      )#body.text.slice(visible.end)]
  }
  if body.func() == [].func() {
    return body.children.map(it => caption-link(it, destination)).join()
  }
  if body.func() in (emph, strong) {
    let fields = body.fields()
    let inner = fields.remove("body")
    return body.func()(caption-link(inner, destination), ..fields)
  }
  if body.func() == link { body } else { link(destination, body) }
}
#let anchor-caption(body, marker, destination) = {
  if body.func() in ([ ].func(), linebreak, parbreak, h, v, metadata) {
    return (false, body)
  }
  if body.func() == text and body.has("text") {
    let word = body.text.match(regex("\\S+"))
    if word == none { return (false, body) }
    return (
      true,
      [#body.text.slice(0, word.start)#box[
          #marker#link(destination, body.text.slice(word.start, word.end))
        ]#caption-link(body.text.slice(word.end), destination)],
    )
  }
  if body.func() == [].func() {
    let done = false
    let parts = ()
    for child in body.children {
      if done { parts.push(caption-link(child, destination)) } else {
        let (found, content) = anchor-caption(child, marker, destination)
        done = found
        parts.push(content)
      }
    }
    return (done, parts.join())
  }
  if body.func() in (emph, strong, link) {
    let fields = body.fields()
    let (found, content) = anchor-caption(
      fields.remove("body"),
      marker,
      destination,
    )
    return (found, body.func()(content, ..fields))
  }
  (true, box[#marker#link(destination, body)])
}

// Whether the text being set belongs to a translator's note: a reference to
// another note from there does not give the note its page (statements.typ,
// endnote).
#let endnote-reading = state("endnote-reading", false)

// A reference prints the counted number of its target and links to it:
// `@pr:…` the problem's number, `@eq:…` «(3)», `@trn:…` «[5]», `@sec:…` the
// roman number of a section, `@th:…`, `@lem:…`, `@cor:…`, `@bib:…` their
// numbers. A page: `#page-number[@…]` prints the page of any labelled object,
// `<pg:…>` set right after a word marks a place in the text (`@pg:…` prints its
// page as well). A chapter has no number: it is cited descriptively,
// `@ch:essay[очерк]`.
#let reference-body(it, caption, trace: true) = context {
  let target = str(it.target)
  let prefix = target.split(":").first()
  let page-form = it.form == "page" or prefix == "pg"
  let record = if it.element != none and not page-form {
    numbered-record(it.target)
  }
  let number = if page-form and it.element != none {
    (counter(page).at(it.element.location()).first(),)
  } else if record != none { record-number(record) }
  let found = it.element != none and (page-form or record != none)
  let numbered = number != none and number.first() != none
  let pending = not found or (not caption and not numbered)
  let printed = if not numbered { "?" } else if prefix == "sec" {
    numbering("I", number.last())
  } else { str(number.last()) }
  let body = if caption { it.supplement } else if (
    prefix == "eq" and not page-form
  ) {
    text(style: "normal")[(#number-text(printed))]
  } else if prefix == "trn" and not page-form {
    text(style: "normal")[\[#number-text(printed)\]]
  } else { number-text(printed) }
  if not trace { return body }
  let destination = if pending { none } else if (
    page-form or it.element.func() == math.equation
  ) { it.element.location() } else { record.location() }
  let marker = {
    metadata((
      kind: "cross-reference",
      target: target,
      resolved: not pending,
      printed: printed,
      target-position: if not pending { destination.position() },
    ))
    if prefix == "bib" {
      [#metadata((kind: "bibliography-mention", target: target))
        <bibliography-mention>]
    }
    // The place of a reference to a translator's note: the first one outside
    // the notes gives the note the page of its head.
    if prefix == "trn" and numbered and not page-form {
      metadata((
        kind: "endnote-reference",
        number: number.last(),
        in-note: endnote-reading.get(),
      ))
    }
  }
  if caption and not pending {
    return anchor-caption(body, marker, destination).last()
  }
  let anchored = [#marker#body]
  if pending { anchored } else { link(destination, anchored) }
}

#let reference-rules(body, trace: true) = {
  show ref: it => {
    let caption = it.supplement not in (auto, none, [], [°], [′])
    let shown = reference-body(it, caption, trace: trace)
    if caption { shown } else { box(shown) + sym.wj }
  }
  body
}

// The references inside a content: `[@pr:a]`, `[@pr:a, @pr:b]`.
#let references-in(body) = {
  if body.func() == ref { return (body.target,) }
  if body.has("children") { return body.children.map(references-in).flatten() }
  if body.has("body") { return references-in(body.body) }
  ()
}

// `стр.~#page-number[@trn:fermat-numbers]`: the page of a labelled object;
// the reference stays native, so that the editor goes to the target.
#let page-number(body) = {
  let targets = references-in(body)
  assert(
    targets.len() == 1,
    message: "#page-number names one target: #page-number[@label]",
  )
  ref(targets.first(), form: "page")
}

// The name index: an invisible mark right before a name in the text,
// `#nm("Дирихле (Dirichlet P. G. L.)")Дирихле`; the string is the entry exactly
// as the index prints it (index-style.typ builds the index from the marks).
#let nm(entry) = {
  assert(
    type(entry) == str and entry.trim() != "",
    message: "#nm takes the entry of the name index as a string",
  )
  [#metadata((kind: "name-mark", entry: entry))<name-mark>]
}

// The body of a note without the spaces around it, whatever the line breaks of
// the source.
#let trim-spaces(body) = {
  if not body.has("children") { return body }
  let space = [ ].func()
  let children = body.children
  while children.len() > 0 and children.first().func() == space {
    children = children.slice(1)
  }
  while children.len() > 0 and children.last().func() == space {
    children = children.slice(0, -1)
  }
  children.join()
}

// Footnotes, numbered 1, 2, … through each part of the book
// (`unnumbered-chapter` restarts them; the edition restarts them on every
// page, but Typst moves a note that does not fit to the next page and its
// number would no longer fit there), marked «1)» (book-style.typ):
// `#note[…]` as the author of the text wrote it, `#tr-note[…]` the
// translator's, signed «— Прим. перев.» as printed.
#let note-space = h(0.3em)
#let note(body) = footnote(note-space + trim-spaces(body))
#let tr-note(body) = footnote({
  note-space
  trim-spaces(body)
  [~— _Прим.~перев._]
})
// `#editor-note[…]`: a footnote of the editor of the 1968 edition, signed
// «— Прим. ред.» as printed and numbered with the other footnotes; the
// editorial notes of this edition are `#ed-note`, «*1)».
#let editor-note(body) = footnote({
  note-space
  trim-spaces(body)
  [~— _Прим.~ред._]
})

// The editorial notes of this edition: «*1)» in the text and in the note,
// signed «— Прим. ред.»; they do not take a number of the book's footnotes.
#let editorial-note-counter = counter("editorial-note")
#let ed-note(body) = {
  editorial-note-counter.step()
  context {
    let mark = "*" + str(editorial-note-counter.get().first()) + ")"
    footnote(
      numbering: _ => mark,
      {
        note-space
        trim-spaces(body)
        [~— _Прим.~ред._]
      },
    )
    counter(footnote).update(n => n - 1)
  }
}

// A letterspaced word or run-in head, «П р и м е ч а н и е.»; a period ends
// the run without tracking after it.
#let spaced-tracking = 0.22em
// The edges of a letterspaced run. A word space next to it is wider by the
// tracking, so that it stays wider than the space between the letters even
// in a tight justified line («A l f o r d  W. R.», not «A l f o r dW. R.»);
// a punctuation mark keeps close to the last letter, «S i e r p i ń s k i,»,
// as printed. The rule of the spaces (book-style.typ, text-math-rules) sees
// the edge before or after a space and prints no edge.
#let spaced-edge = "\u{2063}"
#let spaced(body) = {
  spaced-edge
  {
    show ".": it => it
    // The hyphen of «Б а р - Х и л л е л» stands in the spacing too: the
    // text around it is set in separate runs, which end without tracking.
    show "-": it => [#h(spaced-tracking)#it#h(spaced-tracking)]
    // No ligature joins letters set apart: «T e u f f e l».
    text(tracking: spaced-tracking, ligatures: false, body)
  }
  spaced-edge
}

// Headings. The body of a heading is the text of its bookmark and of its line
// in the contents; how the heading is printed comes from the metadata at the
// start of its body (book-style.typ reads it):
// - `face`: "sans" bold sans-serif capitals (the essay, the solutions, the
//   notes, the index), "spaced" bold letterspaced capitals («З А Д А Ч И»),
//   "plain" capitals of the text face (the preface), "corner" letterspaced
//   italic capitals at the top right («П Р И Л О Ж Е Н И Е»), "contents"
//   letterspaced capitals («О Г Л А В Л Е Н И Е»);
// - `title`, `subtitle`: the printed title where the contents line differs.
#let heading-role(..fields) = metadata((
  kind: "heading-role",
  ..fields.named(),
))
// The roles of a heading, from the metadata at the start of its body.
#let role-of(it) = {
  let children = if it.body.has("children") { it.body.children } else {
    (it.body,)
  }
  let found = children.find(child => (
    child.func() == metadata
      and type(child.value) == dictionary
      and child.value.at("kind", default: none) == "heading-role"
  ))
  if found == none { (:) } else { found.value }
}
// The body of a heading without its role, with the marks of the name index
// in it: the printed title.
#let heading-text(it) = {
  let children = if it.body.has("children") { it.body.children } else {
    (it.body,)
  }
  children
    .filter(child => {
      not (
        child.func() == metadata
          and type(child.value) == dictionary
          and child.value.at("kind", default: none) == "heading-role"
      )
    })
    .join()
}
// The body of a heading without any metadata: the text of its line in the
// contents (the marks of the index count the title, not the contents).
#let contents-text(it) = {
  let children = if it.body.has("children") { it.body.children } else {
    (it.body,)
  }
  children
    .filter(child => child.func() != metadata)
    .map(child => if child.func() == linebreak [ ] else { child })
    .join()
}

// Set by a chapter heading and cleared by the next heading of level 2: the
// first article of the appendix shares the page of «ПРИЛОЖЕНИЕ».
#let after-chapter = state("after-chapter", false)

// A chapter-like part of the book: it starts a new page and restarts the
// numbering of its sections. `toc`: the line of the contents and the
// bookmark, where it differs from the printed title (the essay: «И. Г.
// Мельников. Выдающийся …»); `subtitle`: printed in italics under the title;
// `before`: what the book prints above the title on the same page (the
// epigraph of the preface); `listed: false`: the part has no line of its own
// in the contents (the problems and the solutions: the contents lists their
// sections).
#let unnumbered-chapter(
  title,
  toc: none,
  subtitle: none,
  face: "sans",
  before: none,
  listed: true,
  outlined: true,
  bookmarked: auto,
) = {
  pagebreak(weak: true)
  counter(heading).update(0)
  // The footnotes of a part count from 1.
  counter(footnote).update(0)
  // The appendix starts its formulas and statements afresh.
  formulas.update(0)
  theorems.update(0)
  lemmas.update(0)
  corollaries.update(0)
  before
  heading(
    level: 1,
    numbering: none,
    outlined: outlined,
    bookmarked: bookmarked,
    [#heading-role(
        face: face,
        title: if toc == none { none } else { title },
        subtitle: subtitle,
        listed: listed,
      )#if toc == none { title } else { toc }],
  )
  after-chapter.update(true)
}

// «I. Делимость чисел»: a section of the problems, and the section of the
// solutions with the same title; numbered I–VI within its part, on the page
// where the text stands.
#let section-heading(title, part) = {
  heading(
    level: 2,
    numbering: (..numbers) => numbering("I.", numbers.pos().last()),
    [#heading-role(face: "section", part: part)#title],
  )
  after-chapter.update(false)
}
#let problem-section(title) = section-heading(title, "problems")
#let solution-section(title) = section-heading(title, "solutions")

// An article of the appendix: a new page (the first one shares the page of
// «ПРИЛОЖЕНИЕ»), the title in bold capitals, the author letterspaced under it.
// `note`: a footnote on the title, `note: [#tr-note[…]]`; it is printed with
// the title and kept out of the bookmark.
#let article(title, author: none, note: none) = {
  context if not after-chapter.get() { pagebreak(weak: true) }
  heading(
    level: 2,
    numbering: none,
    [#heading-role(
        face: "article",
        author: author,
        note: note,
      )#title],
  )
  after-chapter.update(false)
}

// The signature under the essay and the preface: in italics on the right.
#let signature(name) = block(
  width: 100%,
  above: 2.2em,
  align(right, emph(name)),
)

// The epigraph above the title of the preface: petit, on the right.
#let epigraph(body) = align(right, block(width: 62%, {
  set text(size: petit-size)
  set par(
    justify: true,
    first-line-indent: (amount: paragraph-indent - 2mm, all: true),
  )
  // A paragraph of its own, so that its first line is indented.
  align(left, [#body#parbreak()])
}))

// A document quoted in the essay, «Д И П Л О М»: the head letterspaced in the
// middle, the text set in from the left margin.
#let diploma(body, head: [Диплом]) = {
  block(
    width: 100%,
    above: 1.6em,
    below: 0.9em,
    sticky: true,
    align(center, spaced(upper(head))),
  )
  // Every paragraph of the document opens with an indent, the first one
  // too, as printed.
  pad(left: 9mm, {
    set par(first-line-indent: (amount: paragraph-indent, all: true))
    body
  })
  // The paragraph after the document opens with an indent.
  par(spacing: 0pt)[]
  context v(-par.spacing)
}

// A new paragraph that the book indents right after a display formula:
// `#indent[Таким образом, …]`. Typst indents no paragraph after a display,
// and there the book's paragraphs are either new (indented) or the
// continuation of the sentence before the display (flush left), so the
// indent is written, only where the book prints it.
#let indent(body) = {
  set par(first-line-indent: (amount: paragraph-indent, all: true))
  body
  parbreak()
}

// The atoms of the top level of a formula: nested sequences (the parser
// groups «(n-1)!» as one) are opened.
#let top-level(body) = if body.func() == [].func() {
  body.children.map(top-level).flatten()
} else { (body,) }
// A word in a formula after a comma keeps the word space of the source, as
// printed: «kp, откуда p+1», «12k+3, то n». Typst would set only the thin
// space of punctuation; a comma followed by a word is therefore set as an
// ordinary sign, and the space of the source stands. So is a decimal comma,
// «0,30103», which has no space after it.
#let math-word(child) = {
  let word = if child != none { child.at("text", default: none) }
  (
    type(word) == str
      and word.clusters().len() > 1
      and word.match(regex("^\p{L}+$")) != none
  )
}
#let digits(child, at-end) = {
  let value = if child != none { child.at("text", default: none) }
  (
    type(value) == str
      and value.match(regex(if at-end { "\\d$" } else { "^\\d" })) != none
  )
}
#let word-commas(children) = {
  let space = [ ].func()
  children
    .enumerate()
    .map(((index, child)) => {
      let before = if index > 0 { children.at(index - 1) }
      let next = children.at(index + 1, default: none)
      let after = children.at(index + 2, default: none)
      // A sign of a formula is a `symbol` element, a word a `text`.
      let comma = child.at("text", default: none) == ","
      // A decimal comma, «0,30103»: digits on both sides without a space in
      // the source; a list «1, 2, 3» has its spaces.
      let decimal = comma and digits(before, true) and digits(next, false)
      let before-word = (
        comma and next != none and next.func() == space and math-word(after)
      )
      if decimal or before-word { math.class("normal", ",") } else { child }
    })
}
// The commas of a whole formula: in every sequence, also inside delimiters,
// scripts, fractions and roots (`10^(0,597 dots)`).
#let math-commas(body) = {
  let kind = body.func()
  if kind == [].func() {
    word-commas(body.children.map(math-commas)).join()
  } else if kind == math.lr {
    let fields = body.fields()
    let inner = fields.remove("body")
    math.lr(math-commas(inner), ..fields)
  } else if kind == math.attach {
    let fields = body.fields()
    let base = fields.remove("base")
    for key in ("t", "b", "tl", "tr", "bl", "br") {
      if key in fields { fields.insert(key, math-commas(fields.at(key))) }
    }
    math.attach(math-commas(base), ..fields)
  } else if kind == math.frac {
    let fields = body.fields()
    let num = fields.remove("num")
    let denom = fields.remove("denom")
    math.frac(math-commas(num), math-commas(denom), ..fields)
  } else if kind == math.root {
    let fields = body.fields()
    let radicand = fields.remove("radicand")
    math.root(fields.at("index", default: none), math-commas(radicand))
  } else { body }
}

// The letters of the book's formulas that are not Typst's own.
// «(mod 5)» needs nothing: a global rule (book-style.typ) sets the space before
// a parenthesis that opens with `mod`, and `divides` is the bar of
// divisibility, «7 | a²+b²».
