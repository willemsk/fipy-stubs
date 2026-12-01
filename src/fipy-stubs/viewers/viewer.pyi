from collections.abc import Mapping, Sequence
from typing import TypeAlias, TypeVar

from fipy._typing import AnyUnit
from fipy.variables.variable import Variable

__all__ = ["AbstractViewer"]

# A limit such as xmin or datamax. None means autoscale.
_Limit: TypeAlias = float | None
# FiPy accepts one variable, or a list or a tuple of variables. Another
# sequence counts as one variable. A list is invariant, so the element type
# is a type variable. Then a list[CellVariable] that you keep in a variable
# is correct.
_T = TypeVar("_T")
_OneOrMore: TypeAlias = _T | list[_T] | tuple[_T, ...]
_VarT = TypeVar("_VarT", bound=Variable[AnyUnit])

class _MetaViewer(type):
    def __new__(mcl: type[_MetaViewer], classname: str, bases: tuple[type, ...], classdict: dict[str, object]) -> _MetaViewer: ...

class AbstractViewer(metaclass=_MetaViewer):
    def __init__(self, vars: _OneOrMore[_VarT], title: str | None = None, **kwlimits: _Limit) -> None: ...
    @property
    def limits(self) -> dict[str, _Limit]: ...
    # The matplotlib viewers keep None if you do not give a title.
    @property
    def title(self) -> str | None: ...
    @title.setter
    def title(self, value: str | None) -> None: ...
    @property
    def vars(self) -> Sequence[Variable[AnyUnit]]: ...
    def setLimits(self, limits: Mapping[str, _Limit] = {}, **kwlimits: _Limit) -> None: ...
    def plot(self, filename: str | None = None) -> None: ...
    def plotMesh(self, filename: str | None = None) -> None: ...
