from collections.abc import Sequence

from fipy.viewers.matplotlibViewer.abstractMatplotlibViewer import _MeshVar, _MeshVarT
from fipy.viewers.viewer import AbstractViewer, _Limit, _OneOrMore

__all__ = ["MayaviClient"]

# The client writes VTK files and starts the Mayavi daemon in a new
# process. daemon_file replaces the daemon script of FiPy. fps is the
# maximum number of frames each second.
class MayaviClient(AbstractViewer):
    def __init__(
        self, vars: _OneOrMore[_MeshVarT], title: str | None = None, daemon_file: str | None = None, fps: float = 1.0, **kwlimits: _Limit
    ) -> None: ...
    @property
    def vars(self) -> Sequence[_MeshVar]: ...
    @property
    def fps(self) -> float: ...
    def __del__(self) -> None: ...
    def plot(self, filename: str | None = None) -> None: ...
