from collections.abc import Sequence

from typing_extensions import Self

from fipy._typing import AnyUnit
from fipy.terms.abstractBinaryTerm import _AbstractBinaryTerm
from fipy.terms.term import Term
from fipy.tools import numerix as numerix
from fipy.variables.cellVariable import CellVariable

__all__: list[str] = []

__docformat__: str

# Equations that FiPy solves together, for example the result of eq1 & eq2.
class _CoupledBinaryTerm(_AbstractBinaryTerm):
    def __init__(self, term: Term, other: Term) -> None: ...
    # The call sets the order of the solution variables and gives the same
    # coupled equation.
    def __call__(self, _vars: Sequence[CellVariable[AnyUnit]]) -> Self: ...
