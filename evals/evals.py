from pathlib import Path

from pydantic_evals import Dataset
from evals.cases.cases import cases
from evals.evaluators.typeql_codeblocks import AllTypeQLCodeblocksValid
from evals.agent import create_llm_agent, extract_typeql_codeblocks


ROOT = Path(__file__).resolve().parent.parent

MODELS = [
    "anthropic:claude-sonnet-4-6",
    "anthropic:claude-opus-4-5",
    "anthropic:claude-opus-4-7",
]

SYSTEM_PROMPTS = {
    "minimal": (
        "- Use TypeDB / TypeQL 3.x syntax.\n"
        "- Always enclose the TypeQL code snippet with a code block with 'typeql' as the language identifier"
    ),
    "skill-md": (ROOT / "SKILL.md").read_text(),
}


if __name__ == "__main__":
    dataset = Dataset(
        name="typeql-evals",
        cases=cases,
        evaluators=[AllTypeQLCodeblocksValid()],
    )
    for model in MODELS:
        for prompt_name, system_prompt in SYSTEM_PROMPTS.items():
            llm_agent = create_llm_agent(model, system_prompt)
            report = dataset.evaluate_sync(
                lambda p: extract_typeql_codeblocks(
                    llm_agent.run_sync(p).output.strip()
                )
            )
            avg = report.averages()
            print(f"{model} / {prompt_name}: pass-rate={avg.assertions:.2%}")
