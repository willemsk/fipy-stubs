from typing_extensions import Self

from fipy.terms.nonDiffusionTerm import _NonDiffusionTerm
from fipy.terms.term import Term

__all__: list[str] = []

__docformat__: str

class _AbstractBinaryTerm(Term):
    term: Term
    other: Term
    # FiPy makes an explicit source term from an operand that is not a term.
    def __init__(self, term: Term, other: object) -> None: ...
    def __neg__(self) -> Self: ...

class __NonDiffusionTerm(_NonDiffusionTerm): ...
