from fipy._typing import Numeric
from fipy.variables.cellVariable import CellVariable
from fipy.variables.variable import Variable

__all__ = ["HistogramVariable"]

class HistogramVariable(CellVariable):
    distribution: Variable
    def __init__(
        self, distribution: Numeric | Variable, dx: float = 1.0, nx: int | None = None, offset: float = 0.0
    ) -> None: ...
