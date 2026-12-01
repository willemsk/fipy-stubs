from typing_extensions import Self

from fipy._typing import FloatArray, IntArray, Numeric
from fipy.meshes.abstractMesh import AbstractMesh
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
    def __mul__(self, factor: Numeric) -> Mesh: ...
    def __rmul__(self, factor: Numeric) -> Mesh: ...
