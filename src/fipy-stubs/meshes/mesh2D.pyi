from collections.abc import Callable

from typing import overload

from typing_extensions import Never

from fipy._typing import FloatArray, Numeric
from fipy.meshes.abstractMesh import AbstractMesh, _RNumeric
from fipy.meshes.mesh import Mesh
from fipy.meshes.representations.abstractRepresentation import _AbstractRepresentation
from fipy.meshes.topologies.abstractTopology import _AbstractTopology
from fipy.tools.comms.commWrapper import CommWrapper

__all__ = ["Mesh2D"]

class Mesh2D(Mesh):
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
    def __add__(self, other: AbstractMesh) -> Mesh2D: ...
    @overload
    def __add__(self, other: Numeric) -> Mesh2D: ...
    @overload
    def __radd__(self, other: AbstractMesh) -> Mesh2D: ...
    @overload
    def __radd__(self, other: _RNumeric) -> Mesh2D: ...
    def __sub__(self, other: Numeric) -> Mesh2D: ...
    def __mul__(self, factor: Numeric) -> Mesh2D: ...
    def __truediv__(self, other: float) -> Mesh2D: ...
    def __div__(self, other: float) -> Mesh2D: ...
    def __rmul__(self, factor: Numeric) -> Never: ...
    # extrudeFunc moves the vertex coordinates of one layer to the next.
    def extrude(self, extrudeFunc: Callable[[FloatArray], Numeric] = ..., layers: int = 1) -> Mesh: ...
