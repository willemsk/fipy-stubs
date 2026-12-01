from typing_extensions import TypeVar

from fipy._typing import AnyUnit, NoUnit
from fipy.tools import inline as inline, numerix as numerix
from fipy.variables.cellToFaceVariable import _CellToFaceVariable

__all__: list[str] = []

__docformat__: str

_U_co = TypeVar("_U_co", bound=AnyUnit, default=NoUnit, covariant=True)

class _HarmonicCellToFaceVariable(_CellToFaceVariable[_U_co]): ...
