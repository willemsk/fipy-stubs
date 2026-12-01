
from fipy._typing import NoUnit, Numeric
from fipy.meshes.abstractMesh import AbstractMesh
from fipy.variables.cellVariable import CellVariable

__all__ = ["DistanceVariable"]

class DistanceVariable(CellVariable):
    # FiPy accepts a unit, but the level set solvers need plain numbers.
    def __init__(
        self,
        mesh: AbstractMesh,
        name: str = "",
        value: Numeric | CellVariable[NoUnit] = 0.0,
        unit: None = None,
        hasOld: int = 0,
    ) -> None: ...
    def extendVariable(self, extensionVariable: CellVariable, order: int = 2) -> None: ...
    def getLSMshape(self) -> tuple[tuple[float, ...], tuple[int, ...]]: ...
    def calcDistanceFunction(self, order: int = 2) -> None: ...
    @property
    def cellInterfaceAreas(self) -> CellVariable: ...
