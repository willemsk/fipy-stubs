from collections.abc import Mapping, Sequence

from matplotlib.axes import Axes
from matplotlib.colors import Colormap

from fipy._typing import AnyUnit
from fipy.variables.cellVariable import CellVariable
from fipy.viewers.matplotlibViewer.abstractMatplotlib2DViewer import AbstractMatplotlib2DViewer
from fipy.viewers.matplotlibViewer.abstractMatplotlibViewer import _CellVarT, _Colorbar, _Figaspect
from fipy.viewers.matplotlibViewer.matplotlib2DContourViewer import _Levels
from fipy.viewers.viewer import _Limit, _OneOrMore

__all__ = ["Matplotlib2DGridContourViewer"]

# The viewer shows the first CellVariable on a Grid2D.
class Matplotlib2DGridContourViewer(AbstractMatplotlib2DViewer):
    def __init__(
        self,
        vars: _OneOrMore[_CellVarT],
        title: str | None = None,
        limits: Mapping[str, _Limit] = {},
        cmap: str | Colormap | None = None,
        colorbar: _Colorbar = "vertical",
        axes: Axes | None = None,
        levels: _Levels = None,
        figaspect: _Figaspect = "auto",
        **kwlimits: _Limit,
    ) -> None: ...
    @property
    def vars(self) -> Sequence[CellVariable[AnyUnit]]: ...
    @property
    def levels(self) -> _Levels: ...
    @levels.setter
    def levels(self, value: _Levels) -> None: ...
