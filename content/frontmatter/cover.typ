// The front cover, outside the pagination: dark green ground, two thin light
// rules crossing at the top left, white lettering. Places and sizes are given
// on the grid of the design, `px` = 1/1650 of the page width (the design is
// 1650 × 2526 units); its lowest 440 units, empty ground, fall below the page.
#let px = 170mm / 1650

#let ground = rgb(25, 61, 36)
#let rule-colour = rgb(60, 86, 79)
#let lettering-colour = rgb(252, 255, 252)

// A rule 12 px wide from `start` to `end`, with square ends.
#let rule(start, end) = place(line(
  start: start,
  end: end,
  stroke: 12 * px + rule-colour,
))

// No free face has the lettering of the cover; the closest is Ledger (the
// same л and д, weight and bracketed serifs). A line is placed by the origin
// of its first letter `x` and its baseline `y`; the size `em` makes its words
// as wide as in the design, and word spaces `spacing` of the face's own give
// the gaps between them.
#let lettering(x, y, em, spacing, body) = place(dx: x * px, dy: y * px, text(
  size: em * px,
  spacing: spacing,
  top-edge: "baseline",
  bottom-edge: "baseline",
  body,
))

#let cover() = page(
  width: 170mm,
  height: 215mm,
  margin: 0pt,
  fill: ground,
  numbering: none,
  header: none,
  footer: none,
)[
  #set text(
    font: "Ledger",
    fill: lettering-colour,
    lang: "ru",
    hyphenate: false,
  )
  // The vertical rule is broken around the title.
  #rule((246 * px, 0%), (246 * px, 766 * px))
  #rule((246 * px, 1001 * px), (246 * px, 100%))
  #rule((22 * px, 528 * px), (100%, 528 * px))
  #lettering(871, 432, 76.2, 184%)[В. Серпинский]
  #lettering(196, 936, 158.3, 151%)[250 задач]
  #lettering(300, 1104, 80.5, 170%)[по элементарной теории чисел]
]
