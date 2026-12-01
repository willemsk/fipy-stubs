from fipy._typing import AnyUnit
from fipy.terms.faceTerm import FaceTerm
from fipy.terms.term import _Coeff
from fipy.variables.cellVariable import CellVariable

__all__: list[str] = []

__docformat__: str

class _AbstractConvectionTerm(FaceTerm):
    # The interpolation weights that FiPy computes when it builds the matrix.
    stencil: dict[str, dict[str, object]] | None
    constraintL: CellVariable[AnyUnit]
    constraintB: CellVariable[AnyUnit]
    # The coefficient is a velocity: a vector with one value for each
    # dimension, or a rank-1 variable. _AbstractConvectionTerm itself
    # raises AbstractBaseClassError.
    def __init__(self, coeff: _Coeff = 1.0, var: CellVariable[AnyUnit] | None = None) -> None: ...

class __ConvectionTerm(_AbstractConvectionTerm): ...
