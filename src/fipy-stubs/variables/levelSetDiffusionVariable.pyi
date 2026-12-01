from _typeshed import Incomplete
from fipy.tools import inline as inline, numerix as numerix
from fipy.variables.cellToFaceVariable import _CellToFaceVariable

__docformat__: str

class _LevelSetDiffusionVariable(_CellToFaceVariable):
    diffusionCoeff: Incomplete
    def __init__(self, distanceVariable=None, diffusionCoeff=None) -> None: ...
