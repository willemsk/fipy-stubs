from ...solvers import INDEX_TYPE as INDEX_TYPE
from ...tools import numerix as numerix
from ...variables.cellVariable import CellVariable as CellVariable
from _typeshed import Incomplete

__docformat__: str

class _AbstractTopology:
    mesh: Incomplete
    def __init__(self, mesh) -> None: ...
