#import "main-defs.typ": *
#import "statements.typ": bib-entry, literature
#import "bibliography-style.typ": bib-description
#import "bibliography-data.typ": editorial-bibliography

// The literature of the editorial notes (editorial.bib), after the appendix
// and before the name index: Russian works first, then the others by the
// Latin surname. Each record is `#bib-entry[#bib-description("Key")]
// <bib:Key>`; the notes cite it `Фамилия [@bib:Key], место`.
#if editorial-bibliography.len() > 0 [
  #unnumbered-chapter[Литература к редакционным
    примечаниям] <ch:editorial-literature>
  #literature(head: none)[
    #bib-entry[#bib-description("Borevich1985")] <bib:Borevich1985>
    #bib-entry[#bib-description("Alford1994")] <bib:Alford1994>
    #bib-entry[#bib-description("Booker2021")] <bib:Booker2021>
    #bib-entry[#bib-description("Bugeaud2006")] <bib:Bugeaud2006>
    #bib-entry[#bib-description("Cohen2007")] <bib:Cohen2007>
    #bib-entry[#bib-description("Graham1964")] <bib:Graham1964>
    #bib-entry[#bib-description("Green2008")] <bib:Green2008>
    #bib-entry[#bib-description("Tho2023")] <bib:Tho2023>
  ]
]
