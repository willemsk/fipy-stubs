from _typeshed import Incomplete
from fipy.viewers.viewer import AbstractViewer

__all__ = ['MultiViewer']

class MultiViewer(AbstractViewer):
    viewers: Incomplete
    def __init__(self, viewers) -> None: ...
    def setLimits(self, limits={}, **kwlimits) -> None: ...
    # FiPy removes the filename parameter of the base class.
    def plot(self) -> None: ...  # type: ignore[override]
