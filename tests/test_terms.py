"""Arithmetic with terms. "==" gives an equation, and "&" couples equations."""

from typing import TYPE_CHECKING

import numpy as np
import pytest
import scipy.sparse as sp
from fipy import (
    AdvectionTerm,
    CellVariable,
    DiffusionTerm,
    FaceVariable,
    Grid1D,
    ImplicitSourceTerm,
    LinearLUSolver,
    ResidualTerm,
    TransientTerm,
)
from fipy.matrices.scipyMatrix import (
    _ScipyMeshMatrix,  # pyright: ignore[reportPrivateUsage]
)
from fipy.matrices.sparseMatrix import _SparseMatrix  # pyright: ignore[reportPrivateUsage]
from fipy.terms import SolutionVariableNumberError
from fipy.terms.binaryTerm import _BinaryTerm  # pyright: ignore[reportPrivateUsage]
from fipy.terms.coupledBinaryTerm import (
    _CoupledBinaryTerm,  # pyright: ignore[reportPrivateUsage]
)
from fipy.variables.coupledCellVariable import (
    _CoupledCellVariable,  # pyright: ignore[reportPrivateUsage]
)
from numpy.typing import NDArray
from typing_extensions import assert_never, assert_type

if TYPE_CHECKING:
    from fipy._typing import AnyUnit  # noqa: F401
    from fipy.terms.term import _Coeff  # pyright: ignore[reportPrivateUsage]  # noqa: F401


def test_term_operators() -> None:
    diffusion = DiffusionTerm(coeff=1.0)
    transient = TransientTerm()
    # Zero gives the same term.
    same = transient == 0
    assert_type(same, TransientTerm)
    assert same is transient
    # A term gives an equation.
    eq = transient == diffusion + ImplicitSourceTerm(coeff=2.0)
    assert_type(eq, _BinaryTerm)
    assert isinstance(eq, _BinaryTerm)
    # A number that is zero only at run time gives a union.
    zero = 0.0
    either = transient + zero
    assert_type(either, TransientTerm | _BinaryTerm)
    assert isinstance(either, TransientTerm)
    # A number times a term gives a term of the same class.
    assert_type(2 * diffusion, DiffusionTerm)
    assert isinstance(2 * diffusion, DiffusionTerm)
    assert_type(-diffusion, DiffusionTerm)
    assert_type(diffusion / 2, DiffusionTerm)


def test_terms_with_variables() -> None:
    mesh = Grid1D(nx=4, dx=1.0)
    c = CellVariable(mesh=mesh, value=1.0)
    eq = TransientTerm() == DiffusionTerm(coeff=c) + c
    assert_type(eq, _BinaryTerm)
    assert isinstance(eq, _BinaryTerm)
    # A variable plus a term gives an equation too.
    assert_type(c + DiffusionTerm(coeff=1.0), _BinaryTerm)
    assert isinstance(c + DiffusionTerm(coeff=1.0), _BinaryTerm)


def test_coupled_equations() -> None:
    mesh = Grid1D(nx=4, dx=1.0)
    a = CellVariable(mesh=mesh, value=1.0)
    b = CellVariable(mesh=mesh, value=0.0)
    eq_a = TransientTerm(var=a) == DiffusionTerm(coeff=1.0, var=a) - ImplicitSourceTerm(
        coeff=1.0, var=a
    )
    eq_b = TransientTerm(var=b) == DiffusionTerm(coeff=1.0, var=b) + ImplicitSourceTerm(
        coeff=1.0, var=a
    )
    coupled = eq_a & eq_b
    assert_type(coupled, _CoupledBinaryTerm)
    assert isinstance(coupled, _CoupledBinaryTerm)
    coupled.solve(dt=0.1)
    assert float(np.max(a=a.value)) < 1.0
    assert float(np.min(a=b.value)) > 0.0


def test_matrix_and_residual() -> None:
    mesh = Grid1D(nx=4, dx=1.0)
    c = CellVariable(mesh=mesh, value=0.0)
    c.constrain(value=1.0, where=mesh.facesLeft)
    eq = TransientTerm() == DiffusionTerm(coeff=1.0)
    # Before the cache and a solution, FiPy gives None with a warning.
    with pytest.warns(UserWarning):
        early_matrix = eq.matrix
    with pytest.warns(UserWarning):
        early_rhs = eq.RHSvector
    assert early_matrix is None and early_rhs is None
    eq.cacheMatrix()
    eq.cacheRHSvector()
    vector, norm = eq.residualVectorAndNorm(var=c, dt=1.0)
    assert_type(norm, np.float64)
    assert isinstance(norm, np.float64)
    assert vector.dtype == np.float64
    error = eq.justErrorVector(var=c, dt=1.0)
    assert_type(error, CellVariable)
    assert isinstance(error, CellVariable)
    matrix, rhs = eq.matrix, eq.RHSvector
    assert_type(matrix, _ScipyMeshMatrix | None)
    assert_type(rhs, NDArray[np.float64] | None)
    assert matrix is not None and rhs is not None
    assert matrix.takeDiagonal().shape == (4,)
    assert rhs.shape == (4,)


def test_coupled_equations_give_coupled_variables() -> None:
    mesh = Grid1D(nx=4, dx=1.0)
    a = CellVariable(mesh=mesh, value=1.0)
    b = CellVariable(mesh=mesh, value=0.0)
    eq_a = TransientTerm(var=a) == DiffusionTerm(coeff=1.0, var=a)
    eq_b = TransientTerm(var=b) == DiffusionTerm(coeff=1.0, var=b)
    coupled = eq_a & eq_b
    # The negation adds the two equations, so they are not coupled.
    negated = -coupled
    assert_type(negated, _BinaryTerm)
    assert type(negated) is _BinaryTerm
    coupled.cacheRHSvector()
    solver = LinearLUSolver()
    coupled.solve(dt=1.0, solver=solver)
    assert_type(solver.var, "CellVariable[AnyUnit] | _CoupledCellVariable")
    assert isinstance(solver.var, _CoupledCellVariable)
    assert isinstance(solver.RHSvector, _CoupledCellVariable)
    rhs = coupled.RHSvector
    assert_type(rhs, _CoupledCellVariable | None)
    assert isinstance(rhs, _CoupledCellVariable)
    error = coupled.justErrorVector(dt=1.0)
    assert_type(error, _CoupledCellVariable)
    assert isinstance(error, _CoupledCellVariable)
    assert not isinstance(error, CellVariable)
    assert error.shape == (8,)

    def norm(
        var: _CoupledCellVariable, matrix: _SparseMatrix, RHSvector: _CoupledCellVariable
    ) -> float:
        assert isinstance(var, _CoupledCellVariable)
        assert isinstance(RHSvector, _CoupledCellVariable)
        return float(np.max(a=np.abs(RHSvector.value)))

    assert_type(coupled.sweep(dt=1.0, residualFn=norm), float)
    # FiPy finds the variables of coupled equations itself.
    with pytest.raises(expected_exception=SolutionVariableNumberError):
        coupled.sweep(var=a, dt=1.0)  # type: ignore[call-overload]  # pyright: ignore[reportCallIssue, reportArgumentType]
    # FiPy cannot multiply or copy coupled equations.
    with pytest.raises(expected_exception=NotImplementedError):
        assert_never(2 * coupled)
    with pytest.raises(expected_exception=TypeError):
        assert_never(coupled.copy())
    with pytest.raises(expected_exception=TypeError):
        assert_never(eq_a.copy())


def test_terms_that_fipy_cannot_negate() -> None:
    mesh = Grid1D(nx=4, dx=1.0)
    c = CellVariable(mesh=mesh, value=1.0)
    velocity = FaceVariable(mesh=mesh, value=1.0, rank=1)
    advection = AdvectionTerm(coeff=velocity)
    # "+" is correct, but FiPy 4.0.3 cannot negate the term.
    assert_type(TransientTerm() + advection, _BinaryTerm)
    assert isinstance(TransientTerm() + advection, _BinaryTerm)
    with pytest.raises(expected_exception=TypeError):
        assert_never(TransientTerm() == advection)
    with pytest.raises(expected_exception=TypeError):
        assert_never(TransientTerm() - advection)
    with pytest.raises(expected_exception=TypeError):
        assert_never(c - advection)
    with pytest.raises(expected_exception=TypeError):
        assert_never(1.0 - advection)
    with pytest.raises(expected_exception=TypeError):
        assert_never(-advection)
    with pytest.raises(expected_exception=TypeError):
        assert_never(2 * advection)
    with pytest.raises(expected_exception=TypeError):
        assert_never(advection.copy())
    residual = ResidualTerm(equation=DiffusionTerm(coeff=1.0))
    with pytest.raises(expected_exception=TypeError):
        assert_never(TransientTerm() == residual)


def test_face_variables_and_arrays_with_terms() -> None:
    mesh = Grid1D(nx=3, dx=1.0)
    flux = FaceVariable(mesh=mesh, value=1.0)
    diffusion = DiffusionTerm(coeff=1.0)
    # A FaceVariable cannot be a source.
    with pytest.raises(expected_exception=TypeError):
        assert_never(diffusion + flux)
    with pytest.raises(expected_exception=TypeError):
        assert_never(flux + diffusion)
    with pytest.raises(expected_exception=TypeError):
        assert_never(diffusion == flux)
    # A variable on the left of "==" gives a variable of bools, not an
    # equation.
    c = CellVariable(mesh=mesh, value=1.0)
    same = c == diffusion
    assert_type(same, CellVariable)
    assert isinstance(same, CellVariable)
    assert not hasattr(same, "solve")
    # An array on the left operates on each element.
    many = np.ones(shape=3) - diffusion  # type: ignore[operator]  # pyright: ignore[reportOperatorIssue, reportUnknownVariableType]
    assert isinstance(many, np.ndarray)
    assert isinstance(many[0], _BinaryTerm)


def test_the_coefficients_of_a_diffusion_term() -> None:
    assert_type(DiffusionTerm().coeff, "list[_Coeff] | tuple[_Coeff, ...]")
    assert isinstance(DiffusionTerm().coeff, tuple)
    assert isinstance(DiffusionTerm(coeff=1.0).coeff, list)


def test_the_scipy_matrix() -> None:
    mesh = Grid1D(nx=3, dx=1.0)
    c = CellVariable(mesh=mesh, value=0.0)
    c.constrain(value=1.0, where=mesh.facesLeft)
    eq = DiffusionTerm(coeff=1.0)
    eq.cacheMatrix()
    eq.solve(var=c)
    matrix = eq.matrix
    assert matrix is not None
    # Only 0 is a number that "+" accepts.
    assert_type(matrix + 0, _ScipyMeshMatrix)
    assert matrix + 0 is matrix
    with pytest.raises(expected_exception=AttributeError):
        matrix + 1.0  # type: ignore[operator]  # pyright: ignore[reportOperatorIssue, reportUnusedExpression]
    rows, columns, values = matrix.CSR
    assert rows.dtype in (np.int32, np.int64)
    assert columns.dtype in (np.int32, np.int64)
    assert values.dtype == np.float64
    block = matrix.take(id1=[0, 1], id2=[0, 1])
    assert_type(block, "np.matrix[tuple[int, int], np.dtype[np.float64]]")
    assert isinstance(block, np.matrix)
    corner = matrix.take(id1=0, id2=0)
    assert_type(corner, np.float64)
    assert isinstance(corner, np.float64)
    assert isinstance(matrix.take(id1=np.int64(0), id2=np.int64(0)), np.float64)
    # A scalar index and a list of indices give a sparse row.
    row = matrix.take(id1=0, id2=[0, 1])
    assert_type(row, "sp.csr_matrix[np.float64]")
    assert isinstance(row, sp.csr_matrix)
    assert row.shape == (1, 2)
    product = matrix * [1.0, 1.0, 1.0]
    assert_type(product, NDArray[np.float64])
    assert isinstance(product, np.ndarray)
