from _typeshed import Incomplete
from fipy.viewers.viewer import AbstractViewer

__all__ = ['VTKViewer']

class VTKViewer(AbstractViewer):
    dataset: Incomplete
    def __init__(self, vars, title=None, limits={}, **kwlimits) -> None: ...
    def plot(self, filename=None) -> None: ...
    def raw(self): ...
