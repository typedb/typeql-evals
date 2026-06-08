from .define import cases as define_cases
from .redefine import cases as redefine_cases
from .undefine import cases as undefine_cases
from .insert import cases as insert_cases
from .delete import cases as delete_cases
from .update import cases as update_cases
from .put import cases as put_cases
from .match import cases as match_cases
from .fetch import cases as fetch_cases
from .reduce import cases as reduce_cases
from .modifiers import cases as modifiers_cases
from .pipelines import cases as pipelines_cases
from .expression import cases as expression_cases


cases = [
    *define_cases,
    *redefine_cases,
    *undefine_cases,
    *insert_cases,
    *delete_cases,
    *update_cases,
    *put_cases,
    *match_cases,
    *fetch_cases,
    *reduce_cases,
    *modifiers_cases,
    *pipelines_cases,
    *expression_cases,
]
