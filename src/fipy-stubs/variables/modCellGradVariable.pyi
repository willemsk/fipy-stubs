from collections.abc import Callable

from fipy._typing import AnyArray, AnyUnit
from fipy.tools import inline as inline, numerix as numerix
from fipy.variables.cellVariable import CellVariable
from fipy.variables.gaussCellGradVariable import _GaussCellGradVariable

__all__: list[str] = []

__docformat__: str

class _ModCellGradVariable(_GaussCellGradVariable[AnyUnit]):
    modIn: str
    modPy: Callable[[AnyArray], AnyArray]
    def __init__(
        self, var: CellVariable[AnyUnit], modIn: str, modPy: Callable[[AnyArray], AnyArray]
    ) -> None: ...
