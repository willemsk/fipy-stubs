from fipy._typing import FloatArray, Numeric
from fipy.meshes.builders.grid1DBuilder import _Grid1DBuilder
from fipy.meshes.mesh1D import Mesh1D
from fipy.meshes.representations.abstractRepresentation import _AbstractRepresentation
from fipy.meshes.topologies.abstractTopology import _AbstractTopology
from fipy.tools.comms.commWrapper import CommWrapper
from fipy.tools.dimensions.physicalField import PhysicalField

__all__ = ["NonUniformGrid1D"]

class NonUniformGrid1D(Mesh1D):
    # A scalar spacing gives a number. A list of spacings gives an array.
    dx: float | FloatArray
    nx: int
    overlap: dict[str, int]
    numberOfVertices: int
    occupiedNodes: int
    offset: int
    shape: tuple[int, ...]
    physicalShape: PhysicalField
    def __init__(
        self,
        dx: float | Numeric = 1.0,
        nx: int | None = None,
        overlap: int = 2,
        communicator: CommWrapper = ...,
        _BuilderClass: type[_Grid1DBuilder] = ...,
        _RepresentationClass: type[_AbstractRepresentation] = ...,
        _TopologyClass: type[_AbstractTopology] = ...,
    ) -> None: ...
