from _typeshed import Incomplete
from fipy.meshes.builders.abstractGridBuilder import _AbstractGridBuilder
from fipy.tools import numerix as numerix, vector as vector
from fipy.tools.dimensions.physicalField import PhysicalField as PhysicalField

__docformat__: str

class _Grid3DBuilder(_AbstractGridBuilder):
    numberOfHorizontalRows: Incomplete
    numberOfVerticalColumns: Incomplete
    numberOfLayersDeep: Incomplete
    def buildGridData(self, *args, **kwargs) -> None: ...
    @staticmethod
    def createVertices(dx, dy, dz, nx, ny, nz, numVertices, numHorizRows, numVertCols): ...
    @staticmethod
    def createFaces(nx, ny, nz): ...
    @staticmethod
    def createCells(nx, ny, nz, numXYFaces, numXZFaces, numYZFaces): ...

class _NonuniformGrid3DBuilder(_Grid3DBuilder):
    NumPtsCalcClass: Incomplete
    def __init__(self) -> None: ...
    vertices: Incomplete
    numberOfXYFaces: Incomplete
    numberOfXZFaces: Incomplete
    numberOfYZFaces: Incomplete
    numberOfFaces: Incomplete
    cells: Incomplete
    def buildGridData(self, *args, **kwargs) -> None: ...

class _UniformGrid3DBuilder(_Grid3DBuilder):
    NumPtsCalcClass: Incomplete
    def __init__(self) -> None: ...
    origin: Incomplete
    numberOfXYFaces: Incomplete
    numberOfXZFaces: Incomplete
    numberOfYZFaces: Incomplete
    numberOfFaces: Incomplete
    def buildGridData(self, ds, ns, overlap, communicator, origin) -> None: ...
