from typing import overload

from typing_extensions import Self

from fipy._typing import Numeric
from fipy.meshes.abstractMesh import AbstractMesh, _RNumeric
from fipy.meshes.mesh import Mesh
from fipy.meshes.nonUniformGrid3D import NonUniformGrid3D
from fipy.tools.comms.commWrapper import CommWrapper

__all__ = ['PeriodicGrid3D', 'PeriodicGrid3DLeftRight', 'PeriodicGrid3DTopBottom', 'PeriodicGrid3DFrontBack', 'PeriodicGrid3DLeftRightTopBottom', 'PeriodicGrid3DLeftRightFrontBack', 'PeriodicGrid3DTopBottomFrontBack']

class _BasePeriodicGrid3D(NonUniformGrid3D):
    def __init__(
        self,
        dx: Numeric = 1.0,
        dy: Numeric = 1.0,
        dz: Numeric = 1.0,
        nx: int | None = None,
        ny: int | None = None,
        nz: int | None = None,
        overlap: int = 2,
        communicator: CommWrapper = ...,
        *args: object,
        **kwargs: object,
    ) -> None: ...
    # A vector moves the grid, and the grid keeps its class.
    @overload
    def __add__(self, other: AbstractMesh) -> Mesh: ...
    @overload
    def __add__(self, other: Numeric) -> Self: ...
    @overload
    def __radd__(self, other: AbstractMesh) -> Mesh: ...
    @overload
    def __radd__(self, other: _RNumeric) -> Self: ...
    def __sub__(self, other: Numeric) -> Self: ...

class PeriodicGrid3D(_BasePeriodicGrid3D): ...
class PeriodicGrid3DLeftRight(_BasePeriodicGrid3D): ...
class PeriodicGrid3DLeftRightTopBottom(_BasePeriodicGrid3D): ...
class PeriodicGrid3DLeftRightFrontBack(_BasePeriodicGrid3D): ...
class PeriodicGrid3DTopBottom(_BasePeriodicGrid3D): ...
class PeriodicGrid3DTopBottomFrontBack(_BasePeriodicGrid3D): ...
class PeriodicGrid3DFrontBack(_BasePeriodicGrid3D): ...
