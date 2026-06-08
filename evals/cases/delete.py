from pydantic_evals import Case

from evals.cases._common import with_schema


cases = [
    Case(
        name = "delete a relation matched by its roleplayers' attributes",
        inputs = with_schema("delete the marriage between the person with email alice@example.com and the person with email bob@example.com, but keep the two people"),
        expected_output = "",
    ),
]
