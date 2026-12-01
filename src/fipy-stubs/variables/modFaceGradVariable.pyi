from _typeshed import Incomplete
from fipy.tools import inline as inline, numerix as numerix
from fipy.variables.faceGradVariable import _FaceGradVariable

__docformat__: str

class _ModFaceGradVariable(_FaceGradVariable):
    modIn: Incomplete
    def __init__(self, var, modIn) -> None: ...
