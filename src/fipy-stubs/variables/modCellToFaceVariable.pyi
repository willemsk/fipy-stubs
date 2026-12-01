from fipy._typing import AnyUnit
from fipy.tools import inline as inline, numerix as numerix
from fipy.variables.arithmeticCellToFaceVariable import _ArithmeticCellToFaceVariable
from fipy.variables.cellVariable import CellVariable

__all__: list[str] = []

__docformat__: str

class _ModCellToFaceVariable(_ArithmeticCellToFaceVariable[AnyUnit]):
    modIn: str
    def __init__(self, var: CellVariable[AnyUnit], modIn: str) -> None: ...
