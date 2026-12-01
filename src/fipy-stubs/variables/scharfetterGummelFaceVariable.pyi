from collections.abc import Sequence

from fipy.boundaryConditions.boundaryCondition import BoundaryCondition
from fipy.variables.cellToFaceVariable import _CellToFaceVariable
from fipy.variables.cellVariable import CellVariable

__all__ = ["ScharfetterGummelFaceVariable"]

class ScharfetterGummelFaceVariable(_CellToFaceVariable):
    bcs: Sequence[BoundaryCondition]
    def __init__(self, var: CellVariable, boundaryConditions: Sequence[BoundaryCondition] = ()) -> None: ...
