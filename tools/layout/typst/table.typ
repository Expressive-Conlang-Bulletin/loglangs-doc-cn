#let outer-rule = 0.8pt + black
#let header-rule = 0.5pt + black

#let book-table(it) = {
  let columns = if type(it.columns) == int { (auto,) * it.columns } else { it.columns }
  // Markdown uses automatic columns. Fractional widths also mark the finished table.
  if not columns.contains(auto) { return it }

  let fields = it.fields()
  let cells = fields.remove("children").map(child => {
    if child.func() != table.header { return child }
    let header = child.fields()
    let labels = header.remove("children")
    table.header(
      ..header,
      table.hline(stroke: outer-rule),
      ..labels,
      table.hline(stroke: header-rule),
    )
  })
  fields.insert("columns", columns.map(c => if c == auto { 1fr } else { c }))
  fields.insert("stroke", none)
  fields.insert("inset", (x: 3pt, y: 4pt))

  set text(size: if columns.len() >= 7 { 10pt } else { 11pt })
  set par(justify: false, first-line-indent: 0pt)
  table(..fields, ..cells, table.hline(stroke: outer-rule))
}
