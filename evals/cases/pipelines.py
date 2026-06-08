from pydantic_evals import Case

from evals.cases._common import with_schema


cases = [
    Case(
        name = "match-insert: bulk create relations from matched instances",
        inputs = with_schema("for every male in the database, create a marriage between him and the female with email alice@example.com"),
        expected_output = "",
    ),
    Case(
        name = "match-delete-insert: replace an attribute value across a pipeline",
        inputs = with_schema("change the email of the person currently identified by old@example.com to new@example.com, by first deleting the old email and then inserting the new one"),
        expected_output = "",
    ),
    Case(
        name = "match-sort-limit-fetch: top-N projection",
        inputs = with_schema("return the emails of the 5 people whose email comes first alphabetically"),
        expected_output = "",
    ),
    Case(
        name = "match-reduce by group: count per group",
        inputs = with_schema("for each husband, count how many wives he is married to, grouped by the husband's email"),
        expected_output = "",
    ),
]
