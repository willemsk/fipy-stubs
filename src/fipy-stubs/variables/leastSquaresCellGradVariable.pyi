from _typeshed import Incomplete
from fipy.tools import numerix as numerix
from fipy.variables.cellVariable import CellVariable as CellVariable

__docformat__: str

class _LeastSquaresCellGradVariable(CellVariable):
    var: Incomplete
    def __init__(self, var, name: str = '') -> None: ...
