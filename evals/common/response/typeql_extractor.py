from markdown_it import MarkdownIt


def extract_typeql_codeblock(markdown: str) -> list[str]:
    md = MarkdownIt()
    return [
          t.content
          for t in md.parse(markdown)
          if t.type == "fence" and t.info.strip().lower() in { "typeql" }
      ]

