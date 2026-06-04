from pydantic_ai import Agent
from pydantic_evals import Dataset
from evals.cases.cases import cases
from evals.evaluators.typeql_codeblocks import AllTypeQLCodeblocksValid
from evals.agent import create_llm_agent, extract_typeql_codeblocks

if __name__ == "__main__":
    llm_agent = create_llm_agent("anthropic:claude-opus-4-7")
    dataset = Dataset(name="typeql-evals", cases=cases, evaluators=[AllTypeQLCodeblocksValid()])
    report = dataset.evaluate_sync(lambda prompt: extract_typeql_codeblocks(llm_agent.run_sync(prompt).output.strip()))
    report.print(include_input=True, include_output=True)
