from typing import overload

from typing_extensions import Self

from fipy._typing import Numeric
from fipy.meshes.abstractMesh import AbstractMesh, _RNumeric
from fipy.meshes.mesh2D import Mesh2D
from fipy.meshes.nonUniformGrid2D import NonUniformGrid2D
from fipy.tools.comms.commWrapper import CommWrapper

__all__ = ["PeriodicGrid2D", "PeriodicGrid2DLeftRight", "PeriodicGrid2DTopBottom"]

class _BasePeriodicGrid2D(NonUniformGrid2D):
    def __init__(
        self,
        dx: Numeric = 1.0,
        dy: Numeric = 1.0,
        nx: int | None = None,
        ny: int | None = None,
        overlap: int = 2,
        communicator: CommWrapper = ...,
        *args: object,
        **kwargs: object,
    ) -> None: ...
    # A vector moves the grid, and the grid keeps its class.
    @overload
    def __add__(self, other: AbstractMesh) -> Mesh2D: ...
    @overload
    def __add__(self, other: Numeric) -> Self: ...
    @overload
    def __radd__(self, other: AbstractMesh) -> Mesh2D: ...
    @overload
    def __radd__(self, other: _RNumeric) -> Self: ...
    def __sub__(self, other: Numeric) -> Self: ...

class PeriodicGrid2D(_BasePeriodicGrid2D): ...
class PeriodicGrid2DLeftRight(_BasePeriodicGrid2D): ...
class PeriodicGrid2DTopBottom(_BasePeriodicGrid2D): ...
