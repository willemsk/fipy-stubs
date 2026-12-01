from collections.abc import Mapping, Sequence
from typing import TypeAlias, TypeVar

from fipy._typing import AnyUnit
from fipy.variables.cellVariable import CellVariable
from fipy.variables.faceVariable import FaceVariable
from fipy.variables.meshVariable import MeshVariable
from fipy.viewers.viewer import AbstractViewer, _Limit, _OneOrMore

__all__ = ["TSVViewer"]

_TSVVar: TypeAlias = CellVariable[AnyUnit] | FaceVariable[AnyUnit]
_TSVVarT = TypeVar("_TSVVarT", bound=MeshVariable[AnyUnit])

class TSVViewer(AbstractViewer):
    def __init__(
        self,
        vars: _OneOrMore[_TSVVarT],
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
