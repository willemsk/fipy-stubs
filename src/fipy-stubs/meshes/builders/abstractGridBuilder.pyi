from collections.abc import Sequence

from fipy._typing import FloatArray, Numeric
from fipy.meshes.builders.utilityClasses import _AbstractNumPts
from fipy.tools import numerix as numerix
from fipy.tools.comms.commWrapper import CommWrapper
from fipy.tools.dimensions.physicalField import PhysicalField as PhysicalField

__all__: list[str] = []

__docformat__: str

# The builders compute the data of a grid for the mesh classes.
class _AbstractGridBuilder:
    NumPtsCalcClass: type[_AbstractNumPts] | None
    dim: int
    ds: list[float | FloatArray | PhysicalField]
    ns: Sequence[int]
    scale: PhysicalField
    globalNumberOfCells: int
    globalNumberOfFaces: int
    offset: int | tuple[int, ...]
    overlap: dict[str, int]
    spatialDict: dict[str, int]
    numberOfVertices: int
    numberOfFaces: int
    numberOfCells: int
    occupiedNodes: int
    def buildGridData(
        self,
        ds: Sequence[Numeric],
        ns: Sequence[int | None],
        overlap: int,
        communicator: CommWrapper,
        cacheOccupiedNodes: bool = False,
    ) -> None: ...
    # The list holds values of different types, in the order that the mesh
    # classes unpack them.
    @property
    def gridData(self) -> list[object]: ...
    @staticmethod
    def calcVertexCoordinates(d: Numeric, n: int) -> FloatArray: ...
