from fipy._typing import AnyUnit
from fipy.tools import inline as inline, numerix as numerix
from fipy.variables.cellVariable import CellVariable
from fipy.variables.faceGradVariable import _FaceGradVariable

__all__: list[str] = []

__docformat__: str

class _ModFaceGradVariable(_FaceGradVariable[AnyUnit]):
    modIn: str
    def __init__(self, var: CellVariable[AnyUnit], modIn: str) -> None: ...
