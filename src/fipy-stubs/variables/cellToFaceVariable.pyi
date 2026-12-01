from typing_extensions import TypeVar

from fipy._typing import AnyUnit, NoUnit
from fipy.boundaryConditions.constraint import Constraint
from fipy.tools import numerix as numerix
from fipy.variables.cellVariable import CellVariable
from fipy.variables.faceVariable import FaceVariable as FaceVariable

__all__: list[str] = []

_U_co = TypeVar("_U_co", bound=AnyUnit, default=NoUnit, covariant=True)

class _CellToFaceVariable(FaceVariable[_U_co]):
    var: CellVariable[_U_co]
    def __init__(self, var: CellVariable[_U_co]) -> None: ...
    def release(self, constraint: Constraint) -> None: ...
    @property
    def constraints(self) -> list[Constraint]: ...
    @property
    def constraintMask(self) -> FaceVariable[NoUnit]: ...
