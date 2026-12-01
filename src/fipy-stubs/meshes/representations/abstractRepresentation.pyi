from fipy.meshes.abstractMesh import AbstractMesh

__all__: list[str] = []

__docformat__: str

# A representation gives the state of a mesh for pickle and the text of repr.
class _AbstractRepresentation:
    mesh: AbstractMesh
    def __init__(self, mesh: AbstractMesh) -> None: ...
    # The base class does nothing and gives None.
    def getstate(self) -> dict[str, object] | None: ...
    def setstate(self, state: dict[str, object]) -> None: ...
    def repr(self) -> str | None: ...
