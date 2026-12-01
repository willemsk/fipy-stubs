from fipy._typing import FloatArray, IntArray, Numeric
from fipy.meshes.builders.abstractGridBuilder import _AbstractGridBuilder
from fipy.tools import numerix as numerix
from fipy.tools.comms.commWrapper import CommWrapper

__docformat__: str

class _Grid1DBuilder(_AbstractGridBuilder):
    def buildGridData(self, *args: object, **kwargs: object) -> None: ...
    @staticmethod
    def createVertices(dx: Numeric, nx: int) -> FloatArray: ...
    @staticmethod
    def createFaces(numVertices: int) -> IntArray: ...
    @staticmethod
    def createCells(nx: int) -> IntArray: ...

class _NonuniformGrid1DBuilder(_Grid1DBuilder):
    def __init__(self) -> None: ...
    offsets: list[float]
    vertices: FloatArray
    faces: IntArray
    cells: IntArray
    def buildGridData(self, *args: object, **kwargs: object) -> None: ...

# FiPy gives this builder other parameters than its base class.
class _UniformGrid1DBuilder(_Grid1DBuilder):
    def __init__(self) -> None: ...
    origin: FloatArray
    def buildGridData(  # type: ignore[override]
        self, ns: tuple[int], ds: tuple[float], overlap: int, communicator: CommWrapper, origin: Numeric
    ) -> None: ...
