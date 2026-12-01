from collections.abc import Mapping, Sequence
from typing import TypeAlias

from fipy._typing import AnyUnit
from fipy.variables.cellVariable import CellVariable
from fipy.variables.faceVariable import FaceVariable
from fipy.viewers.viewer import AbstractViewer, _Limit

__all__ = ["TSVViewer"]

_TSVVar: TypeAlias = CellVariable[AnyUnit] | FaceVariable[AnyUnit]

class TSVViewer(AbstractViewer):
    def __init__(
        self,
        vars: _TSVVar | list[_TSVVar] | tuple[_TSVVar, ...],
        title: str | None = None,
        limits: Mapping[str, _Limit] = {},
        **kwlimits: _Limit,
    ) -> None: ...
    @property
    def vars(self) -> Sequence[_TSVVar]: ...
    # Without a filename, the viewer writes to standard output. A name
    # that ends in ".gz" gives TypeError in FiPy 4.0.3, because FiPy writes
    # text to a binary gzip file.
    def plot(self, filename: str | None = None) -> None: ...
