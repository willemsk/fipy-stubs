from _typeshed import Incomplete
from fipy.variables.cellVariable import CellVariable

__all__ = ['HistogramVariable']

class HistogramVariable(CellVariable):
    distribution: Incomplete
    def __init__(self, distribution, dx: float = 1.0, nx=None, offset: float = 0.0) -> None: ...
