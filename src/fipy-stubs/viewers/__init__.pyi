from fipy.viewers.matplotlibViewer import *
from fipy.viewers.mayaviViewer import *
from fipy.viewers.multiViewer import *
from fipy.viewers.tsvViewer import *
from fipy.viewers.vtkViewer import *
from fipy.viewers.viewer import AbstractViewer as AbstractViewer

__docformat__: str

class MeshDimensionError(IndexError): ...

class DummyViewer(AbstractViewer):
    def plot(self, filename=None) -> None: ...

def Viewer(vars, title=None, limits={}, FIPY_VIEWER=None, **kwlimits): ...
