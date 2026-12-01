from typing import overload

from typing_extensions import Never, Self

from fipy._typing import FloatArray, MaskedIntArray, Numeric
from fipy.meshes.abstractMesh import AbstractMesh, _RNumeric
from fipy.meshes.mesh1D import Mesh1D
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
    # A mesh gives the two meshes in one mesh. A vector moves the mesh.
    @overload
    def __add__(self, other: AbstractMesh) -> Mesh1D: ...
    @overload
    def __add__(self, other: Numeric) -> Self: ...
    @overload
    def __radd__(self, other: AbstractMesh) -> Mesh1D: ...
    @overload
    def __radd__(self, other: _RNumeric) -> Self: ...
    def __sub__(self, other: Numeric) -> Self: ...
    def __mul__(self, factor: Numeric) -> UniformGrid1D: ...
    def __truediv__(self, other: float) -> UniformGrid1D: ...
    def __div__(self, other: float) -> UniformGrid1D: ...
    # FiPy 4.0.3 raises AttributeError.
    @property
    def scaledFaceToCellDistances(self) -> Never: ...
    @property
    def vertexCoords(self) -> FloatArray: ...  # type: ignore[override]
    @property
    def faceCellIDs(self) -> MaskedIntArray: ...  # type: ignore[override]
