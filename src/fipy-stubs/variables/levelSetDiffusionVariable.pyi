from fipy.tools import inline as inline, numerix as numerix
from fipy.variables.cellToFaceVariable import _CellToFaceVariable
from fipy.variables.distanceVariable import DistanceVariable

__all__: list[str] = []

__docformat__: str

class _LevelSetDiffusionVariable(_CellToFaceVariable):
    diffusionCoeff: float | None
    def __init__(self, distanceVariable: DistanceVariable | None = None, diffusionCoeff: float | None = None) -> None: ...
