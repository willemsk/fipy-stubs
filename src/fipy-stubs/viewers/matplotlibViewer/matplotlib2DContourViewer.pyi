from collections.abc import Mapping, Sequence
from typing import TypeAlias

from matplotlib.axes import Axes
from matplotlib.colors import Colormap

from fipy._typing import AnyUnit, FloatArray
from fipy.variables.cellVariable import CellVariable
from fipy.viewers.matplotlibViewer.abstractMatplotlib2DViewer import AbstractMatplotlib2DViewer
from fipy.viewers.matplotlibViewer.abstractMatplotlibViewer import _CellVarT, _Colorbar, _Figaspect
from fipy.viewers.viewer import _Limit, _OneOrMore

__all__ = ["Matplotlib2DContourViewer"]

# The number of contour levels, or the values of the levels. None lets
# matplotlib select the levels.
_Levels: TypeAlias = int | Sequence[float] | FloatArray | None

# The viewer shows the first rank-0 CellVariable on a Mesh2D. In FiPy
# 4.0.3 it fails with ImportError, because it uses matplotlib.mlab.griddata.
# Matplotlib 3.1 removed this function.
class Matplotlib2DContourViewer(AbstractMatplotlib2DViewer):
    # number is the old name of levels. FiPy gives a DeprecationWarning.
    def __init__(
        self,
        vars: _OneOrMore[_CellVarT],
        title: str | None = None,
        limits: Mapping[str, _Limit] = {},
        cmap: str | Colormap | None = None,
        colorbar: _Colorbar = "vertical",
        axes: Axes | None = None,
        number: _Levels = None,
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
