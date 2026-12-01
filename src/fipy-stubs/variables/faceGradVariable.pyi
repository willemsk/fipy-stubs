from typing_extensions import TypeVar

from fipy._typing import AnyUnit, NoUnit
from fipy.tools import inline as inline, numerix as numerix
from fipy.variables.cellVariable import CellVariable
from fipy.variables.faceVariable import FaceVariable as FaceVariable

__all__: list[str] = []

__docformat__: str

_U_co = TypeVar("_U_co", bound=AnyUnit, default=NoUnit, covariant=True)

class _FaceGradVariable(FaceVariable[_U_co]):
    var: CellVariable[_U_co]
    def __init__(self, var: CellVariable[_U_co]) -> None: ...
