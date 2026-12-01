from fipy._typing import FloatArray
from fipy.meshes.abstractMesh import AbstractMesh
from fipy.tools.dimensions.physicalField import PhysicalField

__all__ = ["UniformGrid"]

class UniformGrid(AbstractMesh):
    # The grid subclasses set these attributes.
    nx: int
    origin: FloatArray
    overlap: dict[str, int]
    numberOfVertices: int
    shape: tuple[int, ...]
    physicalShape: PhysicalField
