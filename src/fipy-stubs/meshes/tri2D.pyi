from typing_extensions import Never

from fipy.meshes.mesh2D import Mesh2D
from fipy.meshes.representations.abstractRepresentation import _AbstractRepresentation
from fipy.meshes.topologies.abstractTopology import _AbstractTopology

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
    # FiPy 4.0.3 raises TypeError, because it multiplies a float by a dict.
    @property
    def physicalShape(self) -> Never: ...
    @property
    def shape(self) -> tuple[int, int]: ...
