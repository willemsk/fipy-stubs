from collections.abc import Sequence

from typing_extensions import Self

from fipy._typing import AnyUnit
from fipy.terms.term import _Coeff
from fipy.terms.unaryTerm import _UnaryTerm
from fipy.variables.cellVariable import CellVariable
from fipy.variables.variable import Variable

__all__: list[str] = []

__docformat__: str

class _AbstractDiffusionTerm(_UnaryTerm):
    # FiPy keeps the coefficients in a list. One coefficient gives a second
    # order term. Two coefficients give a fourth order term. Without a
    # coefficient, or with a tuple of coefficients, FiPy keeps the tuple.
    coeff: list[_Coeff] | tuple[_Coeff, ...]
    constraintL: dict[str, object]
    constraintB: dict[str, object]
    order: int
    # The coefficient of the highest order on the faces, or None for order 0.
    nthCoeff: Variable[AnyUnit] | None
    # Only a term of order 2 or more has this attribute.
    lowerOrderDiffusionTerm: _AbstractDiffusionTerm
    # _AbstractDiffusionTerm itself raises AbstractBaseClassError.
    def __init__(
        self, coeff: _Coeff | Sequence[_Coeff] = (1.0,), var: CellVariable[AnyUnit] | None = None
    ) -> None: ...
    def __mul__(self, other: float) -> Self: ...
    def __rmul__(self, other: float) -> Self: ...
    def __neg__(self) -> Self: ...
