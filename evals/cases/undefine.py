from pydantic_evals import Case

from evals.cases._common import with_schema


cases = [
    Case(
        name = "undefine an attribute ownership",
        inputs = with_schema("undefine the email ownership from person, so person no longer owns email"),
        expected_output = "",
    ),
]
