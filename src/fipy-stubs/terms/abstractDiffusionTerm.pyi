from _typeshed import Incomplete
from fipy.solvers import INDEX_TYPE as INDEX_TYPE
from fipy.terms import AbstractBaseClassError as AbstractBaseClassError, TermMultiplyError as TermMultiplyError
from fipy.terms.unaryTerm import _UnaryTerm
from fipy.tools import numerix as numerix
from fipy.variables import CellVariable as CellVariable, FaceVariable as FaceVariable, Variable as Variable

__docformat__: str

class _AbstractDiffusionTerm(_UnaryTerm):
    constraintL: Incomplete
    constraintB: Incomplete
    order: Incomplete
    nthCoeff: Incomplete
    lowerOrderDiffusionTerm: Incomplete
    def __init__(self, coeff=(1.0,), var=None) -> None: ...
    def __mul__(self, other): ...
    __rmul__ = __mul__
    def __neg__(self): ...
