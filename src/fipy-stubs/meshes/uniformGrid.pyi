from typing_extensions import Never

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
    # FiPy 4.0.3 raises AttributeError for these properties of a uniform grid.
    @property
    def cellToFaceDistanceVectors(self) -> Never: ...
    @property
    def cellDistanceVectors(self) -> Never: ...
