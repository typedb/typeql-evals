from pydantic_evals import Case

from evals.cases._common import with_schema


cases = [
    Case(
        name = "sort by an attribute",
        inputs = with_schema("find all people sorted by their email"),
        expected_output = "",
    ),
    Case(
        name = "sort descending",
        inputs = with_schema("find all people sorted by email in descending order"),
        expected_output = "",
    ),
    Case(
        name = "limit results",
        inputs = with_schema("find at most 10 people"),
        expected_output = "",
    ),
    Case(
        name = "paginate with offset and limit",
        inputs = with_schema("find people sorted by email, skipping the first 20 and returning the next 10"),
        expected_output = "",
    ),
    Case(
        name = "select to reduce returned variables",
        inputs = with_schema("find all people and their emails, but only return the email"),
        expected_output = "",
    ),
]
