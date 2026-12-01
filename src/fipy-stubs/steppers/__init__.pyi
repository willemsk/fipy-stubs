from collections.abc import Callable
from typing import ParamSpec, Protocol, TypeVar

from fipy._typing import AnyArray, AnyUnit, ArrayOrScalar, Numeric
from fipy.matrices.sparseMatrix import _SparseMatrix
from fipy.steppers.pidStepper import PIDStepper as PIDStepper
from fipy.steppers.pseudoRKQSStepper import PseudoRKQSStepper as PseudoRKQSStepper
from fipy.steppers.stepper import Stepper as Stepper
from fipy.variables.cellVariable import CellVariable

__docformat__: str
__all__ = ["L1error", "L2error", "LINFerror", "sweepMonotonic", "error", "residual"]

_P = ParamSpec("_P")

# A value that the less-than operator can compare.
class _Comparable(Protocol):
    def __lt__(self, other: object, /) -> object: ...

_C = TypeVar("_C", bound=_Comparable)

# These functions have the signature of residualFn in Term.sweep.
def residual(var: CellVariable[AnyUnit], matrix: _SparseMatrix, RHSvector: AnyArray) -> ArrayOrScalar: ...

# FiPy 4.0 deprecates the functions below. They raise DeprecationWarning.
def error(
    var: CellVariable[AnyUnit],
    matrix: _SparseMatrix,
    RHSvector: AnyArray,
    norm: Callable[[Numeric | CellVariable[AnyUnit]], ArrayOrScalar] = ...,
) -> ArrayOrScalar: ...
def L1error(var: CellVariable[AnyUnit], matrix: _SparseMatrix, RHSvector: AnyArray) -> ArrayOrScalar: ...
def L2error(var: CellVariable[AnyUnit], matrix: _SparseMatrix, RHSvector: AnyArray) -> ArrayOrScalar: ...
def LINFerror(var: CellVariable[AnyUnit], matrix: _SparseMatrix, RHSvector: AnyArray) -> ArrayOrScalar: ...

# sweepMonotonic calls fn until the result stops to decrease.
def sweepMonotonic(fn: Callable[_P, _C], *args: _P.args, **kwargs: _P.kwargs) -> _C: ...
