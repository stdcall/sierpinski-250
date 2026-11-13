#import "../main-defs.typ": (
  contents-text, petit-size, role-of, source, spaced, unnumbered-chapter,
)

// The last page as printed: the contents, the imprint and the catalogue card.

// The contents is built from the headings: the essay with its line of the
// contents (`toc`), the preface, then the sections of the problems with the
// range of their problems and two pages, of the problems and of the
// solutions, then the notes, the appendix with its articles, and every other
// part in its place. Every page number is a link to its heading.
#let page-of(location) = str(counter(page).at(location).first())
#let leaders = box(width: 1fr, repeat(gap: 0.3em)[.])
#let contents-line(body, location) = block(
  width: 100%,
  above: 0.5em,
  below: 0.5em,
  breakable: false,
  link(location, par(
    hanging-indent: 1em,
    [#body#h(0.4em)#leaders#sym.wj~#page-of(location)],
  )),
)
// Whether location `a` comes before `b` on the page.
#let place-key(location) = {
  let position = location.position()
  (position.page, position.y)
}

#let section-table(headings, records) = {
  let sections(part) = headings.filter(it => (
    role-of(it).at("face", default: none) == "section"
      and role-of(it).at("part", default: none) == part
  ))
  let problems = sections("problems")
  let solutions = sections("solutions")
  let rows = ()
  for (index, section) in problems.enumerate() {
    let start = place-key(section.location())
    let following = headings.find(it => (
      place-key(it.location()) > start
    ))
    let end = if following == none { none } else {
      place-key(following.location())
    }
    let numbers = records
      .filter(it => {
        let key = place-key(it.location())
        key > start and (end == none or key < end)
      })
      .map(it => it.value.number.last())
    let range = if numbers.len() == 0 { [] } else [
      (#numbers.first()#sym.wj—#sym.wj#numbers.last())
    ]
    let number = counter(heading).at(section.location()).last()
    let solved = solutions.at(index, default: none)
    rows += (
      // The numerals are aligned on their periods at the right edge of their
      // column; the period does not hang into the gap before the title, as
      // the last character of a line does by default, «II.Взаимно».
      align(right, text(overhang: false, numbering("I.", number))),
      link(section.location(), [#contents-text(section) #range#h(
          0.4em,
        )#leaders]),
      align(center, link(section.location(), page-of(section.location()))),
      [],
      align(center, if solved != none {
        link(solved.location(), page-of(solved.location()))
      }),
    )
  }
  block(above: 0.9em, below: 0.9em, breakable: false, grid(
    columns: (auto, 1fr, 4.2em, 0.5pt, 8.5em),
    column-gutter: (0.3em, 0.4em, 0pt, 0pt),
    row-gutter: 0.45em,
    grid.cell(colspan: 2)[],
    align(center)[Задачи],
    [],
    align(center)[Решения задач],
    grid.vline(x: 3, start: 1, stroke: 0.5pt),
    ..rows,
  ))
}

#let contents-body = context {
  let headings = query(heading)
  let records = query(<numbered>).filter(it => it.value.family == "pr")
  let table-done = false
  for it in headings {
    let role = role-of(it)
    let face = role.at("face", default: none)
    if it.level == 1 {
      if not role.at("listed", default: true) {} else if face == "corner" {
        block(above: 0.7em, below: 0.6em, text(style: "italic", spaced(upper(
          contents-text(it),
        ))))
      } else { contents-line(contents-text(it), it.location()) }
    } else if face == "section" {
      if role.at("part", default: none) == "problems" and not table-done {
        section-table(headings, records)
        table-done = true
      }
    } else if face == "article" {
      let author = role.at("author", default: none)
      contents-line(
        [#if author != none [#emph[#author.] ]#contents-text(it)],
        it.location(),
      )
    }
  }
}

#let contents() = {
  unnumbered-chapter(
    face: "contents",
    listed: false,
    outlined: false,
    bookmarked: true,
  )[Оглавление]
  source(161)
  {
    set text(size: petit-size)
    set par(first-line-indent: 0pt, justify: false, leading: 0.5em)
    pad(x: 11mm, contents-body)
  }
}

// The imprint under the contents.
#let imprint() = {
  set text(size: 7.5pt)
  set par(first-line-indent: 0pt, justify: false, leading: 0.45em)
  let names(body) = text(weight: "bold", style: "italic", body)
  let ruled(body) = block(
    width: 100%,
    inset: (y: 1.6mm),
    stroke: (bottom: 0.5pt),
    body,
  )
  v(8mm, weak: true)
  pad(x: 4mm, {
    align(center)[
      #text(size: 8.5pt, weight: "bold", style: "italic")[ВАЦЛАВ СЕРПИНСКИЙ]
      #v(1.2mm)
      #text(size: 8.5pt, tracking: 0.05em)[
        250 ЗАДАЧ ПО ЭЛЕМЕНТАРНОЙ ТЕОРИИ ЧИСЕЛ
      ]
    ]
    ruled(align(center)[
      Редактор #names[Ю.~А.~Гастев] Художественный редактор
      #names[В.~С.~Эрденко]\
      Технический редактор #names[Н.~Ф.~Макарова.] Корректор
      #names[К.~А.~Иванова]
    ])
    ruled(align(center)[
      Сдано в набор 25/IV 1968~г.#h(1.5em)Подписано к печати 25/XI—1968~г.#h(
        1.5em,
      )$70 times 90^1 slash_16$. Бумага типографская №~2.#h(1.5em)Печ.~л.
      11,7(10)+вкл.~0,146(0,125).#h(1.5em)Уч.-изд.~л. 9,22+вкл.~0,05\
      Тираж 75~тыс. экз.#h(1em)\(Тем.~пл. 1968~г. №~164)
    ])
    ruled(align(center)[
      Издательство «Просвещение» Комитета по печати при Совете Министров РСФСР\
      Москва, 3-й проезд Марьиной рощи, 41
      #v(1.2mm)
      Типография №~2 Росглавполиграфпрома, г.~Рыбинск, ул.~Чкалова, 8\
      Заказ 1795. Цена 48~коп.
    ])
  })
}

// The catalogue card at the foot of the page.
#let catalogue-card() = {
  v(1fr)
  block(width: 100%, breakable: false, {
    set par(first-line-indent: 0pt, justify: false)
    line(length: 100%, stroke: 1.2pt)
    v(4mm)
    grid(
      columns: (11mm, 1fr),
      row-gutter: 2.5mm,
      [],
      text(font: "Liberation Sans", weight: "bold", size: 11pt)[
        Серпинский Вацлав
      ],

      text(font: "Liberation Sans", size: 9.5pt)[С33],
      {
        set par(
          justify: true,
          leading: 0.45em,
          first-line-indent: (amount: 2.2em, all: true),
        )
        text(size: 11pt)[250 задач по элементарной теории чисел. Пер. с
          польского И.~Г.~Мельникова. М., «Просвещение», 1968.]
        parbreak()
        set par(first-line-indent: (amount: 1.4em, all: true))
        text(size: 9pt)[160~с. (Матем. просвещение). 75~тыс. экз. 48~к.]
      },
    )
    v(2.5mm)
    {
      set par(justify: true, leading: 0.4em)
      text(size: 7.5pt, weight: "bold")[Сборник задач по элементарной теории
        чисел (от совсем простых до довольно трудных), с решениями и
        комментариями. Может быть использована в работе школьных и студенческих
        математических кружков.]
    }
    v(5mm)
    grid(
      columns: (auto, 1fr),
      align: (left + horizon, right + horizon),
      text(size: 9pt, $frac("2—2—1", "164—68")$),
      text(weight: "bold", size: 9pt)[517.1],
    )
  })
}
