from typing_extensions import TypeVar

from fipy._typing import AnyUnit, NoUnit
from fipy.meshes.abstractMesh import AbstractMesh
from fipy.tools import inline as inline, numerix as numerix
from fipy.variables.cellVariable import CellVariable as CellVariable
from fipy.variables.faceVariable import FaceVariable

__all__: list[str] = []

_U_co = TypeVar("_U_co", bound=AnyUnit, default=NoUnit, covariant=True)

class _AddOverFacesVariable(CellVariable[_U_co]):
    faceVariable: FaceVariable[_U_co]
    def __init__(self, faceVariable: FaceVariable[_U_co], mesh: AbstractMesh | None = None) -> None: ...
