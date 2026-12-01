from _typeshed import Incomplete
from fipy.viewers.matplotlibViewer.abstractMatplotlib2DViewer import AbstractMatplotlib2DViewer

__all__ = ['MatplotlibVectorViewer']

class MatplotlibVectorViewer(AbstractMatplotlib2DViewer):
    log: Incomplete
    def __init__(self, vars, title=None, scale=None, sparsity=None, log: bool = False, limits={}, axes=None, figaspect: str = 'auto', **kwlimits) -> None: ...
    indices: Incomplete
    def quiver(self, sparsity=None, scale=None) -> None: ...
