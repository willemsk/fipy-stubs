from _typeshed import Incomplete
from fipy.meshes.mesh import Mesh
from fipy.meshes.mesh2D import Mesh2D
from fipy.meshes.topologies.meshTopology import _MeshTopology

__all__ = ['GmshException', 'MeshExportError', 'gmshVersion', 'openMSHFile', 'openPOSFile', 'GmshFile', 'MSHFile', 'POSFile', 'Gmsh2D', 'Gmsh2DIn3DSpace', 'Gmsh3D', 'GmshGrid2D', 'GmshGrid3D']

class GmshException(Exception): ...
class MeshExportError(GmshException): ...

def gmshVersion(communicator=...): ...
def openMSHFile(name, dimensions=None, coordDimensions=None, communicator=..., overlap: int = 1, mode: str = 'r', background=None): ...
def openPOSFile(name, communicator=..., mode: str = 'w'): ...

class GmshFile:
    filename: Incomplete
    communicator: Incomplete
    mode: Incomplete
    fileIsTemporary: Incomplete
    formatWritten: bool
    fileobj: Incomplete
    def __init__(self, filename, communicator, mode, fileIsTemporary: bool = False) -> None: ...
    def write(self, obj, time: float = 0.0, timeindex: int = 0) -> None: ...
    def close(self) -> None: ...
    def __del__(self) -> None: ...

class POSFile(GmshFile):
    formatWritten: bool
    def write(self, obj, time: float = 0.0, timeindex: int = 0) -> None: ...

class MSHFile(GmshFile):
    dimensions: Incomplete
    coordDimensions: Incomplete
    gmshOutput: Incomplete
    mesh: Incomplete
    meshWritten: bool
    def __init__(self, filename, dimensions, coordDimensions=None, communicator=..., gmshOutput: str = '', mode: str = 'r', fileIsTemporary: bool = False) -> None: ...
    nodesPath: Incomplete
    elemsPath: Incomplete
    namesPath: Incomplete
    numVertsPerFace: Incomplete
    numFacesPerCell: Incomplete
    physicalCellMap: Incomplete
    geometricalCellMap: Incomplete
    physicalFaceMap: Incomplete
    geometricalFaceMap: Incomplete
    physicalNames: Incomplete
    def read(self): ...
    formatWritten: bool
    def write(self, obj, time: float = 0.0, timeindex: int = 0) -> None: ...
    def makeMapVariables(self, mesh): ...

class _ElementData:
    nodes: Incomplete
    shapes: Incomplete
    idmap: Incomplete
    physicalEntities: Incomplete
    geometricalEntities: Incomplete
    def __init__(self) -> None: ...
    def add(self, currLine, elType, physicalEntity, geometricalEntity) -> None: ...

class _GmshTopology(_MeshTopology): ...

class Gmsh2D(Mesh2D):
    mshFile: Incomplete
    globalNumberOfCells: Incomplete
    def __init__(self, arg, coordDimensions: int = 2, communicator=..., overlap: int = 1, background=None) -> None: ...

class Gmsh2DIn3DSpace(Gmsh2D):
    def __init__(self, arg, communicator=..., overlap: int = 1, background=None) -> None: ...

class Gmsh3D(Mesh):
    mshFile: Incomplete
    globalNumberOfCells: Incomplete
    def __init__(self, arg, communicator=..., overlap: int = 1, background=None) -> None: ...

class GmshGrid2D(Gmsh2D):
    dx: Incomplete
    dy: Incomplete
    nx: Incomplete
    ny: Incomplete
    def __init__(self, dx: float = 1.0, dy: float = 1.0, nx: int = 1, ny=None, coordDimensions: int = 2, communicator=..., overlap: int = 1) -> None: ...

class GmshGrid3D(Gmsh3D):
    dx: Incomplete
    dy: Incomplete
    dz: Incomplete
    nx: Incomplete
    ny: Incomplete
    nz: Incomplete
    def __init__(self, dx: float = 1.0, dy: float = 1.0, dz: float = 1.0, nx: int = 1, ny=None, nz=None, communicator=..., overlap: int = 1) -> None: ...
