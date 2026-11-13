// The portrait insert, outside the pagination, facing the title: the
// photograph of Wacław Sierpiński and his signature under it, as printed.
// The photograph is a plate at its native pixels (300 per inch); the
// signature is drawn as vectors at its printed size and place.
#let frontispiece() = page(
  width: 170mm,
  height: 215mm,
  margin: (x: 13.75mm, top: 33mm, bottom: 20mm),
  numbering: none,
  header: none,
  footer: none,
)[
  #image(
    "/assets/plates/sierpinski-portrait.png",
    width: 142.5mm,
    alt: "Вацлав Серпинский у доски",
  )
  #v(7.2mm, weak: false)
  #pad(left: 28.8mm, image(
    "/assets/drawings/sierpinski-signature.svg",
    alt: "Подпись: W. Sierpiński",
  ))
]
