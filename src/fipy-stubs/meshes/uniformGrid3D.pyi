from typing import overload

from typing_extensions import Never, Self

from fipy._typing import FloatArray, IntArray, MaskedIntArray, Numeric
from fipy.meshes.abstractMesh import AbstractMesh, _RNumeric
from fipy.meshes.mesh import Mesh
from fipy.meshes.representations.abstractRepresentation import _AbstractRepresentation
from fipy.meshes.topologies.abstractTopology import _AbstractTopology
from fipy.meshes.uniformGrid import UniformGrid
from fipy.tools.comms.commWrapper import CommWrapper

__all__ = ["UniformGrid3D"]

class UniformGrid3D(UniformGrid):
    dx: float
    dy: float
    dz: float
    ny: int
    nz: int
    offset: tuple[int, int, int]
    numberOfXYFaces: int
    numberOfXZFaces: int
    numberOfYZFaces: int
    numberOfHorizontalRows: int
    numberOfVerticalColumns: int
    numberOfLayers: int
    def __init__(
        self,
        dx: float = 1.0,
        dy: float = 1.0,
        dz: float = 1.0,
        nx: int = 1,
        ny: int = 1,
        nz: int = 1,
        origin: Numeric = [[0], [0], [0]],
        overlap: int = 2,
        communicator: CommWrapper = ...,
        _RepresentationClass: type[_AbstractRepresentation] = ...,
        _TopologyClass: type[_AbstractTopology] = ...,
    ) -> None: ...
    # AbstractMesh declares these as attributes. Here FiPy computes them.
    # The normals of this grid are integers.
    @property
    def faceNormals(self) -> IntArray: ...  # type: ignore[override]
    # A mesh gives the two meshes in one mesh. A vector moves the mesh.
    @overload
    def __add__(self, other: AbstractMesh) -> Mesh: ...
    @overload
    def __add__(self, other: Numeric) -> Self: ...
    @overload
    def __radd__(self, other: AbstractMesh) -> Mesh: ...
    @overload
    def __radd__(self, other: _RNumeric) -> Self: ...
    def __sub__(self, other: Numeric) -> Self: ...
    def __mul__(self, factor: Numeric) -> UniformGrid3D: ...
    def __truediv__(self, other: float) -> UniformGrid3D: ...
    def __div__(self, other: float) -> UniformGrid3D: ...
    # FiPy 4.0.3 raises AttributeError.
    @property
    def scaledFaceToCellDistances(self) -> Never: ...
    @property
    def vertexCoords(self) -> FloatArray: ...  # type: ignore[override]
    # FiPy 4.0.3 raises AttributeError to read or set the scale, because
    # the grid has no _scale.
    @property
    def scale(self) -> Never: ...
    @scale.setter  # type: ignore[override]
    def scale(self, scaleLength: Never) -> None: ...
    @property
    def faceCellIDs(self) -> MaskedIntArray: ...  # type: ignore[override]
    @property
    def faceVertexIDs(self) -> IntArray: ...
