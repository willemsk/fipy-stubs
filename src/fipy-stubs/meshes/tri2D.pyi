from fipy.meshes.mesh2D import Mesh2D
from fipy.meshes.representations.abstractRepresentation import _AbstractRepresentation
from fipy.meshes.topologies.abstractTopology import _AbstractTopology
from fipy.tools.dimensions.physicalField import PhysicalField

__all__ = ["Tri2D"]

class Tri2D(Mesh2D):
    nx: int
    ny: int
    numberOfHorizontalFaces: int
    numberOfVerticalFaces: int
    numberOfEachDiagonalFaces: int
    dx: float
    dy: float
    numberOfCornerVertices: int
    numberOfCenterVertices: int
    numberOfTotalVertices: int
    offset: tuple[int, int]
    def __init__(
        self,
        dx: float = 1.0,
        dy: float = 1.0,
        nx: int = 1,
        ny: int = 1,
        _RepresentationClass: type[_AbstractRepresentation] = ...,
        _TopologyClass: type[_AbstractTopology] = ...,
    ) -> None: ...
    @property
    def physicalShape(self) -> PhysicalField: ...
    @property
    def shape(self) -> tuple[int, int]: ...
