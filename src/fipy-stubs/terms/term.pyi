from collections.abc import Callable, Sequence
from typing import Literal, TypeAlias, TypeVar, overload

import numpy as np
from typing_extensions import Never, Self

from fipy._typing import AnyArray, AnyUnit, FloatArray, Numeric, Scalar
from fipy.boundaryConditions.boundaryCondition import BoundaryCondition
from fipy.matrices.scipyMatrix import _ScipyMeshMatrix
from fipy.matrices.sparseMatrix import _SparseMatrix
from fipy.solvers.solver import Solver
from fipy.terms.binaryTerm import _BinaryTerm
from fipy.terms.coupledBinaryTerm import _CoupledBinaryTerm
from fipy.terms.firstOrderAdvectionTerm import FirstOrderAdvectionTerm
from fipy.terms.residualTerm import ResidualTerm
from fipy.tools.dimensions.physicalField import PhysicalField
from fipy.variables.cellVariable import CellVariable
from fipy.variables.faceVariable import FaceVariable
from fipy.variables.variable import Variable

__all__ = ["Term"]

_U = TypeVar("_U", bound=AnyUnit)
_R = TypeVar("_R")

# A coefficient of a term: a number, an array or a variable.
_Coeff: TypeAlias = Numeric | Variable[AnyUnit] | PhysicalField
# FiPy calls residualFn(var, matrix, RHSvector) for the residual vector and
# for its norm.
_ResidualFn: TypeAlias = Callable[[CellVariable[AnyUnit], _SparseMatrix, AnyArray], _R]
# Something that FiPy can add to a term. FiPy makes a source term from a
# number, an array or a variable.
_TermOperand: TypeAlias = Term | Numeric | Variable[AnyUnit]
# A NumPy array on the left side of a term operates on each element of the
# array. So the reflected operators do not accept an array.
_RTermOperand: TypeAlias = (
    Scalar | Sequence[Scalar] | Sequence[Sequence[Scalar]] | Variable[AnyUnit]
)
# FiPy cannot negate these terms, so "term - other" and "term == other"
# raise TypeError.
_NoNegTerm: TypeAlias = FirstOrderAdvectionTerm | ResidualTerm

class Term:
    coeff: _Coeff | Sequence[_Coeff]
    # FiPy computes the geometric coefficient when it builds the matrix.
    geomCoeff: object
    var: CellVariable[AnyUnit] | None
    # FiPy sets these attributes only in sweep(), with cacheResidual=True
    # and cacheError=True. Before that, they do not exist.
    residualVector: FloatArray | None
    errorVector: CellVariable[AnyUnit]
    # Term itself raises AbstractBaseClassError. Make an instance of a
    # subclass, for example DiffusionTerm.
    def __init__(self, coeff: _Coeff | Sequence[_Coeff] = 1.0, var: CellVariable[AnyUnit] | None = None) -> None: ...
    # copy() raises TypeError for the sum of terms, the coupled equations,
    # the advection terms and ResidualTerm.
    def copy(self) -> Self: ...
    def solve(
        self,
        var: CellVariable[AnyUnit] | None = None,
        solver: Solver | None = None,
        boundaryConditions: Sequence[BoundaryCondition] = (),
        dt: float | None = None,
    ) -> None: ...
    # sweep gives the norm of the residual before the solution, or the
    # result of residualFn.
    @overload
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
        residualFn: _ResidualFn[_R],
        cacheResidual: bool = False,
        cacheError: bool = False,
    ) -> _R: ...
    @overload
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
        residualFn: _ResidualFn[_R],
    ) -> _R: ...
    @overload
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
        residualFn: _ResidualFn[AnyArray],
    ) -> tuple[AnyArray, np.float64]: ...
    # The error vector is a copy of the solution variable.
    @overload
    def justErrorVector(
        self,
        var: CellVariable[_U],
        solver: Solver | None = None,
        boundaryConditions: Sequence[BoundaryCondition] = (),
        dt: float = 1.0,
        underRelaxation: float | None = None,
        residualFn: _ResidualFn[AnyArray] | None = None,
    ) -> CellVariable[_U]: ...
    @overload
    def justErrorVector(
        self,
        var: None = None,
        solver: Solver | None = None,
        boundaryConditions: Sequence[BoundaryCondition] = (),
        dt: float = 1.0,
        underRelaxation: float | None = None,
        residualFn: _ResidualFn[AnyArray] | None = None,
    ) -> CellVariable[AnyUnit]: ...
    def cacheMatrix(self) -> None: ...
    # FiPy gives None, with a warning, until you call cacheMatrix() and then
    # solve(), sweep() or justResidualVector(). With the SciPy suite, the
    # matrix is a _ScipyMeshMatrix.
    @property
    def matrix(self) -> _ScipyMeshMatrix | None: ...
    def cacheRHSvector(self) -> None: ...
    # FiPy gives None, with a warning, until you call cacheRHSvector() and
    # then solve(), sweep() or justResidualVector().
    @property
    def RHSvector(self) -> FloatArray | None: ...
    def getDefaultSolver(
        self, var: CellVariable[AnyUnit] | None = None, solver: Solver | None = None, *args: object, **kwargs: object
    ) -> Solver: ...
    # The operators build equations. A term plus 0 gives the same term. A
    # term plus another term, a number or a variable gives a _BinaryTerm.
    # A float that is 0 at run time also gives the same term, so a float
    # gives a union. "==" moves the right side to the left side, so it
    # gives an equation and not a bool. A FaceVariable gives TypeError.
    @overload
    def __add__(self, other: FaceVariable[AnyUnit]) -> Never: ...
    @overload
    def __add__(self, other: Literal[0]) -> Self: ...
    @overload
    def __add__(self, other: Term | AnyArray | Variable[AnyUnit]) -> _BinaryTerm: ...
    @overload
    def __add__(self, other: _TermOperand) -> Self | _BinaryTerm: ...
    @overload
    def __radd__(self, other: Literal[0]) -> Self: ...
    @overload
    def __radd__(self, other: Term | Variable[AnyUnit]) -> _BinaryTerm: ...
    @overload
    def __radd__(self, other: _RTermOperand) -> Self | _BinaryTerm: ...
    # Term raises NotImplementedError. Each subclass gives a new term of its
    # own class.
    def __neg__(self) -> Self: ...
    def __pos__(self) -> Self: ...
    @overload
    def __sub__(self, other: FaceVariable[AnyUnit] | _NoNegTerm) -> Never: ...
    @overload
    def __sub__(self, other: Literal[0]) -> Self: ...
    @overload
    def __sub__(self, other: Term | AnyArray | Variable[AnyUnit]) -> _BinaryTerm: ...
    @overload
    def __sub__(self, other: _TermOperand) -> Self | _BinaryTerm: ...
    @overload
    def __rsub__(self, other: Literal[0]) -> Self: ...
    @overload
    def __rsub__(self, other: Variable[AnyUnit]) -> _BinaryTerm: ...
    @overload
    def __rsub__(self, other: _RTermOperand) -> Self | _BinaryTerm: ...
    @overload  # type: ignore[override]
    def __eq__(self, other: FaceVariable[AnyUnit] | _NoNegTerm) -> Never: ...
    @overload
    def __eq__(self, other: Literal[0]) -> Self: ...
    @overload
    def __eq__(self, other: Term | AnyArray | Variable[AnyUnit]) -> _BinaryTerm: ...
    @overload
    def __eq__(self, other: _TermOperand) -> Self | _BinaryTerm: ...
    def __hash__(self) -> int: ...
    # Only an int or a float can multiply or divide a term. Term raises
    # NotImplementedError, and _CoupledBinaryTerm too.
    def __mul__(self, other: float) -> Self: ...
    def __rmul__(self, other: float) -> Self: ...
    def __truediv__(self, other: float) -> Self: ...
    def __div__(self, other: float) -> Self: ...
    # "&" couples two equations. "&" with 0 gives the same term.
    @overload
    def __and__(self, other: Term) -> _CoupledBinaryTerm: ...
    @overload
    def __and__(self, other: Literal[0]) -> Self: ...
    @overload
    def __rand__(self, other: Term) -> _CoupledBinaryTerm: ...
    @overload
    def __rand__(self, other: Literal[0]) -> Self: ...

class __Term(Term): ...
