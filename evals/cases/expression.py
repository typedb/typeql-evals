from pydantic_evals import Case

from evals.cases._common import with_schema


cases = [
    Case(
        name = "arithmetic expression with predicate",
        inputs = with_schema("find every person whose age, when doubled, is greater than 100"),
        expected_output = "",
    ),
    Case(
        name = "sum of two attribute values via let-binding",
        inputs = with_schema("for every marriage, return the combined age of the husband and wife"),
        expected_output = "",
    ),
    Case(
        name = "cross-variable comparison between attributes",
        inputs = with_schema("find all marriages where the husband is older than the wife"),
        expected_output = "",
    ),
    Case(
        name = "built-in math function in let-binding",
        inputs = with_schema("find all people whose age is within 5 years of 30, using the absolute value"),
        expected_output = "",
    ),
]
