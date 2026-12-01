from fipy.tools import numerix as numerix
from fipy.tools.numerix import MA as MA
from fipy.variables.cellVariable import CellVariable as CellVariable
from fipy.variables.distanceVariable import DistanceVariable

__all__: list[str] = []

__docformat__: str

class _InterfaceAreaVariable(CellVariable):
    distanceVar: DistanceVariable
    def __init__(self, distanceVar: DistanceVariable) -> None: ...
