from _typeshed import Incomplete
from fipy.terms import ExplicitVariableError as ExplicitVariableError
from fipy.terms.nonDiffusionTerm import _NonDiffusionTerm
from fipy.terms.term import Term as Term

__docformat__: str

class _AbstractBinaryTerm(Term):
    term: Incomplete
    other: Incomplete
    def __init__(self, term, other) -> None: ...
    def __neg__(self): ...

class __NonDiffusionTerm(_NonDiffusionTerm): ...
