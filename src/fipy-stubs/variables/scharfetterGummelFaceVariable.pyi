from _typeshed import Incomplete
from fipy.variables.cellToFaceVariable import _CellToFaceVariable

__all__ = ['ScharfetterGummelFaceVariable']

class ScharfetterGummelFaceVariable(_CellToFaceVariable):
    bcs: Incomplete
    def __init__(self, var, boundaryConditions=()) -> None: ...
