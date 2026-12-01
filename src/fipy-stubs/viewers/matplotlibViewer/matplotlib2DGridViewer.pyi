from fipy.viewers.matplotlibViewer.abstractMatplotlib2DViewer import AbstractMatplotlib2DViewer

__all__ = ['Matplotlib2DGridViewer']

class Matplotlib2DGridViewer(AbstractMatplotlib2DViewer):
    def __init__(self, vars, title=None, limits={}, cmap=None, colorbar: str = 'vertical', axes=None, figaspect: str = 'auto', **kwlimits) -> None: ...
