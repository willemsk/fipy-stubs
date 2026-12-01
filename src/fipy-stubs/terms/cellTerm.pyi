
from fipy._typing import AnyUnit
from fipy.terms.nonDiffusionTerm import _NonDiffusionTerm
from fipy.terms.term import _Coeff
from fipy.variables.cellVariable import CellVariable
from fipy.variables.variable import Variable

__all__ = ["CellTerm"]

class CellTerm(_NonDiffusionTerm):
    # FiPy makes a variable from the coefficient.
    coeff: Variable[AnyUnit]
    # The weighted coefficients that FiPy computes when it builds the matrix.
    coeffVectors: dict[str, object] | None
    # The coefficient cannot be a FaceVariable. CellTerm itself raises
    # AbstractBaseClassError.
    def __init__(self, coeff: _Coeff = 1.0, var: CellVariable[AnyUnit] | None = None) -> None: ...

class __CellTerm(CellTerm): ...
