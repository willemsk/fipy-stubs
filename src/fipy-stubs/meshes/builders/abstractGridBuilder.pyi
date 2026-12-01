from _typeshed import Incomplete
from fipy.tools import numerix as numerix
from fipy.tools.dimensions.physicalField import PhysicalField as PhysicalField

__docformat__: str

class _AbstractGridBuilder:
    NumPtsCalcClass: Incomplete
    dim: Incomplete
    ds: Incomplete
    ns: Incomplete
    scale: Incomplete
    globalNumberOfCells: Incomplete
    globalNumberOfFaces: Incomplete
    offset: Incomplete
    overlap: Incomplete
    spatialDict: Incomplete
    numberOfVertices: Incomplete
    numberOfCells: Incomplete
    occupiedNodes: Incomplete
    def buildGridData(self, ds, ns, overlap, communicator, cacheOccupiedNodes: bool = False) -> None: ...
    @property
    def gridData(self): ...
    @staticmethod
    def calcVertexCoordinates(d, n): ...
