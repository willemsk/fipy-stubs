"""The ufuncs of numerix. A variable argument gives a variable that FiPy evaluates later."""

from types import NotImplementedType
from typing import TYPE_CHECKING, Any

import numpy as np
import pytest
from fipy import CellVariable, FaceVariable, Grid1D, PhysicalField, Variable
from fipy.tools import numerix, serialComm
from fipy.tools.vector import putAdd
from numpy.typing import NDArray
from typing_extensions import assert_never, assert_type

if TYPE_CHECKING:
    from fipy._typing import AnyUnit


def test_unary_ufuncs_keep_the_class() -> None:
    mesh = Grid1D(nx=3, dx=1.0)
    temperature = CellVariable(mesh=mesh, value=[300.0, 400.0, 500.0])

    # An Arrhenius rate: the result changes when the temperature changes.
    rate = numerix.exp(-1000.0 / temperature)
    assert_type(rate, CellVariable)
    assert isinstance(rate, CellVariable)
    temperature.setValue(value=1000.0)
    assert np.allclose(rate.value, np.exp(-1.0))

    face = FaceVariable(mesh=mesh, value=4.0)
    root = numerix.sqrt(face)
    assert_type(root, FaceVariable)
    assert isinstance(root, FaceVariable)
    assert np.allclose(root.value, 2.0)

    scalar = numerix.log(Variable(value=1.0))
    assert_type(scalar, Variable)
    assert isinstance(scalar, Variable)
    assert float(scalar) == 0.0


def test_unary_ufuncs_keep_the_unit() -> None:
    mesh = Grid1D(nx=2, dx=1.0)
    area = CellVariable(mesh=mesh, value=4.0, unit="m**2")
    side = numerix.sqrt(area)
    assert_type(side, "CellVariable[AnyUnit]")
    assert isinstance(side, CellVariable)
    assert side.unit == CellVariable(mesh=mesh, value=1.0, unit="m").unit


def test_binary_ufuncs_with_the_variable_first() -> None:
    mesh = Grid1D(nx=3, dx=1.0)
    c = CellVariable(mesh=mesh, value=[-1.0, 0.5, 2.0])

    clipped = numerix.maximum(c, 0.0)
    assert_type(clipped, CellVariable)
    assert isinstance(clipped, CellVariable)
    assert np.allclose(clipped.value, [0.0, 0.5, 2.0])

    angle = numerix.arctan2(c, np.ones(shape=3))
    assert_type(angle, CellVariable)
    assert isinstance(angle, CellVariable)

    # A plain Variable as second argument also gives a variable.
    shifted = numerix.add(1.0, Variable(value=2.0))
    assert_type(shifted, Variable)
    assert isinstance(shifted, Variable)
    assert float(shifted) == 3.0


def test_binary_ufuncs_with_a_mesh_variable_second_give_not_implemented() -> None:
    # This is a defect of FiPy 4.0.3. Put the variable first.
    mesh = Grid1D(nx=3, dx=1.0)
    c = CellVariable(mesh=mesh, value=1.0)
    result = numerix.maximum(0.0, c)
    assert_type(result, NotImplementedType)
    assert result is NotImplemented


def test_bool_ufuncs_give_variables_of_bools() -> None:
    mesh = Grid1D(nx=3, dx=1.0)
    c = CellVariable(mesh=mesh, value=[0.0, 1.0, 2.0], unit="m")

    positive = numerix.greater(c, 0.5)
    assert_type(positive, CellVariable)
    assert isinstance(positive, CellVariable)
    assert positive.value.dtype == np.bool_

    both = numerix.logical_and(positive, numerix.less(c, 1.5))
    assert_type(both, CellVariable)
    assert list(both.value) == [False, True, False]

    missing = numerix.isnan(c)
    assert_type(missing, CellVariable)
    assert not missing.value.any()


def test_ufuncs_without_a_variable_give_numpy_results() -> None:
    values = numerix.exp(np.zeros(shape=3))
    assert_type(values, NDArray[Any])
    assert isinstance(values, np.ndarray)

    flags = numerix.isfinite(np.ones(shape=2))
    assert_type(flags, NDArray[np.bool_])
    assert flags.dtype == np.bool_

    larger = numerix.greater(np.ones(shape=2), 0.0)
    assert_type(larger, NDArray[np.bool_])
    assert bool(larger.all())


# The stubs type each ufunc of numerix with one result and no core
# dimensions. This test shows the rule of the stubs for all of them.
_UFUNCS = [
    name
    for name in sorted(numerix.__all__)
    if isinstance(getattr(numerix, name), np.ufunc)
    and getattr(numerix, name).nout == 1
    and getattr(numerix, name).signature is None
    and name != "isnat"
]


# Values outside the domain of a ufunc give NaN and a warning.
@pytest.mark.filterwarnings("ignore::RuntimeWarning")
@pytest.mark.parametrize(argnames="name", argvalues=_UFUNCS)
def test_each_ufunc_gives_a_variable(name: str) -> None:
    ufunc: np.ufunc = getattr(numerix, name)
    integer = not any(t[0] in "efdgFDG" for t in ufunc.types)
    value = 2 if integer or name == "ldexp" else 0.5
    mesh = Grid1D(nx=3, dx=1.0)
    variables: list[Variable[AnyUnit]] = [
        CellVariable(mesh=mesh, value=value),
        FaceVariable(mesh=mesh, value=value),
        Variable(value=[value] * 3),
    ]
    for variable in variables:
        other = np.full(shape=variable.shape, fill_value=value)
        if ufunc.nin == 1:
            results = [ufunc(variable)]
        elif type(variable) is Variable:
            results = [ufunc(variable, other), ufunc(other, variable)]
        else:
            results = [ufunc(variable, other)]
            assert ufunc(other, variable) is NotImplemented
        for result in results:
            assert np.asarray(result).shape == variable.shape
            assert isinstance(result, type(variable))


def test_helpers_with_the_variable_second() -> None:
    mesh = Grid1D(nx=3, dx=1.0)
    c = CellVariable(mesh=mesh, value=[1.0, 2.0, 3.0])
    close = numerix.isclose(first=1.0, second=c)
    assert_type(close, CellVariable)
    assert isinstance(close, CellVariable)
    assert bool(close.value[0])
    length = numerix.sqrtDot(a1=np.ones(shape=(1, 3)), a2=mesh.cellCenters)
    assert_type(length, CellVariable)
    assert isinstance(length, CellVariable)
    same = numerix.isclose(
        first=PhysicalField(value=1.0, unit="m"), second=PhysicalField(value=1.0, unit="m")
    )
    assert bool(same)
    # The norms drop the unit.
    with_unit = CellVariable(mesh=mesh, value=1.0, unit="m")
    norm = numerix.L2norm(arr=with_unit)
    assert isinstance(norm, np.float64)
    # sqrtDot needs an array of vectors before a variable.
    with pytest.raises(expected_exception=IndexError):
        numerix.sqrtDot(a1=1.0, a2=mesh.cellCenters)  # type: ignore[call-overload]  # pyright: ignore[reportCallIssue, reportArgumentType]


def test_take_and_sum_need_arrays() -> None:
    values = np.array(object=[1.0, 2.0, 3.0])
    one = numerix.take(a=values, indices=0)
    assert_type(one, "NDArray[Any] | np.generic")
    assert isinstance(one, np.float64)
    other = numerix.take(a=values, indices=np.int64(0))
    assert_type(other, "NDArray[Any] | np.generic")
    assert isinstance(other, np.float64)
    some = numerix.take(a=values, indices=[0, 2])
    assert_type(some, NDArray[Any])
    assert isinstance(some, np.ndarray)
    with pytest.raises(expected_exception=TypeError):
        numerix.take(a=1.0, indices=[0])  # type: ignore[call-overload]  # pyright: ignore[reportCallIssue, reportArgumentType]
    with pytest.raises(expected_exception=AttributeError):
        numerix.sum(arr=[1.0, 2.0])  # type: ignore[call-overload]  # pyright: ignore[reportCallIssue, reportArgumentType]
    # A Python number is correct, but a NumPy scalar raises TypeError.
    assert isinstance(numerix.sum(arr=3.0), np.float64)
    with pytest.raises(expected_exception=TypeError):
        assert_never(numerix.sum(arr=np.float64(3.0)))


def test_ufuncs_of_a_physical_field() -> None:
    # A scalar without a unit gives a NumPy scalar, not an array.
    growth = numerix.exp(PhysicalField(value=1.0, unit=""))
    assert_type(growth, "PhysicalField | NDArray[Any] | np.generic")
    assert isinstance(growth, np.float64)
    side = numerix.sqrt(PhysicalField(value=4.0, unit="m**2"))
    assert isinstance(side, PhysicalField)


def test_max_and_min_of_numerix_do_not_take_a_variable() -> None:
    # numerix.max is numpy.max. It gives out= to the max method of the
    # variable, which does not accept it. Use the method of the variable.
    mesh = Grid1D(nx=3, dx=1.0)
    c = CellVariable(mesh=mesh, value=[1.0, 2.0, 3.0])
    with pytest.raises(expected_exception=TypeError):
        numerix.max(a=c)
    assert float(c.max()) == 3.0


def test_communicator_norms() -> None:
    assert_type(serialComm.MaxAll(vec=[1.0, 2.0]), "NDArray[Any] | np.generic | float")
    assert isinstance(serialComm.MaxAll(vec=[1.0, 2.0]), float)
    assert isinstance(serialComm.Norm2(vec=np.array(object=[3.0, 4.0])), np.float64)
    assert float(serialComm.Norm2(vec=2.0)) == 2.0
    with pytest.raises(expected_exception=TypeError):
        serialComm.Norm2(vec=[3.0, 4.0])  # type: ignore[arg-type]  # pyright: ignore[reportArgumentType]
    with pytest.raises(expected_exception=TypeError):
        numerix.L2norm(arr=[3.0, 4.0])  # type: ignore[arg-type]  # pyright: ignore[reportArgumentType]
    target = np.zeros(shape=3)
    putAdd(vector=target, ids=np.array(object=[0, 2]), additionVector=[1.0, 2.0])
    assert list(target) == [1.0, 0.0, 2.0]
    with pytest.raises(expected_exception=AttributeError):
        putAdd(vector=target, ids=[0, 2], additionVector=[1.0, 2.0])  # type: ignore[arg-type]  # pyright: ignore[reportArgumentType]
