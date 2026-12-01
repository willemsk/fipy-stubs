"""Solve 1D diffusion the way a user does, and check the types."""

from typing import Any, assert_type

import numpy as np
from fipy import (
    CellVariable,
    DiffusionTerm,
    FaceVariable,
    Grid1D,
    TransientTerm,
)
from fipy.meshes.nonUniformGrid1D import NonUniformGrid1D
from fipy.meshes.uniformGrid1D import UniformGrid1D
from fipy.solvers import LinearLUSolver
from fipy.terms.binaryTerm import _BinaryTerm  # pyright: ignore[reportPrivateUsage]
from numpy.typing import NDArray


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
