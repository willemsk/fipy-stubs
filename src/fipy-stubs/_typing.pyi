# Type aliases for the stubs of FiPy.
#
# This module is only in the stubs. FiPy has no module with this name, so
# import it only for type checks:
#
#     from typing import TYPE_CHECKING
#     if TYPE_CHECKING:
#         from fipy._typing import AnyUnit

from collections.abc import Sequence
from typing import Any, TypeAlias, final

import numpy as np
from numpy.typing import NDArray

from fipy.tools.dimensions.physicalField import PhysicalField, PhysicalUnit
from fipy.variables.variable import Variable

__all__ = [
    "AnyArray",
    "AnyUnit",
    "ArrayOrScalar",
    "BoolArray",
    "FloatArray",
    "IntArray",
    "MaskedFloatArray",
    "MaskedIntArray",
    "NoUnit",
    "Numeric",
    "Operand",
    "Scalar",
    "UnitLike",
]

# Markers for the unit of a variable. A variable that has no unit has a
# NumPy array as value. A variable with a unit can have a PhysicalField as
# value. ``CellVariable`` alone means ``CellVariable[NoUnit]``.
class AnyUnit:
    """The value of the variable can have a unit."""

@final
class NoUnit(AnyUnit):
    """The value of the variable has no unit."""

# FiPy does not fix the dtype of these arrays. The dtype follows the values
# that the user gives, so the scalar type is Any.
AnyArray: TypeAlias = NDArray[Any]
ArrayOrScalar: TypeAlias = NDArray[Any] | np.generic

# FiPy makes these arrays, so their dtype is known. FiPy uses 64-bit
# integers on 64-bit platforms.
FloatArray: TypeAlias = NDArray[np.float64]
IntArray: TypeAlias = NDArray[np.int64]
BoolArray: TypeAlias = NDArray[np.bool_]
MaskedIntArray: TypeAlias = np.ma.MaskedArray[tuple[int, ...], np.dtype[np.int64]]
MaskedFloatArray: TypeAlias = np.ma.MaskedArray[tuple[int, ...], np.dtype[np.float64]]

# A number or an array of numbers without a unit.
Scalar: TypeAlias = complex | np.number | np.bool_
Numeric: TypeAlias = (
    Scalar
    | AnyArray
    | Sequence[Scalar]
    | Sequence[Sequence[Scalar]]
    | Sequence[Sequence[Sequence[Scalar]]]
    | Sequence[AnyArray]
)

# A unit: a name such as "m/s", a PhysicalUnit, or None for no unit.
UnitLike: TypeAlias = str | PhysicalUnit | None

# All the things that FiPy can combine with a variable. A string such as
# "2 m" is a quantity with a unit.
Operand: TypeAlias = Numeric | str | PhysicalField | Variable[AnyUnit]
