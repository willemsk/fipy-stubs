from ...solvers import INDEX_TYPE as INDEX_TYPE
from ...tools import numerix as numerix
from ...variables.cellVariable import CellVariable as CellVariable
from fipy.meshes.abstractMesh import AbstractMesh

__all__: list[str] = []

__docformat__: str

# A topology gives the IDs of the cells and faces that each process owns.
# All its other members are private.
class _AbstractTopology:
    mesh: AbstractMesh
    def __init__(self, mesh: AbstractMesh) -> None: ...
