#import "numbering.typ": (
  corollaries, endnotes, family-counter, formula-number, formula-tags, formulas,
  lemmas, numbered-record, problems, record, record-number, theorems,
)
#import "main-defs.typ": (
  endnote-reading, math-commas, paragraph-indent, petit-size, reference-rules,
  references-in, spaced,
)
#let sequence = [].func()
#let join-pieces(pieces) = sequence(
  pieces
    .map(it => if it.func() == sequence and not it.has("label") {
      it.children
    } else { (it,) })
    .flatten(),
)
#let keep-label(original, rebuilt) = {
  if original.has("label") [#rebuilt#original.label] else { rebuilt }
}

// Put `head` at the start of the first paragraph of `body`.
#let prepend-heading(body, head) = {
  if (
    body.func() in (table, grid, figure, list, enum, terms)
      or (
        body.func() == math.equation and body.block
      )
  ) {
    // The head stands on a line of its own, the distance of a line from the
    // text before it (`above: 0pt` let it run into the last line).
    (
      context block(above: par.spacing, below: 0.95em, sticky: true, {
        set par(first-line-indent: (amount: paragraph-indent, all: true))
        par(head)
      })
        + body
    )
  } else if body.func() == block {
    let fields = body.fields()
    let inner = fields.remove("body")
    block(prepend-heading(inner, head), ..fields)
  } else if body.func() == sequence and body.children.len() > 0 {
    let children = body.children
    let first = children.position(it => (
      it.func()
        not in (
          [ ].func(),
          parbreak,
        )
    ))
    if first == none { join-pieces((head, body)) } else {
      keep-label(body, join-pieces((
        ..children.slice(0, first),
        prepend-heading(children.at(first), head),
        ..children.slice(first + 1),
      )))
    }
  } else { head + body }
}

// A problem, a solution, a statement is a run of ordinary paragraphs, not a
// block of its own, so that Typst's paragraph indent works as in the book: its
// first paragraph and the paragraph after it are indented, and text that
// continues a sentence after a display stays flush left.
#let flush-first(body, indent: 0pt) = {
  let styled(it) = {
    set par(first-line-indent: (amount: indent, all: true))
    it
  }
  let breaks(it) = (
    it.func() in (parbreak, block, grid, table, figure, list, enum, terms)
      or (it.func() == math.equation and it.block)
  )
  if body.func() == sequence and body.children.len() > 0 {
    let end = body.children.position(breaks)
    if end == none { styled(body) } else {
      join-pieces((
        styled(join-pieces(body.children.slice(0, end))),
        ..body.children.slice(end),
      ))
    }
  } else { styled(body) }
}

// Whether `body` ends with a display formula.
#let ends-with-display(body) = {
  if body.func() == math.equation { return body.block }
  if body.func() == sequence {
    let rest = body.children.filter(it => (
      it.func()
        not in (
          [ ].func(),
          parbreak,
          metadata,
        )
    ))
    return rest.len() > 0 and ends-with-display(rest.last())
  }
  if body.has("child") { return ends-with-display(body.child) }
  false
}
// Typst does not indent a paragraph after a display or a block; the book
// indents the paragraph after a problem, a statement or a remark. An empty
// paragraph without spacing restores the chain.
#let paragraph-resume = {
  par(spacing: 0pt)[]
  context v(-par.spacing)
}

// The space above and below a display formula (book-style.typ).
#let display-spacing = 0.8em
// The same after a run of paragraphs that ends with a display: the empty
// paragraph takes over the space below the display, so that it collapses
// with the space of what follows (the larger one stands), as if the empty
// paragraph were not there: a paragraph follows at the distance of the
// display, a heading at its own distance.
#let display-resume = {
  v(-display-spacing)
  par(spacing: display-spacing)[]
}

// A run of paragraphs that opens with its head: the problems and the solutions
// follow one another without extra space, as printed.
#let item-run(body, head) = {
  flush-first(prepend-heading(body, head), indent: paragraph-indent)
  parbreak()
  if ends-with-display(body) { display-resume }
}

// The space around a statement of the appendix and a remark is about half a
// line more than the space between paragraphs. It is weak and collapses with
// the space of a neighbouring statement. A run that ends with a paragraph
// needs nothing more: the next paragraph follows a paragraph and is indented.
#let statement-space = v(0.8em, weak: true)
#let statement-run(body, wrap: it => it) = {
  statement-space
  wrap({
    flush-first(body, indent: paragraph-indent)
    parbreak()
    if ends-with-display(body) { display-resume }
  })
  statement-space
}

// The space above a heading inside the text (a section, «ЛИТЕРАТУРА»): weak
// like the space of a statement, it takes the place of a smaller space before
// it, so that a heading stands at the same distance after a paragraph, a
// display, a remark or a statement. (The space of a block, `above`, would
// give way to the space of a statement.)
#let heading-space(amount) = v(amount, weak: true)

// The places that a problem and its solution link to, for the check of the
// PDF (scripts/check_links.py): the head of every problem, «12.», and every
// number of a solution.
#let solution-link(from, number, target) = metadata((
  kind: "solution-link",
  from: from,
  number: number,
  position: here().position(),
  target-position: if target != none { target.position() },
))

// «12. Доказать, что …»: the number bold, «21*.» for a starred problem. The
// number of a problem with a solution links to the solution. Problems count
// 1–250 through the book; formulas restart at each problem.
#let problem(body, star: false) = {
  problems.step()
  formulas.update(0)
  let head = context {
    let number = problems.get().first()
    record("pr", star: star)
    let found = query(metadata.where(value: (
      kind: "solution",
      number: number,
    )))
    let target = if found.len() > 0 { found.first().location() }
    solution-link("problem", number, target)
    let shown = strong[#number#if star [\*].]
    if target == none { shown } else { link(target, shown) }
    [ ]
  }
  item-run(body, head)
}

// The solution of a problem names it by a native reference,
// `#solution[@pr:slug][…] <sol:slug>`; a joint solution names several,
// `#solution([@pr:a], [@pr:b])[…] <sol:a>`. It prints the numbers of its
// problems, with their stars, bold, each a link to its problem: «12.»,
// «21*.», «1, 2.». A solution has the number of its (first) problem.
#let solution(..arguments) = {
  let parts = arguments.pos()
  let named = arguments.named()
  assert(
    parts.len() >= 2 and named.keys().all(k => k == "continue-formulas"),
    message: "#solution[@pr:slug][…]: the problem by reference, then the text",
  )
  // `continue-formulas: true`: the solution goes on with the numbers of the
  // formulas of the solution before it, as the book prints them (129 after
  // 128).
  let continued = named.at("continue-formulas", default: false)
  let targets = parts.slice(0, -1).map(references-in).flatten()
  assert(
    targets.len() > 0 and targets.all(t => str(t).starts-with("pr:")),
    message: "A solution names its problems by references, #solution[@pr:…]",
  )
  let body = parts.last()
  if not continued { formulas.update(0) }
  let head = context {
    let found = targets.map(target => numbered-record(target))
    let numbers = found.map(it => if it == none { none } else {
      record-number(it).last()
    })
    record("sol", number: (numbers.first(),))
    for number in numbers.filter(n => n != none) {
      metadata((kind: "solution", number: number))
    }
    let shown = found
      .map(problem => {
        if problem == none { return [?] }
        let number = record-number(problem).last()
        let star = problem.value.at("star", default: false)
        // Each number leads back to its problem.
        context {
          solution-link("solution", number, problem.location())
          link(problem.location(), [#number#if star [\*]])
        }
      })
      .join[, ]
    strong[#shown.]
    [ ]
  }
  item-run(body, head)
}

// «П р и м е ч а н и е.» and the whole remark in petit, as printed; a remark
// may stand inside a solution, the text goes on after it. A variant head:
// `#remark(head: [Примечание (А.~Шинцеля).])[…]`, only the word is
// letterspaced.
#let remark(body, head: [Примечание.]) = {
  let opening = {
    show regex("Примечание"): spaced
    head
  }
  statement-run(prepend-heading(body, opening + [ ]), wrap: it => {
    set text(size: petit-size)
    it
  })
}

// The translator's notes at the end of the book: «1 (стр. 21). …» in petit.
// The page is that of the first reference to the note outside the notes,
// `@trn:slug`, and the head links back to it; references from other notes do
// not count. Formulas restart in each note.
#let endnote-link(from, number, target) = metadata((
  kind: "endnote-link",
  from: from,
  number: number,
  position: here().position(),
  target-position: if target != none { target.position() },
))
#let endnote(body) = {
  endnotes.step()
  formulas.update(0)
  endnote-reading.update(true)
  let head = context {
    let number = endnotes.get().first()
    record("trn")
    let places = query(metadata.where(value: (
      kind: "endnote-reference",
      number: number,
      in-note: false,
    )))
    let place = places.at(0, default: none)
    let target = if place != none { place.location() }
    endnote-link("endnote", number, target)
    let printed = if target == none { "?" } else {
      str(counter(page).at(target).first())
    }
    let shown = [#number (стр.~#printed).]
    if target == none { shown } else { link(target, shown) }
    [ ]
  }
  block(above: 0.9em, below: 0.9em, breakable: true, width: 100%, {
    set text(size: petit-size)
    flush-first(prepend-heading(body, head), indent: paragraph-indent)
    parbreak()
  })
  endnote-reading.update(false)
}

// Statements of the appendix: «Т е о р е м а 1.» letterspaced and upright,
// the text upright, as printed. Theorems and lemmas count through the
// appendix, corollaries restart at each theorem. `title`: «Теорема 3
// (Чебышева).»; `numbered: false`: «Л е м м а.», «Теорема (Х. Ф. Шерка).».
#let statement(kind, family, body, numbered: true, title: none) = {
  if numbered { family-counter(family).step() }
  if family == "th" { corollaries.update(0) }
  let head = context {
    if numbered { record(family) }
    let number = if numbered { str(family-counter(family).get().first()) }
    spaced(kind)
    if number != none [~#number]
    if title != none [ (#title)]
    [. ]
  }
  statement-run(prepend-heading(body, head))
}
#let theorem(body, ..args) = statement("Теорема", "th", body, ..args)
#let lemma(body, ..args) = statement("Лемма", "lem", body, ..args)
#let corollary(body, ..args) = statement("Следствие", "cor", body, ..args)

// «Д о к а з а т е л ь с т в о.» A proof with its own head:
// `#proof(head: [Доказательство леммы.])[…]`, «Доказательство формулы
// @eq:…»; only the word «Доказательство» is letterspaced, as printed.
#let proof(body, head: [Доказательство.]) = {
  let opening = {
    show regex("Доказательство"): spaced
    head
  }
  statement-run(prepend-heading(body, opening + [ ]))
}

// A list of literature (the article of the appendix): «ЛИТЕРАТУРА» and the
// numbered entries from references.bib (bibliography-style.typ).
#let bib-group(body) = {
  heading-space(1.4em)
  block(
    width: 100%,
    above: 0pt,
    below: 0.8em,
    sticky: true,
    align(center, upper(body)),
  )
}
// `#literature[#bib-entry[…] <bib:Key> …]`: a list of literature, «ЛИТЕРАТУРА»
// and its entries, numbered from 1 in each list; references from one entry
// to another are not mentions (bibliography-style.typ).
#let literature(body, head: [Литература]) = {
  if head != none { bib-group(head) }
  // Each list counts its entries from 1, and so do the citations of it.
  family-counter("bib").update(0)
  [#metadata(none)<bibliography-start>]
  body
  [#metadata(none)<bibliography-end>]
}
#let bib-number-width = 1.6em
#let bib-entry(body) = {
  family-counter("bib").step()
  context block(width: 100%, above: 0.5em, below: 0.5em, par(
    first-line-indent: 0pt,
    hanging-indent: bib-number-width,
    [#record("bib")#box(
        width: bib-number-width,
        align(right)[#family-counter("bib").get().first().#h(0.35em)],
      )#body],
  ))
}

// Display formulas. A display with an <eq:…> label is numbered «(1)» at the
// right margin, as printed; a display without a label has no number. A
// formula wider than the line is scaled down to it, keeping room for the
// number.
#let fit-display(body, numbered: false) = layout(size => context {
  let tag = [(#formula-number(here()))]
  let reserve = if numbered { 2 * measure(tag).width + 10pt } else { 0pt }
  let available = size.width - reserve
  let formula = math.equation(block: false, math.display(body))
  let width = measure(reference-rules(formula, trace: false)).width
  metadata((kind: "equation-scale", factor: calc.min(1, available / width)))
  if width > available {
    scale(available / width * 100%, reflow: true, formula)
  } else { formula }
})

#let numbered-display(it) = {
  let tag = formula-tags.at(str(it.label), default: none)
  let body = math-commas(it.body)
  math.equation(
    block: true,
    number-align: right + horizon,
    numbering: _ => context text(style: "normal")[(#if tag == none {
        formula-number(here())
      } else { tag })],
    [#metadata((kind: "fitted-equation"))#if tag == none {
        formulas.step()
      }#record("eq", number: if tag == none { auto } else { (tag,) })#if (
        body.has("children") and body.children.any(c => c.func() == linebreak)
      ) { body } else {
        fit-display(body, numbered: true)
      }],
  )
}

// A display of several lines (`\`) is set as written, so that it can break
// between its lines; a one-line display is fitted to the line.
#let unnumbered-display(it) = {
  let body = math-commas(it.body)
  math.equation(
    block: true,
    [#metadata((kind: "fitted-equation"))#if (
        body.has("children") and body.children.any(c => c.func() == linebreak)
      ) { body } else { fit-display(body) }],
  )
}
