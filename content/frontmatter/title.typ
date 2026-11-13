// Pages 1 and 2: the title and its verso with the title of the Polish
// original. Both are counted; their folios are not printed. The places are
// measured on the printed pages, in millimetres from the top left corner.
#let at(x, y, body) = place(top + left, dx: x, dy: y, body)
// A line of letters spread over a given width, as on the title: the letters
// at equal distances, a word space two and a half times wider (the space
// takes half a unit between the units around it).
#let spread(width, line) = box(
  width: width,
  line
    .clusters()
    .map(c => if c == " " { h(0.5fr) } else { c })
    .intersperse(h(1fr))
    .join(),
)
#let front-page(body) = page(margin: 0mm, header: none, footer: none, {
  set par(first-line-indent: 0pt, justify: false, spacing: 0pt, leading: 0.5em)
  set text(hyphenate: false)
  body
})
#let rule(x, y, length) = at(x, y, line(length: length, stroke: 1.4pt))

// Page 1: the series on the left over a rule, the author and the title on
// the right, the translator under the title, the publisher at the foot.
#let title-page() = front-page[
  #at(12.5mm, 27.5mm, text(style: "italic", size: 13pt, {
    spread(41mm, "Математическое")
    linebreak()
    spread(41mm, "просвещение")
  }))
  #rule(12.5mm, 39.7mm, 41mm)
  #at(54mm, 39mm, text(size: 11.5pt, spread(88mm, "ВАЦЛАВ СЕРПИНСКИЙ")))
  #rule(3mm, 58.3mm, 50mm)
  #at(54mm, 59.5mm, {
    set par(leading: 0.62em)
    text(font: "Liberation Sans", weight: "bold", size: 19pt, {
      spread(88mm, "250 задач")
      linebreak()
      spread(88mm, "по элементарной")
      linebreak()
      spread(88mm, "теории чисел")
    })
  })
  #at(12.5mm, 130mm, text(style: "italic", size: 11.5pt, {
    spread(41mm, "Перевод с польского")
    linebreak()
    spread(41mm, "И. Г. Мельникова")
  }))
  #rule(54mm, 138.3mm, 88mm)
  #at(54.5mm, 166mm, {
    set par(leading: 0.62em)
    text(size: 10.5pt, tracking: 0.5em)[
      ИЗДАТЕЛЬСТВО\
      «ПРОСВЕЩЕНИЕ»\
      Москва 1968
    ]
  })
]

// Page 2: the Polish original, with the emblem of its publisher.
#let verso-page() = front-page[
  #set align(center)
  #v(20mm)
  #text(weight: "bold", size: 8.5pt, tracking: 0.12em)[WACŁAW SIERPIŃSKI]
  #v(39mm)
  #block(text(font: "Liberation Sans", size: 17pt)[
    200 ZADAŃ\
    Z ELEMENTARNEJ TEORII LICZB
  ])
  #v(67mm)
  #image("/assets/drawings/pzws-emblem.svg", alt: "Знак издательства PZWS")
  #v(6mm)
  #text(weight: "bold", size: 8.5pt, tracking: 0.25em)[
    WARSZAWA\
    PAŃSTWOWE ZAKŁADY WYDAWNICTW SZKOLNYCH
  ]
]
