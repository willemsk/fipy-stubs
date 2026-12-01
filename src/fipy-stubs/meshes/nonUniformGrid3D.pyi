from fipy._typing import FloatArray, Numeric
from fipy.meshes.mesh import Mesh
from fipy.meshes.representations.abstractRepresentation import _AbstractRepresentation
from fipy.meshes.topologies.abstractTopology import _AbstractTopology
from fipy.tools.comms.commWrapper import CommWrapper
from fipy.tools.dimensions.physicalField import PhysicalField

__all__ = ["NonUniformGrid3D"]

class NonUniformGrid3D(Mesh):
    # A scalar spacing gives a number. A list of spacings gives an array.
    dx: float | FloatArray
    dy: float | FloatArray
    dz: float | FloatArray
    nx: int
    ny: int
    nz: int
    Xoffset: float
    Yoffset: float
    Zoffset: float
    overlap: dict[str, int]
    offset: tuple[int, int, int]
    numberOfVertices: int
    numberOfXYFaces: int
    numberOfXZFaces: int
    numberOfYZFaces: int
    numberOfHorizontalRows: int
    numberOfVerticalColumns: int
    numberOfLayersDeep: int
    shape: tuple[int, ...]
    physicalShape: PhysicalField
    def __init__(
        self,
        dx: Numeric = 1.0,
        dy: Numeric = 1.0,
        dz: Numeric = 1.0,
        nx: int | None = None,
        ny: int | None = None,
        nz: int | None = None,
        overlap: int = 2,
        communicator: CommWrapper = ...,
        _RepresentationClass: type[_AbstractRepresentation] = ...,
        _TopologyClass: type[_AbstractTopology] = ...,
    ) -> None: ...
