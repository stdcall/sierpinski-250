#import "main-defs.typ": paragraph-indent, petit-size

// The name index as printed: petit on the leading of the text, two columns,
// letter groups set apart by a blank line, no headings of the groups. It is
// built from the marks `#nm("…")` only (main-defs.typ): an entry is the
// string of its marks, the pages are those of the marks. Each page number
// links to the first mark of the entry on that page; a run of three or more
// pages prints «9—11», both ends linked, two neighbouring pages «4, 5».
// The leading of petit is that of the text: 12.4 pt from line to line.

// Russian order: lower case, «ё» as «е»; the Latin name in parentheses only
// decides between equal Russian names.
#let sort-key(entry) = lower(entry).replace("ё", "е")
// The letter of an entry's group.
#let group-letter(entry) = upper(sort-key(entry).clusters().first())
// The entry as printed: the initials are not parted from one another or from
// the name at the end of a line, «Bachet de Méziriac C. G.», «Юшкевич А. П.»,
// «Goldbach Ch.»; the string of the marks stays as written.
#let shown-entry(entry) = entry.replace(
  regex(" (\p{Lu}\p{Ll}?\.)"),
  initial => "\u{a0}" + initial.captures.first(),
)

// A page number of the index: a link to the mark, recorded for the check of
// the PDF (scripts/check_links.py).
#let locator(location, entry) = box(context {
  metadata((
    kind: "cross-reference",
    target: "name-mark:" + entry,
    resolved: true,
    position: here().position(),
    target-position: location.position(),
  ))
  link(location, str(counter(page).at(location).first()))
})

// The pages of an entry: ((page, location of its first mark), …) in order;
// runs of three or more consecutive pages as «a—b».
#let page-list(places, entry) = {
  let runs = ()
  for place in places {
    if runs.len() > 0 and runs.last().last().first() + 1 == place.first() {
      runs.last().push(place)
    } else { runs.push((place,)) }
  }
  runs
    .map(run => if run.len() >= 3 {
      [#locator(run.first().last(), entry)#sym.wj—#sym.wj#locator(
          run.last().last(),
          entry,
        )]
    } else { run.map(place => locator(place.last(), entry)).join[, ] })
    .join[, ]
}

#let name-index-entries = context {
  let entries = (:)
  for mark in query(<name-mark>) {
    let entry = mark.value.entry
    let page = counter(page).at(mark.location()).first()
    let places = entries.at(entry, default: ())
    if places.all(place => place.first() != page) {
      places.push((page, mark.location()))
    }
    entries.insert(entry, places)
  }
  let names = entries.keys().sorted(key: entry => (sort-key(entry), entry))
  let group = none
  for entry in names {
    let letter = group-letter(entry)
    // A blank line between the letter groups, as printed.
    if group != none and letter != group { v(2.1em, weak: true) }
    group = letter
    let places = entries.at(entry).sorted(key: place => place.first())
    // Each entry is a block: its spacing gives the leading of the text
    // between entries, as the leading of its lines inside it.
    block(width: 100%, breakable: false, par(
      hanging-indent: paragraph-indent / 2,
      [#shown-entry(entry) #page-list(places, entry)],
    ))
  }
}

#let name-index = {
  set text(size: petit-size)
  set par(
    first-line-indent: 0pt,
    justify: false,
    leading: 0.72em,
    spacing: 0.72em,
  )
  set block(spacing: 0.72em)
  columns(2, gutter: 8mm, name-index-entries)
}
