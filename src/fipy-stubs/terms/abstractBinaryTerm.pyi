from typing_extensions import Never

from fipy.terms.binaryTerm import _BinaryTerm
from fipy.terms.nonDiffusionTerm import _NonDiffusionTerm
from fipy.terms.term import Term

__all__: list[str] = []

__docformat__: str

class _AbstractBinaryTerm(Term):
    term: Term
    other: Term
    # FiPy makes an explicit source term from an operand that is not a term.
    def __init__(self, term: Term, other: object) -> None: ...
    # FiPy negates each side, and adds the results. So the negation of
    # coupled equations is one equation, not coupled equations.
    def __neg__(self) -> _BinaryTerm: ...
    # FiPy cannot copy the sum of two terms.
    def copy(self) -> Never: ...

class __NonDiffusionTerm(_NonDiffusionTerm): ...
