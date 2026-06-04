from pydantic_evals import Case

from evals.common.prompt import prompt

cases = [
    Case(
        name = "defining an entity, attributre, and relation",
        inputs = prompt("how do i define a schema containing a person who has a name and can be married to another person"),
        expected_output = ""
    ),
]