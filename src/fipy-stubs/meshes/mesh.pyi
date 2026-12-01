from typing import overload

from fipy._typing import FloatArray, IntArray, Numeric
from fipy.meshes.abstractMesh import AbstractMesh, _RNumeric
from fipy.meshes.representations.abstractRepresentation import _AbstractRepresentation
from fipy.meshes.topologies.abstractTopology import _AbstractTopology
from fipy.tools.comms.commWrapper import CommWrapper

__all__ = ["MeshAdditionError", "Mesh"]

class MeshAdditionError(Exception): ...

class Mesh(AbstractMesh):
    faceVertexIDs: IntArray
    def __init__(
        self,
        vertexCoords: Numeric,
        faceVertexIDs: Numeric,
        cellFaceIDs: Numeric,
        communicator: CommWrapper = ...,
        _RepresentationClass: type[_AbstractRepresentation] = ...,
        _TopologyClass: type[_AbstractTopology] = ...,
    ) -> None: ...
    # A mesh gives the two meshes in one mesh. A vector moves the mesh.
    @overload
    def __add__(self, other: AbstractMesh) -> Mesh: ...
    @overload
    def __add__(self, other: Numeric) -> Mesh: ...
    @overload
    def __radd__(self, other: AbstractMesh) -> Mesh: ...
    @overload
    def __radd__(self, other: _RNumeric) -> Mesh: ...
    def __sub__(self, other: Numeric) -> Mesh: ...
    def __mul__(self, factor: Numeric) -> Mesh: ...
    def __truediv__(self, other: float) -> Mesh: ...
    def __div__(self, other: float) -> Mesh: ...
    # Only a 3D Mesh accepts a factor on the left side.
    def __rmul__(self, factor: Numeric) -> Mesh: ...  # type: ignore[override]
