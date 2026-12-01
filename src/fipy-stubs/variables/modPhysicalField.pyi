from typing import overload

from typing_extensions import Self

from fipy._typing import AnyArray, AnyUnit, Numeric
from fipy.tools import numerix as numerix
from fipy.tools.dimensions.physicalField import PhysicalField as PhysicalField
from fipy.variables.cellVariable import CellVariable
from fipy.variables.faceVariable import FaceVariable
from fipy.variables.variable import Variable

__all__: list[str] = []

__docformat__: str

class _ModPhysicalField(PhysicalField):
    @staticmethod
    def mod(argument: Numeric) -> AnyArray: ...
    @overload
    def __sub__(self, other: CellVariable[AnyUnit]) -> CellVariable[AnyUnit]: ...
    @overload
    def __sub__(self, other: FaceVariable[AnyUnit]) -> FaceVariable[AnyUnit]: ...
    @overload
    def __sub__(self, other: Variable[AnyUnit]) -> Variable[AnyUnit]: ...
    @overload
    def __sub__(self, other: Numeric | str | PhysicalField) -> Self: ...
    @overload
    def __rsub__(self, other: CellVariable[AnyUnit]) -> CellVariable[AnyUnit]: ...
    @overload
    def __rsub__(self, other: FaceVariable[AnyUnit]) -> FaceVariable[AnyUnit]: ...
    @overload
    def __rsub__(self, other: Variable[AnyUnit]) -> Variable[AnyUnit]: ...
    @overload
    def __rsub__(self, other: Numeric | str | PhysicalField) -> Self: ...
    def ravel(self) -> AnyArray: ...
