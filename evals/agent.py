from pydantic_ai import Agent
from markdown_it import MarkdownIt


def create_llm_agent(model: str) -> Agent:
    return Agent(model=model)


def prompt(user_prompt: str) -> str:
    system_prompt = """
        - Use TypeDB / TypeQL 3.x syntax.
        - Always enclose the TypeQL code snippet with code block with 'typeql' as the language identifier
    """
    return system_prompt + "\n" + user_prompt


def extract_typeql_codeblocks(markdown: str) -> list[str]:
    md = MarkdownIt()
    return [
          t.content
          for t in md.parse(markdown)
          if t.type == "fence" and t.info.strip().lower() in { "typeql" }
      ]

