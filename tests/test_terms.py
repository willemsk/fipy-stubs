"""Arithmetic with terms. "==" gives an equation, and "&" couples equations."""

import numpy as np
import pytest
from fipy import (
    CellVariable,
    DiffusionTerm,
    Grid1D,
    ImplicitSourceTerm,
    TransientTerm,
)
from fipy.matrices.scipyMatrix import (
    _ScipyMeshMatrix,  # pyright: ignore[reportPrivateUsage]
)
from fipy.terms.binaryTerm import _BinaryTerm  # pyright: ignore[reportPrivateUsage]
from fipy.terms.coupledBinaryTerm import (
    _CoupledBinaryTerm,  # pyright: ignore[reportPrivateUsage]
)
from numpy.typing import NDArray
from typing_extensions import assert_type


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
