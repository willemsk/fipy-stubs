from _typeshed import Incomplete
from fipy.tools import inline as inline, numerix as numerix
from fipy.variables.faceVariable import FaceVariable as FaceVariable

__docformat__: str

class _FaceGradVariable(FaceVariable):
    var: Incomplete
    def __init__(self, var) -> None: ...
