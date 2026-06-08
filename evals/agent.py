from pydantic_ai import Agent
from markdown_it import MarkdownIt


def create_llm_agent(model: str, system_prompt: str) -> Agent:
    return Agent(model=model, system_prompt=system_prompt)


def extract_typeql_codeblocks(markdown: str) -> list[str]:
    md = MarkdownIt()
    return [
        t.content
        for t in md.parse(markdown)
        if t.type == "fence" and t.info.strip().lower() in {"typeql"}
    ]

