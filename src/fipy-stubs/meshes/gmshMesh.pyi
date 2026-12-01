from typing import IO

from fipy._typing import FloatArray, IntArray, NoUnit
from fipy.meshes.abstractMesh import AbstractMesh
from fipy.meshes.mesh import Mesh
from fipy.meshes.mesh2D import Mesh2D
from fipy.meshes.topologies.meshTopology import _MeshTopology
from fipy.tools.comms.commWrapper import CommWrapper
from fipy.variables.cellVariable import CellVariable
from fipy.variables.faceVariable import FaceVariable
from fipy.variables.meshVariable import MeshVariable

__all__ = [
    "GmshException",
    "MeshExportError",
    "gmshVersion",
    "openMSHFile",
    "openPOSFile",
    "GmshFile",
    "MSHFile",
    "POSFile",
    "Gmsh2D",
    "Gmsh2DIn3DSpace",
    "Gmsh3D",
    "GmshGrid2D",
    "GmshGrid3D",
]

class GmshException(Exception): ...
class MeshExportError(GmshException): ...

# None if the gmsh program is not on the path.
def gmshVersion(communicator: CommWrapper = ...) -> str | None: ...

# name is a file name or the text of a Gmsh geometry. background is the
# text of a background field.
def openMSHFile(
    name: str,
    dimensions: int | None = None,
    coordDimensions: int | None = None,
    communicator: CommWrapper = ...,
    overlap: int = 1,
    mode: str = "r",
    background: str | None = None,
) -> MSHFile: ...
def openPOSFile(name: str, communicator: CommWrapper = ..., mode: str = "w") -> POSFile: ...

class GmshFile:
    filename: str
    communicator: CommWrapper
    mode: str
    fileIsTemporary: bool
    formatWritten: bool
    fileobj: IO[str]
    def __init__(self, filename: str, communicator: CommWrapper, mode: str, fileIsTemporary: bool = False) -> None: ...
    def write(self, obj: AbstractMesh | MeshVariable, time: float = 0.0, timeindex: int = 0) -> None: ...
    def close(self) -> None: ...
    def __del__(self) -> None: ...

class POSFile(GmshFile):
    def write(self, obj: AbstractMesh | MeshVariable, time: float = 0.0, timeindex: int = 0) -> None: ...

class MSHFile(GmshFile):
    dimensions: int | None
    coordDimensions: int | None
    gmshOutput: str
    mesh: AbstractMesh | None
    meshWritten: bool
    def __init__(
        self,
        filename: str,
        dimensions: int | None,
        coordDimensions: int | None = None,
        communicator: CommWrapper = ...,
        gmshOutput: str = "",
        mode: str = "r",
        fileIsTemporary: bool = False,
    ) -> None: ...
    nodesPath: str
    elemsPath: str
    namesPath: str | None
    numVertsPerFace: dict[int, int]
    numFacesPerCell: dict[int, int]
    # read sets the maps to arrays. makeMapVariables changes them to
    # variables on the mesh.
    physicalCellMap: IntArray | CellVariable
    geometricalCellMap: IntArray | CellVariable
    physicalFaceMap: IntArray | FaceVariable
    geometricalFaceMap: IntArray | FaceVariable
    physicalNames: dict[int, dict[str, int]]
    # The vertex coordinates, the faces of each vertex, the cells of each
    # face, the global IDs of the cells and of the ghost cells, and the
    # vertices of each cell.
    def read(self) -> tuple[FloatArray, IntArray, IntArray, list[int], list[int], IntArray]: ...
    def write(self, obj: AbstractMesh | MeshVariable, time: float = 0.0, timeindex: int = 0) -> None: ...
    def makeMapVariables(
        self, mesh: AbstractMesh
    ) -> tuple[
        CellVariable,
        CellVariable,
        dict[str, CellVariable[NoUnit]],
        FaceVariable,
        FaceVariable,
        dict[str, FaceVariable[NoUnit]],
    ]: ...

class _ElementData:
    nodes: list[list[int]]
    shapes: list[int]
    idmap: list[int]
    physicalEntities: list[int]
    geometricalEntities: list[int]
    def __init__(self) -> None: ...
    def add(self, currLine: list[int], elType: int, physicalEntity: int, geometricalEntity: int) -> None: ...

class _GmshTopology(_MeshTopology): ...

class Gmsh2D(Mesh2D):
    mshFile: MSHFile | None
    cellGlobalIDs: list[int]
    gCellGlobalIDs: list[int]
    physicalCellMap: CellVariable
    geometricalCellMap: CellVariable
    physicalCells: dict[str, CellVariable]
    physicalFaceMap: FaceVariable
    geometricalFaceMap: FaceVariable
    physicalFaces: dict[str, FaceVariable]
    # arg is a file name or the text of a Gmsh geometry.
    def __init__(
        self,
        arg: str,
        coordDimensions: int = 2,
        communicator: CommWrapper = ...,
        overlap: int = 1,
        background: str | None = None,
    ) -> None: ...

class Gmsh2DIn3DSpace(Gmsh2D):
    def __init__(
        self, arg: str, communicator: CommWrapper = ..., overlap: int = 1, background: str | None = None
    ) -> None: ...

class Gmsh3D(Mesh):
    mshFile: MSHFile | None
    cellGlobalIDs: list[int]
    gCellGlobalIDs: list[int]
    physicalCellMap: CellVariable
    geometricalCellMap: CellVariable
    physicalCells: dict[str, CellVariable]
    physicalFaceMap: FaceVariable
    geometricalFaceMap: FaceVariable
    physicalFaces: dict[str, FaceVariable]
    def __init__(
        self, arg: str, communicator: CommWrapper = ..., overlap: int = 1, background: str | None = None
    ) -> None: ...

class GmshGrid2D(Gmsh2D):
    dx: float
    dy: float
    nx: int
    ny: int
    def __init__(
        self,
        dx: float = 1.0,
        dy: float = 1.0,
        nx: int = 1,
        ny: int | None = None,
        coordDimensions: int = 2,
        communicator: CommWrapper = ...,
        overlap: int = 1,
    ) -> None: ...

class GmshGrid3D(Gmsh3D):
    dx: float
    dy: float
    dz: float
    nx: int
    ny: int
    nz: int
    def __init__(
        self,
        dx: float = 1.0,
        dy: float = 1.0,
        dz: float = 1.0,
        nx: int = 1,
        ny: int | None = None,
        nz: int | None = None,
        communicator: CommWrapper = ...,
        overlap: int = 1,
    ) -> None: ...
