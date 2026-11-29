#import "table.typ": book-table

#let accent = rgb("#25506b")
#let symbols = ("Noto Sans Symbols", "Noto Sans Symbols 2", "Noto Sans Math")
#let western = ("Latin Modern Roman 12", "Latin Modern Roman", "Noto Serif")
#let serif = (..western, "Noto Serif CJK SC", ..symbols)
#let emphasis = (..western, "AR PL KaitiM GB", "Noto Serif CJK SC", ..symbols)
#let mono = ("Latin Modern Mono 12", "Latin Modern Mono", "Noto Sans Mono", "Noto Serif CJK SC", "Noto Sans", ..symbols)

#let ipa-text(body) = text(font: "Charis SIL", body)

#let page-style(recipe, body) = {
  let unit = if recipe.margin.unit == "mm" { 1mm } else { 1pt }
  set page(paper: "a4", margin: (x: recipe.margin.x * unit, y: recipe.margin.y * unit), numbering: "1")
  set text(font: serif, size: recipe.body_pt * 1pt, lang: "zh", region: "CN", top-edge: 0.86em, bottom-edge: -0.14em)
  set par(
    justify: true,
    leading: 0.565em,
    spacing: 0.565em,
    first-line-indent: (amount: 2em, all: true),
  )
  show title: set text(size: 25pt, weight: "bold")
  show title: set align(center)
  show title: set par(first-line-indent: 0pt)
  show heading: set text(size: recipe.body_pt * 1pt, weight: "bold")
  show heading: set par(first-line-indent: 0pt)
  show heading.where(level: 1): set text(size: 17pt)
  show heading.where(level: 1): set align(center)
  show heading.where(level: 2): set text(size: 14pt)
  show outline: set par(first-line-indent: 0pt)
  show list: set par(first-line-indent: 0pt)
  show enum: set par(first-line-indent: 0pt)
  show quote.where(block: true): set par(first-line-indent: 0pt)
  show emph: set text(font: emphasis)
  show link: set text(fill: accent)
  show raw: set text(font: mono)
  // Dense material uses the same sizes in every recipe.
  show raw.where(block: true): set text(size: 10pt)
  show raw.where(block: true): set block(fill: rgb("#f3f5f6"), inset: 7pt, width: 100%, breakable: true)
  show table: book-table

  body
}
