from pydantic_evals import Case

from evals.cases._common import with_schema


cases = [
    Case(
        name = "defining an entity, attributre, and relation",
        inputs = "how do i define a schema containing a person who has a name and can be married to another person",
        expected_output = ""
    ),
    Case(
        name = "defining subtypes, a key attribute, and a one-to-one relation",
        inputs = "how do i define a schema where person has two subtypes male and female, person has a key attribute email, and there is a one-to-one marriage relation between male and female",
        expected_output = ""
    ),
    Case(
        name = "defining a function that returns the spouse of a person",
        inputs = with_schema("how do i define a function spouse_of that takes a person and returns the other person they are married to"),
        expected_output = ""
    ),
]