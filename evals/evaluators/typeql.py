from dataclasses import dataclass
from pydantic_evals.evaluators import Evaluator, EvaluatorContext

@dataclass
class TypeQLValid(Evaluator[str, list[str]]):
    async def evaluate(self, ctx: EvaluatorContext[str, list[str]]) -> dict[str, bool | float | str]:
        return super().evaluate(ctx)