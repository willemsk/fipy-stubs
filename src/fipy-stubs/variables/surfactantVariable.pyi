from _typeshed import Incomplete
from fipy.variables.cellVariable import CellVariable

__all__ = ['SurfactantVariable']

class SurfactantVariable(CellVariable):
    distanceVar: Incomplete
    interfaceSurfactantVariable: Incomplete
    def __init__(self, value: float = 0.0, distanceVar=None, name: str = 'surfactant variable', hasOld: bool = False) -> None: ...
    @property
    def interfaceVar(self): ...
    def copy(self): ...

class _InterfaceSurfactantVariable(CellVariable):
    surfactantVar: Incomplete
    def __init__(self, surfactantVar) -> None: ...
