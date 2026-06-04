from pydantic_ai import Agent
from pydantic_evals import Dataset
from pydantic_evals.evaluators import EqualsExpected
from evals.cases.cases import cases


if __name__ == "__main__":
    llm_agent = Agent("anthropic:claude-opus-4-7")
    dataset = Dataset(name="typeql-evals", cases=cases, evaluators=[EqualsExpected()])
    report = dataset.evaluate_sync(lambda prompt: llm_agent.run_sync(prompt).output.strip())
    report.print(include_input=True, include_output=True)
