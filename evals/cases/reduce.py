from pydantic_evals import Case

from evals.cases._common import with_schema


cases = [
    Case(
        name = "reduce with count aggregation",
        inputs = with_schema("count the total number of people in the database"),
        expected_output = "",
    ),
]
