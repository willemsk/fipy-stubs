from fipy._typing import FloatArray, IntArray, Numeric
from fipy.meshes.builders.abstractGridBuilder import _AbstractGridBuilder
from fipy.solvers import INDEX_TYPE as INDEX_TYPE
from fipy.tools import inline as inline, numerix as numerix, vector as vector
from fipy.tools.comms.commWrapper import CommWrapper

__all__: list[str] = []

__docformat__: str

class _Grid2DBuilder(_AbstractGridBuilder):
    numberOfVerticalColumns: int
    numberOfHorizontalRows: int
    numberOfHorizontalFaces: int
    def buildGridData(self, *args: object, **kwargs: object) -> None: ...
    @staticmethod
    def createVertices(nx: int, ny: int, dx: Numeric, dy: Numeric, numVerts: int, numVertCols: int) -> FloatArray: ...
    @staticmethod
    def createFaces(nx: int, numVerts: int, numVertCols: int) -> tuple[IntArray, int]: ...
    @staticmethod
    def createCells(nx: int, ny: int, numFaces: int, numHorizFaces: int, numVertCols: int) -> IntArray: ...

class _NonuniformGrid2DBuilder(_Grid2DBuilder):
    def __init__(self) -> None: ...
    offsets: list[float]
    vertices: FloatArray
    faces: IntArray
    cells: IntArray
    def buildGridData(self, *args: object, **kwargs: object) -> None: ...

# FiPy gives this builder other parameters than its base class.
class _UniformGrid2DBuilder(_Grid2DBuilder):
    def __init__(self) -> None: ...
    origin: FloatArray
    numberOfVerticalFaces: int
    def buildGridData(  # type: ignore[override]
        self, ds: tuple[float, float], ns: tuple[int, int], overlap: int, communicator: CommWrapper, origin: Numeric
    ) -> None: ...
