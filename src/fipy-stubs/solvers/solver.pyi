import types
from typing import ClassVar, Literal, TypeVar, overload

from typing_extensions import Self

from fipy._typing import AnyArray, AnyUnit
from fipy.matrices.sparseMatrix import _SparseMatrix
from fipy.solvers.convergence import ConvergenceBase
from fipy.solvers.preconditioner import Preconditioner
from fipy.variables.cellVariable import CellVariable
from fipy.variables.coupledCellVariable import _CoupledCellVariable

__all__ = [
    "SolverConvergenceWarning",
    "NormalConvergence",
    "MaximumIterationWarning",
    "PreconditionerWarning",
    "IllConditionedPreconditionerWarning",
    "PreconditionerNotPositiveDefiniteWarning",
    "MatrixIllConditionedWarning",
    "StagnatedSolverWarning",
    "ScalarQuantityOutOfRangeWarning",
    "IllegalInputOrBreakdownWarning",
    "ParameterWarning",
    "BreakdownWarning",
    "LossOfPrecisionWarning",
    "Solver",
]

_T = TypeVar("_T")
_D = TypeVar("_D")

# The criteria that FiPy uses to scale the tolerance.
_Criterion = Literal[
    "default", "legacy", "unscaled", "RHS", "matrix", "initial", "solution", "preconditioned", "natural"
]

class SolverConvergenceWarning(Warning):
    solver: Solver
    iter: int
    relres: float
    def __init__(self, solver: Solver, iter: int, relres: float) -> None: ...

class NormalConvergence(SolverConvergenceWarning): ...
class MaximumIterationWarning(SolverConvergenceWarning): ...
class PreconditionerWarning(SolverConvergenceWarning): ...
class IllConditionedPreconditionerWarning(PreconditionerWarning): ...
class PreconditionerNotPositiveDefiniteWarning(PreconditionerWarning): ...
class MatrixIllConditionedWarning(SolverConvergenceWarning): ...
class StagnatedSolverWarning(SolverConvergenceWarning): ...
class ScalarQuantityOutOfRangeWarning(SolverConvergenceWarning): ...
class IllegalInputOrBreakdownWarning(SolverConvergenceWarning): ...
class ParameterWarning(SolverConvergenceWarning): ...
class BreakdownWarning(SolverConvergenceWarning): ...
class LossOfPrecisionWarning(SolverConvergenceWarning): ...

class Solver:
    DEFAULT_TOLERANCE: ClassVar[float]
    LEGACY_TOLERANCE: ClassVar[float]
    DEFAULT_ITERATIONS: ClassVar[int]
    DEFAULT_PRECONDITIONER: ClassVar[type[Preconditioner] | None]
    criterion: str
    tolerance: float
    iterations: int
    preconditioner: Preconditioner | None
    # FiPy sets these attributes when a term solves an equation. For
    # coupled equations, var and RHSvector are _CoupledCellVariable objects.
    var: CellVariable[AnyUnit] | _CoupledCellVariable
    matrix: _SparseMatrix
    RHSvector: AnyArray | _CoupledCellVariable
    convergence: ConvergenceBase
    # Solver itself raises NotImplementedError. Make an instance of a
    # subclass, for example LinearLUSolver.
    def __init__(
        self,
        tolerance: float | Literal["default"] = "default",
        criterion: _Criterion = "default",
        iterations: int | Literal["default"] = "default",
        precon: Preconditioner | None | Literal["default"] = "default",
    ) -> None: ...
    # If value is "default", value_or_default gives the environment
    # variable envvar or default. Else it gives value.
    @overload
    def value_or_default(self, value: _T, default: _D, envvar: None = None) -> _T | _D: ...
    @overload
    def value_or_default(self, value: _T, default: _D, envvar: str) -> _T | _D | str: ...
    @property
    def default_tolerance(self) -> float: ...
    @property
    def default_preconditioner(self) -> Preconditioner | None: ...
    @overload
    @staticmethod
    def scale_tolerance(tol: None, scale: float) -> None: ...
    @overload
    @staticmethod
    def scale_tolerance(tol: float, scale: float) -> float: ...
    def __enter__(self) -> Self: ...
    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_value: BaseException | None,
        traceback: types.TracebackType | None,
    ) -> None: ...
    def __del__(self) -> None: ...
