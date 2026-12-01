from fipy.viewers.matplotlibViewer.abstractMatplotlibViewer import AbstractMatplotlibViewer as AbstractMatplotlibViewer

__docformat__: str

class AbstractMatplotlib2DViewer(AbstractMatplotlibViewer):
    def figaspect(self, figaspect, colorbar): ...
