from pydantic_evals import Case

from evals.cases._common import with_schema


cases = [
    Case(
        name = "insert entities with attributes and a relation between them",
        inputs = with_schema("insert a male with email alice@example.com, a female with email bob@example.com, and a marriage between them"),
        expected_output = "",
    ),
]
