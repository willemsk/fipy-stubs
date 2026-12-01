from fipy._typing import FloatArray, IntArray, MaskedIntArray, Numeric
from fipy.meshes.representations.abstractRepresentation import _AbstractRepresentation
from fipy.meshes.topologies.abstractTopology import _AbstractTopology
from fipy.meshes.uniformGrid import UniformGrid
from fipy.tools.comms.commWrapper import CommWrapper

__all__ = ["UniformGrid2D"]

class UniformGrid2D(UniformGrid):
    dx: float
    dy: float
    ny: int
    offset: tuple[int, int]
    numberOfHorizontalFaces: int
    numberOfVerticalFaces: int
    numberOfHorizontalRows: int
    numberOfVerticalColumns: int
    def __init__(
        self,
        dx: float = 1.0,
        dy: float = 1.0,
        nx: int = 1,
        ny: int = 1,
        origin: Numeric = ((0,), (0,)),
        overlap: int = 2,
        communicator: CommWrapper = ...,
        _RepresentationClass: type[_AbstractRepresentation] = ...,
        _TopologyClass: type[_AbstractTopology] = ...,
    ) -> None: ...
    # AbstractMesh declares these as attributes. Here FiPy computes them.
    @property
    def faceNormals(self) -> FloatArray: ...  # type: ignore[override]
    def __mul__(self, factor: Numeric) -> UniformGrid2D: ...
    @property
    def vertexCoords(self) -> FloatArray: ...  # type: ignore[override]
    @property
    def faceCellIDs(self) -> MaskedIntArray: ...  # type: ignore[override]
    @property
    def faceVertexIDs(self) -> IntArray: ...
