from fipy.meshes.abstractMesh import AbstractMesh
from fipy.meshes.representations.abstractRepresentation import _AbstractRepresentation

__all__: list[str] = []

__docformat__: str

class _GridRepresentation(_AbstractRepresentation):
    def getstate(self) -> dict[str, object]: ...
    # FiPy makes setstate a static method that takes the mesh.
    @staticmethod
    def setstate(mesh: AbstractMesh, state: dict[str, object]) -> None: ...  # type: ignore[override]

class _Grid1DRepresentation(_GridRepresentation):
    def repr(self) -> str: ...

class _Grid2DRepresentation(_GridRepresentation):
    def repr(self) -> str: ...

class _Grid3DRepresentation(_GridRepresentation):
    def repr(self) -> str: ...
