from _typeshed import Incomplete
from fipy.viewers.viewer import AbstractViewer

__all__ = ['MultiViewer']

class MultiViewer(AbstractViewer):
    viewers: Incomplete
    def __init__(self, viewers) -> None: ...
    def setLimits(self, limits={}, **kwlimits) -> None: ...
    def plot(self) -> None: ...
