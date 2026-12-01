from _typeshed import Incomplete
from fipy.tools import inline as inline, numerix as numerix
from fipy.variables.cellVariable import CellVariable as CellVariable

class _AddOverFacesVariable(CellVariable):
    faceVariable: Incomplete
    def __init__(self, faceVariable, mesh=None) -> None: ...
