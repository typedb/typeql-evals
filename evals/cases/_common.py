SCHEMA = """\
Schema:
  - entity person, with subtypes male and female
  - person owns email as a key (@key)
  - person owns age (integer)
  - relation marriage relates husband and wife
  - male plays marriage:husband
  - female plays marriage:wife
"""


def with_schema(question: str) -> str:
    return SCHEMA + "\n" + question
