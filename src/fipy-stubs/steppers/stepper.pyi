from collections.abc import Callable, Sequence
from typing import TypeAlias

from fipy._typing import AnyUnit
from fipy.boundaryConditions.boundaryCondition import BoundaryCondition
from fipy.terms.term import Term
from fipy.variables.cellVariable import CellVariable

__all__ = ["Stepper"]

# Each item holds a solution variable, its equation and its boundary
# conditions.
_VarData: TypeAlias = Sequence[tuple[CellVariable[AnyUnit], Term, Sequence[BoundaryCondition]]]
# FiPy calls these functions with keyword arguments.
_SweepFn: TypeAlias = Callable[..., float]
_SuccessFn: TypeAlias = Callable[..., None]
_FailFn: TypeAlias = Callable[..., None]

# FiPy 4.0 deprecates the steppers. Use the steppyngstounes package.
class Stepper:
    vardata: _VarData
    dtMin: float
    elapsed: float
    def __init__(self, vardata: _VarData = ()) -> None: ...
    # The default sweep function sweeps each equation one time and gives
    # the largest residual.
    @staticmethod
    def sweepFn(vardata: _VarData, dt: float, *args: object, **kwargs: object) -> float: ...
    @staticmethod
    def successFn(vardata: _VarData, dt: float, dtPrev: float, elapsed: float, *args: object, **kwargs: object) -> None: ...
    @staticmethod
    def failFn(vardata: _VarData, dt: float, *args: object, **kwargs: object) -> None: ...
    # step gives the last time step and the next time step to try.
    def step(
        self,
        dt: float,
        dtTry: float | None = None,
        dtMin: float | None = None,
        dtPrev: float | None = None,
        sweepFn: _SweepFn | None = None,
        successFn: _SuccessFn | None = None,
        failFn: _FailFn | None = None,
        *args: object,
        **kwargs: object,
    ) -> tuple[float, float]: ...
