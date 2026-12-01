from fipy._typing import AnyUnit
from fipy.terms.sourceTerm import SourceTerm
from fipy.terms.term import _Coeff
from fipy.variables.cellVariable import CellVariable

__all__ = ["ImplicitSourceTerm"]

class ImplicitSourceTerm(SourceTerm):
    def __init__(self, coeff: _Coeff = 1.0, var: CellVariable[AnyUnit] | None = None) -> None: ...
