from fipy._typing import FloatArray, IntArray, Numeric
from fipy.meshes.builders.abstractGridBuilder import _AbstractGridBuilder
from fipy.tools import numerix as numerix, vector as vector
from fipy.tools.comms.commWrapper import CommWrapper
from fipy.tools.dimensions.physicalField import PhysicalField as PhysicalField

__all__: list[str] = []

__docformat__: str

class _Grid3DBuilder(_AbstractGridBuilder):
    numberOfHorizontalRows: int
    numberOfVerticalColumns: int
    numberOfLayersDeep: int
    numberOfXYFaces: int
    numberOfXZFaces: int
    numberOfYZFaces: int
    def buildGridData(self, *args: object, **kwargs: object) -> None: ...
    @staticmethod
    def createVertices(
        dx: Numeric,
        dy: Numeric,
        dz: Numeric,
        nx: int,
        ny: int,
        nz: int,
        numVertices: int,
        numHorizRows: int,
        numVertCols: int,
    ) -> FloatArray: ...
    @staticmethod
    def createFaces(nx: int, ny: int, nz: int) -> tuple[list[int], IntArray]: ...
    @staticmethod
    def createCells(nx: int, ny: int, nz: int, numXYFaces: int, numXZFaces: int, numYZFaces: int) -> IntArray: ...

class _NonuniformGrid3DBuilder(_Grid3DBuilder):
    def __init__(self) -> None: ...
    offsets: list[float]
    vertices: FloatArray
    faces: IntArray
    cells: IntArray
    def buildGridData(self, *args: object, **kwargs: object) -> None: ...

# FiPy gives this builder other parameters than its base class.
class _UniformGrid3DBuilder(_Grid3DBuilder):
    def __init__(self) -> None: ...
    origin: FloatArray
    def buildGridData(  # type: ignore[override]
        self,
        ds: tuple[float, float, float],
        ns: tuple[int, int, int],
        overlap: int,
        communicator: CommWrapper,
        origin: Numeric,
    ) -> None: ...
