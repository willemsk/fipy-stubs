from _typeshed import Incomplete
from fipy.meshes.builders.abstractGridBuilder import _AbstractGridBuilder
from fipy.tools import numerix as numerix

__docformat__: str

class _Grid1DBuilder(_AbstractGridBuilder):
    def buildGridData(self, *args, **kwargs) -> None: ...
    @staticmethod
    def createVertices(dx, nx): ...
    @staticmethod
    def createFaces(numVertices): ...
    @staticmethod
    def createCells(nx): ...

class _NonuniformGrid1DBuilder(_Grid1DBuilder):
    NumPtsCalcClass: Incomplete
    def __init__(self) -> None: ...
    vertices: Incomplete
    faces: Incomplete
    numberOfFaces: Incomplete
    cells: Incomplete
    def buildGridData(self, *args, **kwargs) -> None: ...

class _UniformGrid1DBuilder(_Grid1DBuilder):
    NumPtsCalcClass: Incomplete
    def __init__(self) -> None: ...
    origin: Incomplete
    numberOfFaces: int
    numberOfCells: Incomplete
    def buildGridData(self, ns, ds, overlap, communicator, origin) -> None: ...
