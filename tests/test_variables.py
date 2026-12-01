"""Arithmetic with variables. Each result has the class that FiPy makes."""

from types import NotImplementedType
from typing import TYPE_CHECKING, Any

import numpy as np
import pytest
from fipy import CellVariable, FaceVariable, Grid1D, Variable
from fipy.tools import numerix
from fipy.tools.dimensions.physicalField import PhysicalField
from numpy.typing import NDArray
from typing_extensions import assert_never, assert_type

if TYPE_CHECKING:
    from fipy._typing import AnyUnit  # noqa: F401
    from fipy.boundaryConditions.constraint import Constraint  # noqa: F401


def test_cell_variable_arithmetic() -> None:
    mesh = Grid1D(nx=4, dx=1.0)
    c = CellVariable(mesh=mesh, value=1.0)
    d = CellVariable(mesh=mesh, value=2.0)
    v = Variable(value=3.0)

    total = c + 1
    assert_type(total, CellVariable)
    assert isinstance(total, CellVariable)
    assert_type(1 + c, CellVariable)
    assert_type(c * d, CellVariable)
    assert_type(c - d / 2.0, CellVariable)
    assert_type(c**2, CellVariable)
    assert_type(2.0**c, CellVariable)
    assert_type(-c, CellVariable)
    assert_type(abs(c), CellVariable)

    # A Variable and a CellVariable give a CellVariable in both orders.
    assert_type(c + v, CellVariable)
    assert_type(v + c, CellVariable)
    assert isinstance(v + c, CellVariable)
    assert np.allclose((v + c).value, 4.0)

    # An array of the length of the mesh gives a CellVariable.
    assert_type(c + np.ones(shape=4), CellVariable)
    assert isinstance(c + np.ones(shape=4), CellVariable)

    # Comparisons give a variable of bools, not a bool.
    mask = c > 0.5
    assert_type(mask, CellVariable)
    assert isinstance(mask, CellVariable)
    assert mask.value.dtype == np.bool_
    assert_type(c == d, CellVariable)
    assert isinstance(c == d, CellVariable)
    assert_type((c > 0) & (d < 3), CellVariable)


def test_face_variable_arithmetic() -> None:
    mesh = Grid1D(nx=4, dx=1.0)
    f = FaceVariable(mesh=mesh, value=1.0)
    assert_type(f * 2, FaceVariable)
    assert isinstance(f * 2, FaceVariable)
    faces = mesh.facesLeft | mesh.facesRight
    assert_type(faces, FaceVariable)
    assert isinstance(faces, FaceVariable)
    assert faces.value.dtype == np.bool_


def test_reductions_and_items_give_variables() -> None:
    mesh = Grid1D(nx=3, dx=1.0)
    c = CellVariable(mesh=mesh, value=[1.0, 2.0, 3.0])
    largest = c.max()
    assert_type(largest, Variable)
    assert isinstance(largest, Variable)
    assert float(largest) == 3.0
    first = c[0]
    assert_type(first, Variable)
    assert isinstance(first, Variable)
    assert_type(c.sum(), Variable)
    assert float(c.sum()) == 6.0
    assert_type(c.cellVolumeAverage, Variable)


def test_derived_variables() -> None:
    mesh = Grid1D(nx=3, dx=1.0)
    c = CellVariable(mesh=mesh, value=[1.0, 2.0, 4.0])
    assert_type(c.grad, CellVariable)
    assert isinstance(c.grad, CellVariable)
    assert_type(c.faceGrad, FaceVariable)
    assert isinstance(c.faceGrad, FaceVariable)
    assert_type(c.faceValue, FaceVariable)
    assert isinstance(c.harmonicFaceValue, FaceVariable)
    assert_type(c.old, CellVariable)
    assert_type(c.copy(), CellVariable)
    assert_type(c.mag, CellVariable)
    assert isinstance(c.mag, CellVariable)
    assert_type(c.globalValue, NDArray[Any])
    assert isinstance(c.globalValue, np.ndarray)
    assert_type(c(), NDArray[Any])
    assert_type(mesh.x, CellVariable)
    assert isinstance(mesh.x, CellVariable)


def test_a_variable_with_a_unit() -> None:
    mesh = Grid1D(nx=3, dx=1.0)
    length = CellVariable(mesh=mesh, value=2.0, unit="m")
    assert_type(length, "CellVariable[AnyUnit]")
    value = length.value
    assert_type(value, "NDArray[Any] | PhysicalField")
    assert isinstance(value, PhysicalField)
    assert_type(length * 2, "CellVariable[AnyUnit]")
    assert isinstance(length * 2, CellVariable)
    # The comparison has no unit.
    shorter = length < PhysicalField(value=3.0, unit="m")
    assert_type(shorter, CellVariable)
    assert isinstance(shorter.value, np.ndarray)
    assert bool(shorter.value.all())
    # A variable without a unit stays without a unit.
    plain = CellVariable(mesh=mesh, value=2.0)
    assert_type(plain * 3, CellVariable)
    assert isinstance((plain * 3).value, np.ndarray)


def test_numerix_wrappers() -> None:
    mesh = Grid1D(nx=3, dx=1.0)
    c = CellVariable(mesh=mesh, value=[1.0, 2.0, 3.0])
    close = numerix.allclose(first=c, second=c)
    assert_type(close, Variable)
    assert isinstance(close, Variable)
    assert bool(close)
    assert_type(numerix.allclose(first=np.ones(shape=2), second=1.0), np.bool_)
    norm = numerix.dot(a1=c.grad, a2=c.grad)
    assert_type(norm, CellVariable)
    assert isinstance(norm, CellVariable)
    ids = numerix.nearest(data=np.zeros(shape=(1, 3)), points=np.ones(shape=(1, 2)))
    assert_type(ids, NDArray[np.int64])
    assert ids.dtype == np.int64
    # numerix gives the NumPy functions that FiPy does not change. Their
    # types come from the stubs of NumPy, so they change with NumPy.
    assert numerix.linspace is np.linspace


def test_operators_without_a_reflected_form() -> None:
    mesh = Grid1D(nx=3, dx=1.0)
    c = CellVariable(mesh=mesh, value=[1.0, 2.0, 3.0])
    v = Variable(value=2.0)
    # FiPy has no __rmod__, __rand__ and __ror__, so a mesh variable must be
    # on the left side.
    assert_type(c % v, CellVariable)
    assert isinstance(c % v, CellVariable)
    with pytest.raises(expected_exception=TypeError):
        assert_never(v % c)
    with pytest.raises(expected_exception=TypeError):
        assert_never(Variable(value=True) & (c > 0))
    with pytest.raises(expected_exception=TypeError):
        assert_never(Variable(value=True) | (c > 0))
    vector = CellVariable(mesh=mesh, value=1.0, rank=1)
    assert_type(vector.dot(other=Variable(value=[2.0])), CellVariable)
    # With a mesh variable, Variable.dot gives NotImplemented and no
    # variable. It raises no error.
    wrong = Variable(value=[2.0]).dot(other=vector)
    assert_type(wrong, NotImplementedType)
    assert wrong is NotImplemented


def test_rdot_keeps_the_class() -> None:
    mesh = Grid1D(nx=3, dx=1.0)
    c = CellVariable(mesh=mesh, value=[1.0, 2.0, 4.0])
    product = c.grad.rdot(other=c.grad)
    assert_type(product, CellVariable)
    assert isinstance(product, CellVariable)
    assert isinstance(product.value, np.ndarray)
    flux = c.faceGrad.rdot(other=c.faceGrad)
    assert_type(flux, FaceVariable)
    assert isinstance(flux, FaceVariable)


def test_attributes_that_fipy_sets_later() -> None:
    mesh = Grid1D(nx=3, dx=1.0)
    c = CellVariable(mesh=mesh, value=[1.0, 2.0, 3.0])
    assert not hasattr(c, "faceConstraints")
    c.constrain(value=0.0, where=mesh.facesLeft)
    assert_type(c.faceConstraints, "list[Constraint]")
    assert len(c.faceConstraints) == 1
    assert float(c.cellVolumeAverage) == 2.0
    assert isinstance(c.volumeAverage, Variable)
