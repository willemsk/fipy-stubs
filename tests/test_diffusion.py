"""Solve 1D diffusion the way a user does, and check the types."""

from typing import TYPE_CHECKING, Any

import numpy as np
import pytest
from fipy import (
    CellVariable,
    DiffusionTerm,
    FaceVariable,
    FixedFlux,
    FixedValue,
    Grid1D,
    Grid2D,
    PhysicalField,
    TransientTerm,
)
from fipy.meshes.nonUniformGrid1D import NonUniformGrid1D
from fipy.meshes.uniformGrid1D import UniformGrid1D
from fipy.solvers import LinearCGSolver, LinearLUSolver
from fipy.solvers.pyAMG.preconditioners import SmoothedAggregationPreconditioner
from fipy.terms.binaryTerm import _BinaryTerm  # pyright: ignore[reportPrivateUsage]
from numpy.typing import NDArray
from typing_extensions import assert_type

if TYPE_CHECKING:
    from fipy import Variable  # noqa: F401
    from fipy._typing import AnyUnit  # noqa: F401


def test_transient_diffusion_with_fixed_values() -> None:
    mesh = Grid1D(nx=50, dx=0.02)
    assert_type(mesh, UniformGrid1D)
    assert isinstance(mesh, UniformGrid1D)

    phi = CellVariable(mesh=mesh, name="phi", value=0.0)
    assert_type(phi, CellVariable)
    phi.constrain(value=1.0, where=mesh.facesLeft)
    phi.constrain(value=0.0, where=mesh.facesRight)

    eq = TransientTerm() == DiffusionTerm(coeff=1.0)
    assert_type(eq, _BinaryTerm)
    assert isinstance(eq, _BinaryTerm)

    for _ in range(5):
        eq.solve(var=phi, dt=0.01, solver=LinearLUSolver())

    value = phi.value
    assert_type(value, NDArray[Any])
    assert isinstance(value, np.ndarray)
    assert value.shape == (50,)
    assert 0.0 < float(value[0]) <= 1.0
    assert float(value[-1]) < float(value[0])


def test_sweep_gives_the_residual() -> None:
    mesh = Grid1D(nx=10, dx=0.1)
    phi = CellVariable(mesh=mesh, value=0.0, hasOld=True)
    phi.constrain(value=1.0, where=mesh.facesLeft)
    eq = TransientTerm() == DiffusionTerm(coeff=1.0)
    residual = 1.0
    for _ in range(3):
        phi.updateOld()
        result = eq.sweep(var=phi, dt=0.1)
        assert_type(result, np.float64)
        assert isinstance(result, np.float64)
        residual = float(result)
    assert residual >= 0.0


def test_face_variable_coefficient() -> None:
    mesh = Grid1D(dx=[0.1, 0.2, 0.3, 0.4])
    assert_type(mesh, NonUniformGrid1D)
    assert isinstance(mesh, NonUniformGrid1D)
    phi = CellVariable(mesh=mesh, value=0.0)
    phi.constrain(value=2.0, where=mesh.facesRight)

    face_x = mesh.faceCenters[0]
    coeff = FaceVariable(mesh=mesh, value=1.0 + face_x)
    assert_type(coeff, FaceVariable)
    assert isinstance(coeff, FaceVariable)

    eq = DiffusionTerm(coeff=coeff, var=phi)
    eq.solve()
    assert np.allclose(phi.value, 2.0)

    flux = coeff * phi.faceGrad
    assert_type(flux, FaceVariable)
    assert isinstance(flux, FaceVariable)
    divergence = flux.divergence
    assert_type(divergence, CellVariable)
    assert isinstance(divergence, CellVariable)


def test_pyamg_preconditioner() -> None:
    # A steady 2D diffusion problem with the multigrid preconditioner of PyAMG.
    mesh = Grid2D(nx=20, ny=20, dx=0.05, dy=0.05)
    phi = CellVariable(mesh=mesh, value=0.0)
    phi.constrain(value=1.0, where=mesh.facesLeft)
    phi.constrain(value=0.0, where=mesh.facesRight)

    precon = SmoothedAggregationPreconditioner()
    solver = LinearCGSolver(precon=precon, tolerance=1e-10)
    assert solver.preconditioner is precon
    DiffusionTerm(coeff=1.0).solve(var=phi, solver=solver)

    # The exact solution is linear in x.
    assert np.allclose(phi.value, 1.0 - mesh.x.value, atol=1e-6)


def test_boundary_conditions_keep_a_physical_field() -> None:
    mesh = Grid1D(nx=3, dx=1.0)
    phi = CellVariable(mesh=mesh, value=0.0)
    # FiPy changes a number to a PhysicalField. A variable stays a variable.
    left = FixedValue(faces=mesh.facesLeft, value=1.0)
    assert_type(left.value, "PhysicalField | Variable[AnyUnit]")
    assert isinstance(left.value, PhysicalField)
    right = FixedValue(faces=mesh.facesRight, value=PhysicalField(value=0.0))
    flux = FixedFlux(faces=mesh.facesRight, value=0.0)
    assert isinstance(flux.contribution, PhysicalField)
    DiffusionTerm(coeff=1.0).solve(var=phi, boundaryConditions=(left, right))
    assert float(phi.value[0]) > float(phi.value[-1])


def test_units_compare_only_with_units() -> None:
    metre = PhysicalField(value=1.0, unit="m").unit
    assert metre < PhysicalField(value=2.0, unit="km").unit
    # A number raises an error, also 1 for a unit without a dimension.
    with pytest.raises(expected_exception=TypeError):
        assert metre < 2.0  # type: ignore[operator]  # pyright: ignore[reportOperatorIssue]
    with pytest.raises(expected_exception=AttributeError):
        assert PhysicalField(value=1.0).unit <= 1  # type: ignore[operator]  # pyright: ignore[reportOperatorIssue]
