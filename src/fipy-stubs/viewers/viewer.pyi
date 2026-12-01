from collections.abc import Mapping, Sequence
from typing import TypeAlias

from fipy._typing import AnyUnit
from fipy.variables.variable import Variable

__all__ = ["AbstractViewer"]

# A limit such as xmin or datamax. None means autoscale.
_Limit: TypeAlias = float | None
# FiPy accepts one variable, or a list or a tuple of variables. Another
# sequence counts as one variable.
_Vars: TypeAlias = Variable[AnyUnit] | list[Variable[AnyUnit]] | tuple[Variable[AnyUnit], ...]

class _MetaViewer(type):
    def __new__(mcl: type[_MetaViewer], classname: str, bases: tuple[type, ...], classdict: dict[str, object]) -> _MetaViewer: ...

class AbstractViewer(metaclass=_MetaViewer):
    def __init__(self, vars: _Vars, title: str | None = None, **kwlimits: _Limit) -> None: ...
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
