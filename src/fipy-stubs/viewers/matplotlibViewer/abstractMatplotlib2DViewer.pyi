from fipy.viewers.matplotlibViewer.abstractMatplotlibViewer import (
    AbstractMatplotlibViewer as AbstractMatplotlibViewer,
    _Colorbar,
    _Figaspect,
)

__docformat__: str

class AbstractMatplotlib2DViewer(AbstractMatplotlibViewer):
    def figaspect(self, figaspect: _Figaspect, colorbar: _Colorbar) -> float: ...
