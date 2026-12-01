from fipy.meshes.abstractMesh import AbstractMesh
from fipy.meshes.representations.abstractRepresentation import _AbstractRepresentation

__all__: list[str] = []

__docformat__: str

class _MeshRepresentation(_AbstractRepresentation):
    def getstate(self) -> dict[str, object]: ...
    # FiPy makes setstate a static method that takes the mesh.
    @staticmethod
    def setstate(mesh: AbstractMesh, state: dict[str, object]) -> None: ...  # type: ignore[override]
    def repr(self) -> str: ...
