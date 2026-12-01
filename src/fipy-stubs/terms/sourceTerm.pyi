from fipy._typing import AnyUnit
from fipy.terms.cellTerm import CellTerm
from fipy.terms.term import _Coeff
from fipy.variables.cellVariable import CellVariable

__all__ = ["SourceTerm"]

class SourceTerm(CellTerm):
    # SourceTerm itself raises AbstractBaseClassError.
    def __init__(self, coeff: _Coeff = 0.0, var: CellVariable[AnyUnit] | None = None) -> None: ...
