from collections.abc import Mapping, Sequence

from matplotlib.axes import Axes
from matplotlib.collections import PolyCollection
from matplotlib.colors import Colormap

from fipy._typing import AnyUnit
from fipy.variables.cellVariable import CellVariable
from fipy.viewers.matplotlibViewer.abstractMatplotlib2DViewer import AbstractMatplotlib2DViewer
from fipy.viewers.matplotlibViewer.abstractMatplotlibViewer import _CellVarT, _Colorbar, _Figaspect
from fipy.viewers.viewer import _Limit, _OneOrMore

__all__ = ["Matplotlib2DViewer"]

# The viewer shows the first rank-0 CellVariable on a 2D mesh.
class Matplotlib2DViewer(AbstractMatplotlib2DViewer):
    def __init__(
        self,
        vars: _OneOrMore[_CellVarT],
        title: str | None = None,
        limits: Mapping[str, _Limit] = {},
        cmap: str | Colormap | None = None,
        colorbar: _Colorbar = "vertical",
        axes: Axes | None = None,
        figaspect: _Figaspect = "auto",
        **kwlimits: _Limit,
    ) -> None: ...
    @property
    def vars(self) -> Sequence[CellVariable[AnyUnit]]: ...
    # One polygon for each cell.
    @property
    def collection(self) -> PolyCollection: ...
