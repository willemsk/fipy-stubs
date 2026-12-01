from _typeshed import Incomplete
from fipy.meshes.abstractMesh import AbstractMesh

__all__ = ['MeshAdditionError', 'Mesh']

class MeshAdditionError(Exception): ...

class Mesh(AbstractMesh):
    vertexCoords: Incomplete
    faceVertexIDs: Incomplete
    cellFaceIDs: Incomplete
    dim: Incomplete
    numberOfFaces: Incomplete
    numberOfCells: Incomplete
    globalNumberOfCells: Incomplete
    globalNumberOfFaces: Incomplete
    faceCellIDs: Incomplete
    def __init__(self, vertexCoords, faceVertexIDs, cellFaceIDs, communicator=..., _RepresentationClass=..., _TopologyClass=...) -> None: ...
    def __mul__(self, factor): ...
    __rmul__ = __mul__
