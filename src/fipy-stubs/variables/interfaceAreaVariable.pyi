from _typeshed import Incomplete
from fipy.tools import numerix as numerix
from fipy.tools.numerix import MA as MA
from fipy.variables.cellVariable import CellVariable as CellVariable

__docformat__: str

class _InterfaceAreaVariable(CellVariable):
    distanceVar: Incomplete
    def __init__(self, distanceVar) -> None: ...
