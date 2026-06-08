from pydantic_evals import Case

from evals.cases._common import with_schema


cases = [
    Case(
        name = "fetch a single attribute by projection",
        inputs = with_schema("for every person, return a JSON document containing their email"),
        expected_output = "",
    ),
    Case(
        name = "fetch all attributes of an entity",
        inputs = with_schema("for every person, return a JSON document containing all of their attributes"),
        expected_output = "",
    ),
    Case(
        name = "fetch nested documents from a relation",
        inputs = with_schema("for every marriage, return a JSON document with two nested objects 'husband' and 'wife', each containing all attributes of that person"),
        expected_output = "",
    ),
]
