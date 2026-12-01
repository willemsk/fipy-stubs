from _typeshed import Incomplete
from fipy.viewers.matplotlibViewer.abstractMatplotlib2DViewer import AbstractMatplotlib2DViewer

__all__ = ['MatplotlibStreamViewer']

class MatplotlibStreamViewer(AbstractMatplotlib2DViewer):
    log: Incomplete
    def __init__(self, vars, title=None, log: bool = False, limits={}, axes=None, figaspect: str = 'auto', density: int = 1, linewidth=None, color=None, cmap=None, norm=None, arrowsize: int = 1, arrowstyle: str = '-|>', minlength: float = 0.1, **kwlimits) -> None: ...
    @property
    def kwargs(self): ...
    @kwargs.setter
    def kwargs(self, value) -> None: ...
