from fipy._typing import FloatArray, MaskedIntArray, Numeric
from fipy.meshes.representations.abstractRepresentation import _AbstractRepresentation
from fipy.meshes.topologies.abstractTopology import _AbstractTopology
from fipy.meshes.uniformGrid import UniformGrid
from fipy.tools.comms.commWrapper import CommWrapper
from fipy.variables.faceVariable import FaceVariable

__all__ = ["UniformGrid1D"]

class UniformGrid1D(UniformGrid):
    dx: float
    occupiedNodes: int
    offset: int
    def __init__(
        self,
        dx: float = 1.0,
        nx: int = 1,
        origin: Numeric = (0,),
        overlap: int = 2,
        communicator: CommWrapper = ...,
        _RepresentationClass: type[_AbstractRepresentation] = ...,
        _TopologyClass: type[_AbstractTopology] = ...,
    ) -> None: ...
    @property
    def exteriorFaces(self) -> FaceVariable: ...
    @exteriorFaces.setter
    def exteriorFaces(self, newExtFaces: FaceVariable) -> None: ...
    # AbstractMesh declares these as attributes. Here FiPy computes them.
    @property
    def faceNormals(self) -> FloatArray: ...  # type: ignore[override]
    def __mul__(self, factor: Numeric) -> UniformGrid1D: ...
    @property
    def vertexCoords(self) -> FloatArray: ...  # type: ignore[override]
    @property
    def faceCellIDs(self) -> MaskedIntArray: ...  # type: ignore[override]
