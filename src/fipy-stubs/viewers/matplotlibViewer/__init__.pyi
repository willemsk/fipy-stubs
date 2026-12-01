from collections.abc import Mapping

from matplotlib.axes import Axes
from matplotlib.colors import Colormap

from fipy.viewers.matplotlibViewer.abstractMatplotlibViewer import _Colorbar, _MeshVarT
from fipy.viewers.matplotlibViewer.matplotlib1DViewer import *
from fipy.viewers.matplotlibViewer.matplotlib2DContourViewer import *
from fipy.viewers.matplotlibViewer.matplotlib2DGridContourViewer import *
from fipy.viewers.matplotlibViewer.matplotlib2DGridViewer import *
from fipy.viewers.matplotlibViewer.matplotlib2DViewer import *
from fipy.viewers.matplotlibViewer.matplotlibStreamViewer import *
from fipy.viewers.matplotlibViewer.matplotlibVectorViewer import *
from fipy.viewers.viewer import _Limit, _OneOrMore

__docformat__: str

# MatplotlibViewer tries the 1D viewer, the 2D grid viewer, the 2D viewer
# and the vector viewer, in this sequence.
def MatplotlibViewer(
    vars: _OneOrMore[_MeshVarT],
    title: str | None = None,
    limits: Mapping[str, _Limit] = {},
    cmap: str | Colormap | None = None,
    colorbar: _Colorbar = "vertical",
    axes: Axes | None = None,
    **kwlimits: _Limit,
) -> Matplotlib1DViewer | Matplotlib2DGridViewer | Matplotlib2DViewer | MatplotlibVectorViewer: ...
