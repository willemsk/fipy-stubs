from fipy._typing import FloatArray, Numeric
from fipy.meshes.mesh2D import Mesh2D
from fipy.meshes.representations.abstractRepresentation import _AbstractRepresentation
from fipy.meshes.topologies.abstractTopology import _AbstractTopology
from fipy.tools.comms.commWrapper import CommWrapper
from fipy.tools.dimensions.physicalField import PhysicalField

__all__ = ["NonUniformGrid2D"]

class NonUniformGrid2D(Mesh2D):
    # A scalar spacing gives a number. A list of spacings gives an array.
    dx: float | FloatArray
    dy: float | FloatArray
    nx: int
    ny: int
    Xoffset: float
    Yoffset: float
    overlap: dict[str, int]
    offset: tuple[int, int]
    numberOfVertices: int
    numberOfHorizontalFaces: int
    numberOfHorizontalRows: int
    numberOfVerticalColumns: int
    shape: tuple[int, ...]
    physicalShape: PhysicalField
    def __init__(
        self,
        dx: Numeric = 1.0,
        dy: Numeric = 1.0,
        nx: int | None = None,
        ny: int | None = None,
        overlap: int = 2,
        communicator: CommWrapper = ...,
        _RepresentationClass: type[_AbstractRepresentation] = ...,
        _TopologyClass: type[_AbstractTopology] = ...,
    ) -> None: ...
