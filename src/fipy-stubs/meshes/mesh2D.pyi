from collections.abc import Callable

from fipy._typing import FloatArray, Numeric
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
    def __mul__(self, factor: Numeric) -> Mesh2D: ...
    # extrudeFunc moves the vertex coordinates of one layer to the next.
    def extrude(self, extrudeFunc: Callable[[FloatArray], Numeric] = ..., layers: int = 1) -> Mesh: ...
