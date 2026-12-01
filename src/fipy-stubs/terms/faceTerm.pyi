from fipy._typing import AnyUnit
from fipy.terms.nonDiffusionTerm import _NonDiffusionTerm
from fipy.terms.term import _Coeff
from fipy.variables.cellVariable import CellVariable

__all__ = ["FaceTerm"]

class FaceTerm(_NonDiffusionTerm):
    # The weighted coefficients that FiPy computes when it builds the matrix.
    coeffMatrix: dict[str, object] | None
    # FaceTerm itself raises NotImplementedError.
    def __init__(self, coeff: _Coeff = 1.0, var: CellVariable[AnyUnit] | None = None) -> None: ...
