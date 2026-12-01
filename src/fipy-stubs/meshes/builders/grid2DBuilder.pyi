from _typeshed import Incomplete
from fipy.meshes.builders.abstractGridBuilder import _AbstractGridBuilder
from fipy.solvers import INDEX_TYPE as INDEX_TYPE
from fipy.tools import inline as inline, numerix as numerix, vector as vector

__docformat__: str

class _Grid2DBuilder(_AbstractGridBuilder):
    numberOfVerticalColumns: Incomplete
    numberOfHorizontalRows: Incomplete
    def buildGridData(self, *args, **kwargs) -> None: ...
    @staticmethod
    def createVertices(nx, ny, dx, dy, numVerts, numVertCols): ...
    @staticmethod
    def createFaces(nx, numVerts, numVertCols): ...
    @staticmethod
    def createCells(nx, ny, numFaces, numHorizFaces, numVertCols): ...
    @staticmethod
    def createCells(nx, ny, numFaces, numHorizFaces, numVertCols): ...

class _NonuniformGrid2DBuilder(_Grid2DBuilder):
    NumPtsCalcClass: Incomplete
    def __init__(self) -> None: ...
    vertices: Incomplete
    numberOfFaces: Incomplete
    cells: Incomplete
    def buildGridData(self, *args, **kwargs) -> None: ...

class _UniformGrid2DBuilder(_Grid2DBuilder):
    NumPtsCalcClass: Incomplete
    def __init__(self) -> None: ...
    origin: Incomplete
    numberOfHorizontalFaces: Incomplete
    numberOfVerticalFaces: Incomplete
    numberOfFaces: Incomplete
    def buildGridData(self, ds, ns, overlap, communicator, origin) -> None: ...
