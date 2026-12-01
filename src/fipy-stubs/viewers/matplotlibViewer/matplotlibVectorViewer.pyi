from collections.abc import Mapping

from matplotlib.axes import Axes

from fipy._typing import IntArray
from fipy.viewers.matplotlibViewer.abstractMatplotlib2DViewer import AbstractMatplotlib2DViewer
from fipy.viewers.matplotlibViewer.abstractMatplotlibViewer import _Figaspect, _MeshVarT
from fipy.viewers.viewer import _Limit, _OneOrMore

__all__ = ["MatplotlibVectorViewer"]

# The viewer shows the first rank-1 CellVariable or FaceVariable on a 2D
# mesh, for example the gradient of a variable.
class MatplotlibVectorViewer(AbstractMatplotlib2DViewer):
    # sparsity is the maximum number of arrows. scale goes to Axes.quiver.
    def __init__(
        self,
        vars: _OneOrMore[_MeshVarT],
        title: str | None = None,
        scale: float | None = None,
        sparsity: int | None = None,
        log: bool = False,
        limits: Mapping[str, _Limit] = {},
        axes: Axes | None = None,
        figaspect: _Figaspect = "auto",
        **kwlimits: _Limit,
    ) -> None: ...
    # The cells or faces that have an arrow.
    indices: IntArray
    def quiver(self, sparsity: int | None = None, scale: float | None = None) -> None: ...
