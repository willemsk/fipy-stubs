from collections.abc import Mapping

from fipy.viewers.viewer import AbstractViewer, _Limit

__all__ = ["MultiViewer"]

# MultiViewer does not call AbstractViewer.__init__, so it has no vars,
# title or limits at run time.
class MultiViewer(AbstractViewer):
    viewers: list[AbstractViewer] | tuple[AbstractViewer, ...]
    def __init__(self, viewers: AbstractViewer | list[AbstractViewer] | tuple[AbstractViewer, ...]) -> None: ...
    def setLimits(self, limits: Mapping[str, _Limit] = {}, **kwlimits: _Limit) -> None: ...
    # FiPy removes the filename parameter of the base class.
    def plot(self) -> None: ...  # type: ignore[override]
