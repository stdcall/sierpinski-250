#import "bibliography-data.typ": bibliography-data
#import "main-defs.typ": spaced

// A record prints from its `annotation`: a template that gives the order of
// the fields and the punctuation of the printed record, as in the book:
// "{nameaddon} ({author}), {title}, _{journaltitle}_, *{volume}* ({date}),
// {pages}.". {field} is a field of the record, {Key.field} a field of a record
// named in its `related` (the Russian translation). _…_ in the template is
// italic (the journal), *…* bold (the volume); "…" are «…». In the values, _…_
// is italic and $…$ a formula.
//
// - author: "Surname, Initials and …", printed "Surname Initials, …" in the
//   record itself with the surname letterspaced, «E r d ő s P.», and
//   "Surname Initials" in its translation;
// - nameaddon: the Russian transcription of foreign names, in capitals as
//   printed, before the original names in parentheses;
// - journaltitle, series: their verified abbreviation (shortjournal,
//   shortseries) when it is the one printed, else (the journal only) userb,
//   the spelling printed in the book, else the full title; a date range
//   «1927/1928» prints «1927—1928»;
// - volume and number may carry the running number in parentheses;
//   pages "a--b" print as "a—b", as the book prints ranges.
#let nbsp = "\u{00A0}"
#let template-text(value) = value.replace(
  regex("(№|\\b(?:т|v|с|p|вып|гл|стр)\\.) "),
  it => it.captures.first() + nbsp,
)
#let rich-bib-text(value) = {
  let value = (
    value
      .replace("'", "’")
      .replace(" — ", nbsp + "— ")
      .replace(" // ", nbsp + "// ")
  )
  let position = 0
  for match in value.matches(regex("\\$[^$]+\\$|_[^_]+_")) {
    value.slice(position, match.start)
    let part = match.text
    if part.starts-with("_") {
      emph(part.slice(1, -1))
    } else {
      eval(part, mode: "markup")
    }
    position = match.end
  }
  value.slice(position)
}
// "Блок, Р. and Цассенхауз, Г." prints "Блок Р., Цассенхауз Г.": the
// initials stay with the surname.
#let bib-names(value) = (
  value
    .split(" and ")
    .map(name => {
      let (surname, ..initials) = name.split(", ")
      if initials.len() == 0 { surname } else {
        surname + nbsp + initials.join(", ").replace(" ", nbsp)
      }
    })
    .join(", ")
)
#let short-field = (
  journal: "shortjournal",
  journaltitle: "shortjournal",
  series: "shortseries",
)
// The authors of the record itself as printed, «E r d ő s P.»: the surname
// letterspaced, the initials after it; those of a related record (a
// translation) plain.
#let spaced-names(value) = (
  value
    .split(" and ")
    .map(name => {
      let (surname, ..initials) = name.split(", ")
      let rest = initials.join(", ", default: "").replace(" ", nbsp)
      spaced(surname) + if rest != "" { nbsp + rest }
    })
    .join[, ]
)
#let bib-field(data, field, capitals: true) = {
  if field == "author" {
    if capitals { spaced-names(data.author) } else {
      rich-bib-text(bib-names(data.author))
    }
  } else if field in ("journal", "journaltitle", "series", "booktitle") {
    let short = short-field.at(field, default: none)
    let full = if field in data { field } else if field == "journal" {
      "journaltitle"
    } else if field == "journaltitle" { "journal" } else { field }
    // `userb`, the spelling printed in the book, is that of a journal.
    let printed = field in ("journal", "journaltitle") and "userb" in data
    let shown = if short != none and short in data { data.at(short) } else if (
      printed
    ) { data.userb } else { data.at(full) }
    rich-bib-text(shown)
  } else if field == "date" {
    // A range of years, «1927/1928», prints «1927—1928», as in the book.
    rich-bib-text(data.date.replace("/", "—"))
  } else if field == "pages" {
    rich-bib-text(data.at(field).replace("--", "—").replace("-", "—"))
  } else {
    rich-bib-text(data.at(field))
  }
}
#let bib-backlinks(target) = context {
  // A list of literature stands between `<bibliography-start>` and
  // `<bibliography-end>` (statements.typ, literature); a reference from one
  // record of a list to another is not a mention. The query asks for the
  // mentions only, not for the metadata of these backlinks, which would
  // depend on their own layout.
  let key(location) = {
    let position = location.position()
    (position.page, position.y, position.x)
  }
  let lists = query(<bibliography-start>)
    .zip(query(<bibliography-end>))
    .map(((start, end)) => (key(start.location()), key(end.location())))
  let candidates = query(<bibliography-mention>).filter(it => {
    let at = key(it.location())
    lists.all(((start, end)) => at < start or at > end)
  })
  let refs = candidates.filter(it => it.value.target == target)
  let seen = ()
  let pages = ()
  for mention in refs {
    let loc = mention.location()
    if not seen.contains(loc.page()) {
      seen.push(loc.page())
      let position = loc.position()
      let destination = (
        page: position.page,
        x: position.x,
        y: calc.max(0pt, position.y - 8pt),
      )
      let pattern = loc.page-numbering()
      let folio = counter(page).at(loc)
      let shown = if pattern == none { str(folio.first()) } else {
        numbering(pattern, ..folio)
      }
      pages.push(box(context [
        #metadata((
          kind: "page-reference",
          resolved: true,
          target: "bib-mention:" + target,
          position: here().position(),
          target-position: position,
          // Typst adds 10pt above the coordinate destination as well.
          destination-offset-pt: 18,
          description: shown,
        ))
        #link(destination, shown)
      ]))
    }
  }
  if pages.len() > 0 { [ #text(size: 9pt)[\[#pages.join(", ")\]]] }
}

#let bib-description(key, backlinks: true) = {
  let entry = bibliography-data.at(key)
  let related = entry.at("related", default: "").split(",").filter(k => k != "")
  // Text between underscores of the template is italic; the template
  // itself has no other underscores.
  let segments = entry
    .annotation
    .split("\"")
    .enumerate()
    .map(((i, part)) => if i == 0 { part } else {
      (if calc.odd(i) { "«" } else { "»" }) + part
    })
    .join()
    .split("_")
  for (index, segment) in segments.enumerate() {
    let printed = {
      let position = 0
      let bold = false
      for match in segment.matches(regex("\\*|\\{([^{}]+)\\}")) {
        rich-bib-text(template-text(segment.slice(position, match.start)))
        position = match.end
        if match.text == "*" {
          bold = not bold
          continue
        }
        let token = match.captures.first().split(".")
        let data = if token.len() == 1 { entry } else {
          assert(
            token.first() in related,
            message: "Template references an unrelated bibliography record",
          )
          bibliography-data.at(token.first())
        }
        let field = bib-field(data, token.last(), capitals: token.len() == 1)
        if bold { strong(field) } else { field }
      }
      rich-bib-text(template-text(segment.slice(position)))
    }
    if calc.odd(index) { emph(printed) } else { printed }
  }

  for component in (key,) + related {
    let record = bibliography-data.at(component)
    if "doi" in record {
      let part = if "userc" in record { " (" + record.userc + ")" } else { "" }
      [
        #link(
          "https://doi.org/" + record.doi,
          // A line may end after the slash, even before a digit; the spacing
          // adds no character to the text of the DOI.
          [DOI#part: #record.doi.split("/").join([/#h(0pt)])],
        )]
    } else if "url" in record {
      [ #link(record.url)[Текст]]
    }
  }
  if backlinks { bib-backlinks("bib:" + key) }
}
