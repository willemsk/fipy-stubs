from fipy.meshes.mesh import Mesh

__all__ = ['Mesh1D']

class Mesh1D(Mesh):
    def __init__(self, vertexCoords, faceVertexIDs, cellFaceIDs, communicator=..., _RepresentationClass=..., _TopologyClass=...) -> None: ...
    def __mul__(self, factor): ...
