from collections.abc import Mapping

from fipy._typing import AnyUnit
from fipy.variables.meshVariable import MeshVariable
from fipy.viewers.matplotlibViewer import *
from fipy.viewers.mayaviViewer import *
from fipy.viewers.multiViewer import *
from fipy.viewers.tsvViewer import *
from fipy.viewers.viewer import AbstractViewer as AbstractViewer, _Limit
from fipy.viewers.vtkViewer import *

__docformat__: str

class MeshDimensionError(IndexError): ...

class DummyViewer(AbstractViewer):
    def plot(self, filename: str | None = None) -> None: ...

# Viewer selects a viewer class through the entry points of the
# "fipy.viewers" group. It gives a MultiViewer if one viewer cannot show
# all the variables.
def Viewer(
    vars: MeshVariable[AnyUnit] | list[MeshVariable[AnyUnit]] | tuple[MeshVariable[AnyUnit], ...],
    title: str | None = None,
    limits: Mapping[str, _Limit] = {},
    FIPY_VIEWER: str | None = None,
    **kwlimits: _Limit,
) -> AbstractViewer: ...
