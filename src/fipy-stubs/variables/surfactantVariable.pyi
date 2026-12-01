from fipy._typing import Numeric
from fipy.variables.cellVariable import CellVariable
from fipy.variables.distanceVariable import DistanceVariable

__all__ = ["SurfactantVariable"]

class SurfactantVariable(CellVariable):
    distanceVar: DistanceVariable
    interfaceSurfactantVariable: CellVariable | None
    # FiPy needs distanceVar, although its default is None.
    def __init__(
        self,
        value: Numeric = 0.0,
        distanceVar: DistanceVariable | None = None,
        name: str = "surfactant variable",
        hasOld: bool = False,
    ) -> None: ...
    @property
    def interfaceVar(self) -> CellVariable: ...
    def copy(self) -> SurfactantVariable: ...
