from fipy.viewers.matplotlibViewer.abstractMatplotlib2DViewer import AbstractMatplotlib2DViewer

__all__ = ['Matplotlib2DContourViewer']

class Matplotlib2DContourViewer(AbstractMatplotlib2DViewer):
    def __init__(self, vars, title=None, limits={}, cmap=None, colorbar: str = 'vertical', axes=None, number=None, levels=None, figaspect: str = 'auto', **kwlimits) -> None: ...
    @property
    def levels(self): ...
    @levels.setter
    def levels(self, value) -> None: ...
