from typing import overload

from typing_extensions import Self

from fipy._typing import FloatArray, Numeric
from fipy.meshes.abstractMesh import AbstractMesh, _RNumeric
from fipy.meshes.mesh2D import Mesh2D
from fipy.meshes.nonUniformGrid2D import NonUniformGrid2D
from fipy.tools.comms.commWrapper import CommWrapper

__all__ = ["CylindricalNonUniformGrid2D"]

class CylindricalNonUniformGrid2D(NonUniformGrid2D):
    origin: FloatArray
    def __init__(
        self,
        dx: Numeric = 1.0,
        dy: Numeric = 1.0,
        nx: int | None = None,
        ny: int | None = None,
        origin: Numeric = ((0.0,), (0.0,)),
        overlap: int = 2,
        communicator: CommWrapper = ...,
        *args: object,
        **kwargs: object,
    ) -> None: ...
    # A mesh gives the two meshes in one mesh. A vector moves the mesh.
    @overload
    def __add__(self, other: AbstractMesh) -> Mesh2D: ...
    @overload
    def __add__(self, other: Numeric) -> Self: ...
    @overload
    def __radd__(self, other: AbstractMesh) -> Mesh2D: ...
    @overload
    def __radd__(self, other: _RNumeric) -> Self: ...
    def __sub__(self, other: Numeric) -> Self: ...
    def __mul__(self, factor: Numeric) -> CylindricalNonUniformGrid2D: ...
    def __truediv__(self, other: float) -> CylindricalNonUniformGrid2D: ...
    def __div__(self, other: float) -> CylindricalNonUniformGrid2D: ...
