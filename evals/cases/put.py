from pydantic_evals import Case

from evals.cases._common import with_schema


cases = [
    Case(
        name = "put an entity (upsert by key)",
        inputs = with_schema("upsert a male with email alice@example.com — create it only if no such person already exists"),
        expected_output = "",
    ),
]
