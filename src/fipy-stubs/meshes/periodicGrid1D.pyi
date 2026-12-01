from typing import overload

from typing_extensions import Self

from fipy._typing import Numeric
from fipy.meshes.abstractMesh import AbstractMesh, _RNumeric
from fipy.meshes.mesh1D import Mesh1D
from fipy.meshes.nonUniformGrid1D import NonUniformGrid1D
from fipy.variables.cellVariable import CellVariable

__all__ = ["PeriodicGrid1D"]

class PeriodicGrid1D(NonUniformGrid1D):
    def __init__(self, dx: Numeric = 1.0, nx: int | None = None, overlap: int = 2, *args: object, **kwargs: object) -> None: ...
    @property
    def cellCenters(self) -> CellVariable: ...
    # A vector moves the grid, and the grid keeps its class.
    @overload
    def __add__(self, other: AbstractMesh) -> Mesh1D: ...
    @overload
    def __add__(self, other: Numeric) -> Self: ...
    @overload
    def __radd__(self, other: AbstractMesh) -> Mesh1D: ...
    @overload
    def __radd__(self, other: _RNumeric) -> Self: ...
    def __sub__(self, other: Numeric) -> Self: ...
