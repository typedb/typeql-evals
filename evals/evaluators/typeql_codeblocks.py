import subprocess
from dataclasses import dataclass
from pydantic_evals.evaluators import Evaluator, EvaluatorContext

TYPEQL_CHECK_BIN = "/Users/lolski/Repositories/typedb/typeql/bazel-bin/rust/typeql_check"


@dataclass
class AllTypeQLCodeblocksValid(Evaluator[str, list[str]]):
    async def evaluate(self, ctx: EvaluatorContext[str, list[str]]) -> dict[str, bool | float | str]:
        blocks = ctx.output
        if not blocks:
            return {"all_valid": False, "block_count": 0.0, "valid_fraction": 0.0}

        failures: list[tuple[int, str]] = []
        for i, block in enumerate(blocks):
            result = subprocess.run(
                [TYPEQL_CHECK_BIN, block],
                capture_output=True,
                text=True,
            )
            if result.returncode != 0:
                msg = (result.stderr or result.stdout).strip()
                failures.append((i, msg))

        out: dict[str, bool | float | str] = {
            "all_valid": len(failures) == 0,
            "block_count": float(len(blocks)),
            "valid_fraction": (len(blocks) - len(failures)) / len(blocks),
        }
        if failures:
            i, msg = failures[0]
            out["first_failure"] = f"block {i}: {msg[:200]}"
        return out
