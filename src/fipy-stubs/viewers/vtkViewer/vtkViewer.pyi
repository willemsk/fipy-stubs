from collections.abc import Mapping, Sequence

from _typeshed import Incomplete

from fipy.viewers.matplotlibViewer.abstractMatplotlibViewer import _MeshVar, _MeshVarT
from fipy.viewers.viewer import AbstractViewer, _Limit, _OneOrMore

__all__ = ["VTKViewer"]

# The VTK viewers need tvtk from Mayavi. The stubs do not describe tvtk,
# so dataset and raw are Incomplete.
class VTKViewer(AbstractViewer):
    dataset: Incomplete
    def __init__(
        self, vars: _OneOrMore[_MeshVarT], title: str | None = None, limits: Mapping[str, _Limit] = {}, **kwlimits: _Limit
    ) -> None: ...
    @property
    def vars(self) -> Sequence[_MeshVar]: ...
    def plot(self, filename: str | None = None) -> None: ...
    def raw(self) -> Incomplete: ...
