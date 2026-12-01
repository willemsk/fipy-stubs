from collections.abc import Callable, Sequence
from typing import TypeAlias, TypeVar, overload

import numpy as np
from typing_extensions import Never, Self

from fipy._typing import AnyArray, AnyUnit, FloatArray
from fipy.boundaryConditions.boundaryCondition import BoundaryCondition
from fipy.matrices.sparseMatrix import _SparseMatrix
from fipy.solvers.solver import Solver
from fipy.terms.abstractBinaryTerm import _AbstractBinaryTerm
from fipy.terms.term import Term
from fipy.tools import numerix as numerix
from fipy.variables.cellVariable import CellVariable
from fipy.variables.coupledCellVariable import _CoupledCellVariable

__all__: list[str] = []

__docformat__: str

_R = TypeVar("_R")

# For coupled equations, FiPy gives residualFn the solution variables and
# the right side as _CoupledCellVariable objects.
_CoupledResidualFn: TypeAlias = Callable[[_CoupledCellVariable, _SparseMatrix, _CoupledCellVariable], _R]

# Equations that FiPy solves together, for example the result of eq1 & eq2.
# The solution variable, the error vector and the right side are
# _CoupledCellVariable objects, not CellVariable objects. A residualFn
# receives them too, so some lines silence the "override" error.
class _CoupledBinaryTerm(_AbstractBinaryTerm):
    errorVector: _CoupledCellVariable  # type: ignore[assignment]
    def __init__(self, term: Term, other: Term) -> None: ...
    # The call sets the order of the solution variables and gives the same
    # coupled equation.
    def __call__(self, _vars: Sequence[CellVariable[AnyUnit]]) -> Self: ...
    # FiPy cannot copy, multiply or divide coupled equations.
    def copy(self) -> Never: ...
    def __mul__(self, other: float) -> Never: ...
    def __rmul__(self, other: float) -> Never: ...
    def __truediv__(self, other: float) -> Never: ...
    def __div__(self, other: float) -> Never: ...
    @overload  # type: ignore[override]
    def sweep(
        self,
        var: CellVariable[AnyUnit] | None = None,
        solver: Solver | None = None,
        boundaryConditions: Sequence[BoundaryCondition] = (),
        dt: float | None = None,
        underRelaxation: float | None = None,
        residualFn: None = None,
        cacheResidual: bool = False,
        cacheError: bool = False,
    ) -> np.float64: ...
    @overload
    def sweep(
        self,
        var: CellVariable[AnyUnit] | None = None,
        solver: Solver | None = None,
        boundaryConditions: Sequence[BoundaryCondition] = (),
        dt: float | None = None,
        underRelaxation: float | None = None,
        *,
        residualFn: _CoupledResidualFn[_R],
        cacheResidual: bool = False,
        cacheError: bool = False,
    ) -> _R: ...
    @overload  # type: ignore[override]
    def justResidualVector(
        self,
        var: CellVariable[AnyUnit] | None = None,
        solver: Solver | None = None,
        boundaryConditions: Sequence[BoundaryCondition] = (),
        dt: float | None = None,
        underRelaxation: float | None = None,
        residualFn: None = None,
    ) -> FloatArray: ...
    @overload
    def justResidualVector(
        self,
        var: CellVariable[AnyUnit] | None = None,
        solver: Solver | None = None,
        boundaryConditions: Sequence[BoundaryCondition] = (),
        dt: float | None = None,
        underRelaxation: float | None = None,
        *,
        residualFn: _CoupledResidualFn[_R],
    ) -> _R: ...
    @overload  # type: ignore[override]
    def residualVectorAndNorm(
        self,
        var: CellVariable[AnyUnit] | None = None,
        solver: Solver | None = None,
        boundaryConditions: Sequence[BoundaryCondition] = (),
        dt: float | None = None,
        underRelaxation: float | None = None,
        residualFn: None = None,
    ) -> tuple[FloatArray, np.float64]: ...
    @overload
    def residualVectorAndNorm(
        self,
        var: CellVariable[AnyUnit] | None = None,
        solver: Solver | None = None,
        boundaryConditions: Sequence[BoundaryCondition] = (),
        dt: float | None = None,
        underRelaxation: float | None = None,
        *,
        residualFn: _CoupledResidualFn[AnyArray],
    ) -> tuple[AnyArray, np.float64]: ...
    def justErrorVector(  # type: ignore[override]
        self,
        var: CellVariable[AnyUnit] | None = None,
        solver: Solver | None = None,
        boundaryConditions: Sequence[BoundaryCondition] = (),
        dt: float = 1.0,
        underRelaxation: float | None = None,
        residualFn: _CoupledResidualFn[AnyArray] | None = None,
    ) -> _CoupledCellVariable: ...
    # FiPy gives None, with a warning, until you call cacheRHSvector() and
    # then solve(), sweep() or justResidualVector().
    @property
    def RHSvector(self) -> _CoupledCellVariable | None: ...  # type: ignore[override]
