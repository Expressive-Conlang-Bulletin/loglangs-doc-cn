#import "@preview/cmarker:0.1.10"
#import "style.typ": ipa-text

#let render-chapter(id, source, links, load-image, h1-level) = {
  [#metadata(none)#label(id)]
  let resolve-link(dest, body) = {
    if type(dest) == label {
      link(dest, body)
    } else if dest in links {
      link(label(links.at(dest)), body)
    } else {
      link(dest, body)
    }
  }
  cmarker.render(
    source,
    h1-level: h1-level,
    set-document-title: false,
    label-prefix: id + "-",
    prefix-label-uses: false,
    smart-punctuation: false,
    raw-typst: false,
    html: (
      span: (attrs, body) => {
        assert(attrs.at("lang", default: "") == "und-fonipa", message: "未注册的 span")
        ipa-text(body)
      },
      a: (attrs, body) => {
        if "href" in attrs {
          resolve-link(attrs.href, body)
        } else {
          [#metadata(none)#label(attrs.at("id", default: attrs.at("name", default: "")))]
        }
      },
    ),
    scope: (
      link: resolve-link,
      image: (source, ..args) => align(center, load-image(source, width: 78%, ..args)),
    ),
  )
}
