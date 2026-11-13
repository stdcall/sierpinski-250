#import "main-defs.typ": (
  body-size, contents-text, heading-text, math-commas, paragraph-indent,
  petit-size, reference-rules, role-of, spaced, spaced-edge, spaced-tracking,
  top-level,
)
#import "statements.typ": (
  display-spacing, heading-space, numbered-display, paragraph-resume,
  unnumbered-display,
)

// The page: 70×90/16, trimmed 170×215 mm, as printed. The type area is
// 128×162.5 mm with the folio centred about 6 mm under the last line; there
// are no running heads.
#let page-width = 170mm
#let page-height = 215mm
#let body-margin = (x: 21mm, top: 22mm, bottom: 30.5mm)
#let sans = "Liberation Sans"

// The folio at the bottom in the middle; there are no running heads.
#let folio = context align(center, text(
  size: body-size,
  counter(
    page,
  ).display(),
))

// An inline formula may break after a relation or an operator of its top
// level, as in TeX and in the book, but never inside a pair of delimiters:
// Typst would break «9(2k +⏎1)» or «(a +⏎n, b + n)». Each delimited group of
// the top level is therefore kept whole in a box, as a formula of its own;
// at the top level of an inline formula this is the size of the text, so
// nothing changes but the line breaks. Groups inside scripts and fractions
// are parts of an unbreakable frame anyway. A mark at the start of the body
// tells the rebuilt formula and its groups from the formula as written.
#let group-mark = "unbroken-group"
#let formula-mark = "unbroken-formula"
#let leading-mark(it) = {
  let children = if it.body.func() == [].func() { it.body.children } else {
    (it.body,)
  }
  let first = children.at(0, default: none)
  if first != none and first.func() == metadata { first.value }
}
// «(mod 13)»: a parenthesis that opens with `mod`. It has nothing to break
// at; the space before it comes from the rule of the delimiters
// (text-math-rules), once, so it is left out of the boxes.
#let modulus-group(lr) = {
  let children = if lr.body.has("children") { lr.body.children } else {
    (lr.body,)
  }
  let inner = children.filter(child => child.func() != [ ].func())
  (
    inner.len() > 1
      and inner.at(1).func() == math.op
      and inner.at(1).text == [mod]
  )
}
#let keep-groups(it) = {
  let children = top-level(math-commas(it.body))
  let space = [ ].func()
  let boxed = children.map(child => (
    child.func() == math.lr and not modulus-group(child)
  ))
  // A word of text next to a group keeps its space, as Typst sets it
  // («"если" (a, b)=1»); between atoms a space of the source is not set
  // («x_8 (n)», «f_i lr((x))»), and next to a box it would be.
  let word(index) = {
    let child = if index >= 0 { children.at(index, default: none) }
    (
      child != none and child.func() == text and child.text.clusters().len() > 1
    )
  }
  let kept = ()
  for (index, child) in children.enumerate() {
    if child.func() == space {
      let before = index > 0 and boxed.at(index - 1)
      let after = boxed.at(index + 1, default: false)
      if (before and not word(index + 1)) or (after and not word(index - 1)) {
        continue
      }
    }
    kept.push(if boxed.at(index) {
      box(math.equation(block: false, [#metadata(group-mark)#child]))
    } else { child })
  }
  math.equation(block: false, [#metadata(formula-mark)#kept.join()])
}

// An inline formula taller than the text line takes the room it needs, so
// that it does not run into the neighbouring lines; also used by the
// corrections list.
#let measured-equation(it) = context {
  if text.top-edge == "bounds" and text.bottom-edge == "bounds" {
    return box(it)
  }
  // As in TeX, a line is opened up only where the formula would otherwise
  // reach into the lines above or below: above about 0.85em (a fraction, a
  // tall superscript, a tower of exponents) or more than 0.38em below the
  // baseline.
  let ink = measure({
    set text(top-edge: "bounds", bottom-edge: "bounds")
    it
  })
  let above = measure({
    set text(top-edge: "bounds", bottom-edge: "baseline")
    it
  }).height
  let tall = above > 0.85em.to-absolute()
  let deep = ink.height - above > 0.38em.to-absolute()
  let equation = if tall or deep {
    text(
      top-edge: if tall { "bounds" } else { "cap-height" },
      bottom-edge: if deep { "bounds" } else { "baseline" },
      it,
    )
  } else { it }
  // Keep short inline relations intact at line/page boundaries; long
  // equations retain native mathematical line breaking. Letters joined to
  // a formula ("$n$-й") stay on its line.
  if ink.width <= 6em.to-absolute() { box(equation) } else { equation }
  sym.wj
}

// The rule of the inline formulas: keep the groups, then measure.
#let inline-equation(it) = {
  let mark = leading-mark(it)
  if mark == group-mark { it } else if mark != formula-mark {
    keep-groups(it)
  } else { measured-equation(it) }
}
// Capitals of the text, not of the formulas in a title.
#let upper-text(body) = {
  if body.func() == math.equation { body } else if body.func() == [].func() {
    body.children.map(upper-text).join()
  } else if body.func() == text { upper(body) } else if (
    body.func()
      in (
        emph,
        strong,
      )
  ) {
    let fields = body.fields()
    let inner = fields.remove("body")
    body.func()(upper-text(inner), ..fields)
  } else { body }
}

// Whether a pair of delimiters grows, as printed: around a fraction at its
// own level, «[3/4]», or around a pair that grows itself,
// «∑([2n/p^k] − 2[n/p^k])».
#let has-fraction(body) = {
  if body.func() == math.frac { return true }
  if body.func() == math.lr { return has-fraction(body.body) }
  if body.has("children") { return body.children.any(has-fraction) }
  if body.has("body") { return has-fraction(body.body) }
  if body.has("base") { return has-fraction(body.base) }
  false
}

// Rules of the text and of formulas, shared by the book and the
// corrections sheet.
#let text-math-rules(body) = {
  // Compound abbreviations are not broken inside, whatever the space of the
  // source (plain or `~`): «т. е.», «т. д.», «т. п.», «т. о.», «ч. т. д.»,
  // «ч. и т. д.», «и. о.», «н. э.»; as a whole an abbreviation may go to the
  // next line.
  show regex(
    "ч\\.[ \u{a0}]и[ \u{a0}]т\\.[ \u{a0}]д\\.|ч\\.[ \u{a0}]т\\.[ \u{a0}]д\\."
      + "|[тТ]\\.[ \u{a0}][едпо]\\.|и\\.[ \u{a0}]о\\.|н\\.[ \u{a0}]э\\.",
  ): it => box(it)
  // A one-letter word (в, к, с, у, о, а, и, я) is tied to the next word, as
  // in Russian typesetting, with a plain space in the source: no line ends
  // with it.
  show regex("\\b[вкусоаияВКУСОАИЯ] "): it => [#it.text.first()~]
  // A text hyphen following inline math belongs to the preceding symbol.
  show regex("-"): it => [#text("\u{2060}")#it]
  // No line begins with a dash: «Пуанкаре—Биркгофа», «$b$~— целые».
  show "—": it => [#sym.wj#it]
  // No line breaks inside a range of numbers, «1905—1908», «стр. 247—352»,
  // or after the hyphen of «40-летием».
  // Word joiners, not a box: a box would open a break at its own edges.
  show regex("\d[—–]\d|\d-\p{L}"): it => it.text.clusters().join("\u{2060}")
  // A word space at an edge of a letterspaced run (main-defs.typ, spaced)
  // is wider by the tracking: «A l f o r d  W. R.», «А.  Ф р е н к е л ь  и»;
  // a plain or a non-breaking space stays what it is, and it still stretches,
  // shrinks and ends a line like any space. An edge next to punctuation or
  // at the start or end of a paragraph prints nothing.
  show regex(
    spaced-edge + "[ \u{a0}]|[ \u{a0}]" + spaced-edge + "|" + spaced-edge,
  ): it => {
    let space = it.text.replace(spaced-edge, "")
    if space != "" { text(spacing: 100% + spaced-tracking, space) }
  }
  // Words inside formulas («для», «при») take the text face; STIX Two Math
  // has no Cyrillic.
  show math.equation: set text(font: ("STIX Two Math", "Libertinus Serif"))
  // Delimiters keep their size around indices, as in TeX, but grow around a
  // fraction, as printed: «[3/4]», «6[x(x+1)(x+2)/1·2·3 + x + 3]». The colon
  // of "f: A -> B" is punctuation; ≥ and ≤ are slanted, as printed.
  set math.lr(size: 1em)
  // One rule for all formulas, outside the rule of the equations: rules set
  // inside it would apply once more in every formula built from another
  // (the fitted displays, the kept groups of inline formulas).
  show math.lr: lr => {
    // «n ≡ 1 (mod 5)»: the parenthesis of a modulus stands off from the
    // congruence by a word space, as printed, inline and in a display.
    let modulus = modulus-group(lr)
    // «[mod (2^32-1)]»: the operator keeps a thin space before a group, as
    // before a number.
    let children = top-level(lr.body)
    let spaced-mod = children
      .enumerate()
      .map(((index, child)) => {
        let rest = children.slice(index + 1).filter(c => c.func() != [ ].func())
        if (
          child.func() == math.op
            and child.text == [mod]
            and rest.len() > 0
            and rest.first().func() == math.lr
        ) { (child, h(0.17em)) } else { (child,) }
      })
      .flatten()
    let body = if spaced-mod.len() != children.len() {
      spaced-mod.join()
    } else {
      lr.body
    }
    let grows = lr.size != 100% and has-fraction(lr.body)
    let shown = if body != lr.body or grows {
      math.lr(body, size: if grows { 100% } else { lr.size })
    } else { lr }
    if modulus [#h(0.3em)#shown] else { shown }
  }
  show math.equation: it => {
    show ":": math.class("punctuation", ":")
    show "≥": sym.gt.eq.slant
    show "≤": sym.lt.eq.slant
    // The bar of divisibility, `divides`: «7 | a²+b²» with the medium space
    // of a binary sign on both sides, as printed (a relation would take the
    // wider space of «=»).
    show "∣": math.class("binary", "∣")
    show "∤": math.class("binary", "∤")
    // A footnote mark inside a formula is set as in the text: a superscript
    // of the text face (STIX Two Math has no superscript figures, and a
    // synthesized one stands small and low), wherever it stands in the
    // formula.
    show footnote: it => box({
      set text(font: "Libertinus Serif")
      set super(typographic: false)
      it
    })
    // Emphasised words inside a formula in the italic of the text face;
    // STIX Two Math has no Cyrillic italic.
    show emph: e => text(font: "Libertinus Serif", style: "italic", e.body)
    it
  }
  show math.equation.where(block: false): inline-equation
  body
}

// The ways a heading is printed (main-defs.typ, heading-role).
#let chapter-sink = 6mm
#let chapter-head(face, shown, subtitle) = {
  v(chapter-sink)
  let printed = if face == "sans" {
    text(
      font: sans,
      weight: "bold",
      size: 11pt,
      tracking: 0.02em,
      upper-text(
        shown,
      ),
    )
  } else if face == "spaced" {
    text(weight: "bold", size: 12pt, tracking: 0.45em, upper-text(shown))
  } else if face == "contents" {
    text(tracking: 0.3em, upper-text(shown))
  } else { upper-text(shown) }
  let below = if subtitle != none { 6mm } else if face == "spaced" {
    6mm
  } else if face in ("plain", "contents") { 7mm } else { 10mm }
  block(
    width: 100%,
    above: 0pt,
    below: below,
    sticky: true,
    align(center, printed),
  )
  if subtitle != none {
    block(width: 100%, above: 0pt, below: 15mm, sticky: true, align(
      center,
      emph(subtitle),
    ))
  }
}
#let chapter-title(it, role) = {
  let face = role.at("face", default: "sans")
  let title = role.at("title", default: none)
  let shown = if title == none { heading-text(it) } else { title }
  let subtitle = role.at("subtitle", default: none)
  set par(first-line-indent: 0pt, justify: false, leading: 0.9em)
  // «П Р И Л О Ж Е Н И Е» at the top right; the first article follows well
  // below it on the same page.
  if face == "corner" {
    block(width: 100%, above: 0pt, below: 38mm, sticky: true, align(
      right,
      text(style: "italic", spaced(upper-text(shown))),
    ))
  } else { chapter-head(face, shown, subtitle) }
}

#let section-title(it) = {
  let number = counter(heading).at(it.location()).last()
  set par(first-line-indent: 0pt, justify: false)
  // The same space above the heading after a paragraph, a display, a remark
  // or a statement (statements.typ, heading-space).
  heading-space(1.5em)
  block(
    width: 100%,
    above: 0pt,
    below: 0.75em,
    sticky: true,
    align(center, text(font: sans, weight: "bold", size: 10.5pt)[
      #numbering("I.", number)~#heading-text(it)
    ]),
  )
}

#let article-title(it, role) = {
  set par(first-line-indent: 0pt, justify: false, leading: 0.6em)
  let author = role.at("author", default: none)
  block(width: 100%, above: 0pt, below: 4mm, sticky: true, align(
    center,
    text(font: sans, weight: "bold", size: 9.5pt, tracking: 0.02em)[
      #upper-text(heading-text(it))#role.at("note", default: none)
    ],
  ))
  if author != none {
    // «В. С е р п и н с к и й»: the surname letterspaced, the initials not.
    block(width: 100%, above: 0pt, below: 9mm, sticky: true, align(
      center,
      text(weight: "bold", {
        show regex("\p{L}{2,}"): spaced
        author
      }),
    ))
  }
}

#let book-style(body) = {
  set page(
    width: page-width,
    height: page-height,
    margin: body-margin,
    numbering: "1",
    header: none,
    footer: folio,
    footer-descent: 3.6mm,
  )
  set text(font: "Libertinus Serif", size: body-size, lang: "ru")
  set par(
    justify: true,
    leading: 0.47em,
    spacing: 0.47em,
    first-line-indent: paragraph-indent,
  )
  // Every heading leaves a record: a label on a heading reaches it
  // (numbering.typ); the sections of the problems and of the solutions
  // carry their roman number, the other headings none.
  show heading: it => {
    let numbered = it.numbering != none
    context [#metadata((
      kind: "numbered",
      family: "heading",
      level: it.level,
      number: if numbered {
        (counter(heading).at(it.location()).last(),)
      } else { none },
    ))<numbered>]
    // The faces of the headings set their own weight and size.
    set text(weight: "regular", size: body-size)
    let role = role-of(it)
    let face = role.at("face", default: none)
    if it.level == 1 { chapter-title(it, role) } else if face == "article" {
      article-title(it, role)
    } else if face == "section" { section-title(it) } else {
      block(width: 100%, sticky: true, strong(it.body))
    }
    paragraph-resume
  }
  show: text-math-rules
  // A display of several lines (`\`) may break between its lines across
  // pages, as the docs of math.equation describe; a one-line display stays
  // whole.
  show math.equation.where(block: true): set block(
    above: display-spacing,
    below: display-spacing,
    breakable: true,
  )
  show math.equation.where(block: true): it => {
    let children = if it.body.has("children") { it.body.children } else {
      (it.body,)
    }
    let fitted = children.any(child => (
      child.func() == metadata
        and child.value.at("kind", default: none) == "fitted-equation"
    ))
    if fitted { it } else if (
      it.has("label") and str(it.label).starts-with("eq:")
    ) {
      numbered-display(it)
    } else { unnumbered-display(it) }
  }
  set enum(indent: paragraph-indent, numbering: (..n) => text(
    style: "normal",
    numbering("1)", ..n),
  ))
  set list(indent: paragraph-indent)
  show figure: set block(above: 1.6em, below: 1.6em)
  show figure.caption: set text(size: 0.9em)
  // Footnotes as printed: petit, the first line indented (`indent` of the
  // entry), a word space after the mark (the note helpers of main-defs.typ),
  // a short rule above. The mark is «1)» as a superscript in the text and in
  // the note, like «*1)» of the editorial notes: a bare figure after a
  // formula would read as an exponent, «x³ − 3¹». All marks are set as one
  // kind of superscript, the text face scaled and raised, since the face has
  // superior forms of figures and parentheses but none of «*».
  set footnote(numbering: "1)")
  show footnote: set super(typographic: false)
  show footnote.entry: set super(typographic: false)
  set footnote.entry(
    indent: paragraph-indent,
    gap: 0.35em,
    clearance: 1.1em,
    separator: line(length: 18mm, stroke: 0.4pt),
  )
  show footnote.entry: set text(size: petit-size)
  show: reference-rules
  body
}

// The appendix is printed in petit, as printed.
#let appendix-text(body) = {
  set text(size: petit-size)
  body
}
