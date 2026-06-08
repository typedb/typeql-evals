from pydantic_evals import Case

from evals.cases._common import with_schema


cases = [
    Case(
        name = "match a relation by roleplayers",
        inputs = with_schema("find all marriages and the two people in them"),
        expected_output = "",
    ),
    Case(
        name = "match by attribute value",
        inputs = with_schema("find the person whose email is alice@example.com"),
        expected_output = "",
    ),
    Case(
        name = "match subtypes through parent type",
        inputs = with_schema("find all people, including any males and females"),
        expected_output = "",
    ),
    Case(
        name = "match with negation",
        inputs = with_schema("find all males who are not married to anyone"),
        expected_output = "",
    ),
]
