from pydantic_evals import Case

from evals.cases._common import with_schema


cases = [
    Case(
        name = "redefine an attribute with a value constraint",
        inputs = with_schema("redefine the email attribute so its values must match the regex '.+@.+'"),
        expected_output = "",
    ),
]
