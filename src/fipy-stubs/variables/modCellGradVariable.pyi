from _typeshed import Incomplete
from fipy.tools import inline as inline, numerix as numerix
from fipy.variables.gaussCellGradVariable import _GaussCellGradVariable

__docformat__: str

class _ModCellGradVariable(_GaussCellGradVariable):
    modIn: Incomplete
    modPy: Incomplete
    def __init__(self, var, modIn, modPy) -> None: ...
