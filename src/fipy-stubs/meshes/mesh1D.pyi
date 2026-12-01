from typing import overload

from typing_extensions import Never

from fipy._typing import Numeric
from fipy.meshes.abstractMesh import AbstractMesh, _RNumeric
from fipy.meshes.mesh import Mesh
from fipy.meshes.representations.abstractRepresentation import _AbstractRepresentation
from fipy.meshes.topologies.abstractTopology import _AbstractTopology
from fipy.tools.comms.commWrapper import CommWrapper

__all__ = ["Mesh1D"]

class Mesh1D(Mesh):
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
    def __add__(self, other: AbstractMesh) -> Mesh1D: ...
    @overload
    def __add__(self, other: Numeric) -> Mesh1D: ...
    @overload
    def __radd__(self, other: AbstractMesh) -> Mesh1D: ...
    @overload
    def __radd__(self, other: _RNumeric) -> Mesh1D: ...
    def __sub__(self, other: Numeric) -> Mesh1D: ...
    def __mul__(self, factor: Numeric) -> Mesh1D: ...
    def __truediv__(self, other: float) -> Mesh1D: ...
    def __div__(self, other: float) -> Mesh1D: ...
    def __rmul__(self, factor: Numeric) -> Never: ...
