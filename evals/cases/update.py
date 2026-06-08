from pydantic_evals import Case

from evals.cases._common import with_schema


cases = [
    Case(
        name = "update an attribute ownership on a matched instance",
        inputs = with_schema("change the email of the person currently identified by alice@example.com to alice-new@example.com"),
        expected_output = "",
    ),
]
