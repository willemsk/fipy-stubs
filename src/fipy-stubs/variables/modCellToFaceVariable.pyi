from _typeshed import Incomplete
from fipy.tools import inline as inline, numerix as numerix
from fipy.variables.arithmeticCellToFaceVariable import _ArithmeticCellToFaceVariable

__docformat__: str

class _ModCellToFaceVariable(_ArithmeticCellToFaceVariable):
    modIn: Incomplete
    def __init__(self, var, modIn) -> None: ...
