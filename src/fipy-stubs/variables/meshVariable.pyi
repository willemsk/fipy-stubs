from typing import overload

from typing_extensions import Self, TypeVar

from fipy._typing import AnyArray, AnyUnit, NoUnit, Numeric, Operand, UnitLike
from fipy.boundaryConditions.constraint import Constraint
from fipy.meshes.abstractMesh import AbstractMesh
from fipy.tools import numerix as numerix
from fipy.tools.dimensions.physicalField import PhysicalField
from fipy.variables.variable import Variable as Variable

__docformat__: str

_U_co = TypeVar("_U_co", bound=AnyUnit, default=NoUnit, covariant=True)

# The value of a variable on a mesh. FiPy gives a NumPy array. A variable
# with a unit can also give a PhysicalField.
class _MeshValue:
    @overload
    def __get__(self, instance: None, owner: type[object] | None = None, /) -> Self: ...
    @overload
    def __get__(self, instance: MeshVariable[NoUnit], owner: type[object] | None = None, /) -> AnyArray: ...
    @overload
    def __get__(
        self, instance: MeshVariable[AnyUnit], owner: type[object] | None = None, /
    ) -> AnyArray | PhysicalField: ...
    def __set__(self, instance: MeshVariable[AnyUnit], value: Operand, /) -> None: ...

# The same value, but FiPy does not let you set it.
class _ReadOnlyMeshValue:
    @overload
    def __get__(self, instance: None, owner: type[object] | None = None, /) -> Self: ...
    @overload
    def __get__(self, instance: MeshVariable[NoUnit], owner: type[object] | None = None, /) -> AnyArray: ...
    @overload
    def __get__(
        self, instance: MeshVariable[AnyUnit], owner: type[object] | None = None, /
    ) -> AnyArray | PhysicalField: ...

class MeshVariable(Variable[_U_co]):
    mesh: AbstractMesh
    elementshape: tuple[int, ...]
    @overload
    def __init__(
        self: MeshVariable[NoUnit],
        mesh: AbstractMesh,
        name: str = "",
        value: Numeric | Variable[NoUnit] = 0.0,
        rank: int | None = None,
        elementshape: tuple[int, ...] | None = None,
        unit: None = None,
        cached: int = 1,
    ) -> None: ...
    @overload
    def __init__(
        self: MeshVariable[AnyUnit],
        mesh: AbstractMesh,
        name: str = "",
        value: Operand = 0.0,
        rank: int | None = None,
        elementshape: tuple[int, ...] | None = None,
        unit: UnitLike = None,
        cached: int = 1,
    ) -> None: ...
    value: _MeshValue
    @property
    def numericValue(self) -> AnyArray: ...
    @property
    def constraintMask(self) -> MeshVariable[NoUnit]: ...
    def constrain(self, value: Operand | Constraint, where: Numeric | Variable[AnyUnit] | None = None) -> None: ...
    @property
    def shape(self) -> tuple[int, ...]: ...
    # FiPy removes the axis parameter of Variable.dot.
    def dot(  # type: ignore[override]
        self,
        other: Operand,
        opShape: tuple[int, ...] | None = None,
        operatorClass: type[Variable[AnyUnit]] | None = None,
    ) -> MeshVariable[AnyUnit]: ...
    def rdot(
        self,
        other: Operand,
        opShape: tuple[int, ...] | None = None,
        operatorClass: type[Variable[AnyUnit]] | None = None,
    ) -> MeshVariable[AnyUnit]: ...
    def max(self, axis: int | None = None) -> Variable[_U_co]: ...
    def min(self, axis: int | None = None) -> Variable[_U_co]: ...
    def all(self, axis: int | None = None) -> Variable[NoUnit]: ...
    def any(self, axis: int | None = None) -> Variable[NoUnit]: ...
    def sum(self, axis: int | None = None) -> Variable[_U_co]: ...
    def allclose(self, other: Operand, rtol: float = 1e-05, atol: float = 1e-08) -> Variable[NoUnit]: ...
    def allequal(self, other: Operand) -> Variable[NoUnit]: ...
    def std(self, axis: int | None = None, **kwargs: object) -> Variable[_U_co]: ...
    @property
    def rank(self) -> int: ...
    def setValue(
        self, value: Operand, unit: UnitLike = None, where: Numeric | Variable[AnyUnit] | None = None
    ) -> None: ...
