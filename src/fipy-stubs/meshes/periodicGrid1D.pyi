from fipy._typing import Numeric
from fipy.meshes.nonUniformGrid1D import NonUniformGrid1D
from fipy.variables.cellVariable import CellVariable

__all__ = ["PeriodicGrid1D"]

class PeriodicGrid1D(NonUniformGrid1D):
    def __init__(self, dx: Numeric = 1.0, nx: int | None = None, overlap: int = 2, *args: object, **kwargs: object) -> None: ...
    @property
    def cellCenters(self) -> CellVariable: ...
