from _typeshed import Incomplete
from fipy.meshes.mesh2D import Mesh2D

__all__ = ['Tri2D']

class Tri2D(Mesh2D):
    args: Incomplete
    nx: Incomplete
    ny: Incomplete
    numberOfHorizontalFaces: Incomplete
    numberOfVerticalFaces: Incomplete
    numberOfEachDiagonalFaces: Incomplete
    dx: Incomplete
    dy: Incomplete
    numberOfCornerVertices: Incomplete
    numberOfCenterVertices: Incomplete
    numberOfTotalVertices: Incomplete
    offset: Incomplete
    scale: Incomplete
    def __init__(self, dx: float = 1.0, dy: float = 1.0, nx: int = 1, ny: int = 1, _RepresentationClass=..., _TopologyClass=...) -> None: ...
    @property
    def physicalShape(self): ...
    @property
    def shape(self): ...
