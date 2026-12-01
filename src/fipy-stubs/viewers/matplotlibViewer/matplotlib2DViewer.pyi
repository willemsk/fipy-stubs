from fipy.viewers.matplotlibViewer.abstractMatplotlib2DViewer import AbstractMatplotlib2DViewer

__all__ = ['Matplotlib2DViewer']

class Matplotlib2DViewer(AbstractMatplotlib2DViewer):
    def __init__(self, vars, title=None, limits={}, cmap=None, colorbar: str = 'vertical', axes=None, figaspect: str = 'auto', **kwlimits) -> None: ...
    @property
    def collection(self): ...
