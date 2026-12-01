from typing_extensions import TypeVar

from fipy._typing import AnyUnit, NoUnit
from fipy.tools import numerix as numerix
from fipy.variables.cellVariable import CellVariable as CellVariable

__all__: list[str] = []

__docformat__: str

_U_co = TypeVar("_U_co", bound=AnyUnit, default=NoUnit, covariant=True)

class _LeastSquaresCellGradVariable(CellVariable[_U_co]):
    var: CellVariable[_U_co]
    def __init__(self, var: CellVariable[_U_co], name: str = "") -> None: ...
