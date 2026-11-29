#import "layout/typst/markdown.typ": render-chapter
#import "layout/typst/style.typ": page-style

#let book(data) = {
  set document(title: data.title)
  show: body => page-style(data.recipe, body)

  // File paths in book.json are relative to this entry point.
  let load-image(source, ..args) = image(data.images.at(source), ..args)
  let read-chapter(chapter, h1-level) = render-chapter(
    chapter.id, read(chapter.file), data.links, load-image, h1-level,
  )
  read-chapter(data.chapters.first(), 0)
  pagebreak(weak: true)
  [#metadata(none) <book-contents>]
  outline(title: [目录], depth: 2)
  pagebreak(weak: true)
  for chapter in data.chapters.slice(1) {
    read-chapter(chapter, data.body_shift + 1)
    parbreak()
  }
}
