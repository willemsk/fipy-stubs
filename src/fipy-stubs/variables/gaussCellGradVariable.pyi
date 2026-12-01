from _typeshed import Incomplete
from fipy.tools import inline as inline, numerix as numerix
from fipy.variables.cellVariable import CellVariable as CellVariable

__docformat__: str

class _GaussCellGradVariable(CellVariable):
    var: Incomplete
    faceGradientContributions: Incomplete
    def __init__(self, var, name: str = '') -> None: ...
