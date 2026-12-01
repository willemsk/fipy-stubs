from collections.abc import Sequence
from typing import Literal, TypeAlias

from matplotlib.axes import Axes
from matplotlib.colorbar import Colorbar
from matplotlib.colors import Colormap
from matplotlib.figure import Figure, SubFigure

from fipy._typing import AnyUnit
from fipy.variables.cellVariable import CellVariable
from fipy.variables.faceVariable import FaceVariable
from fipy.viewers.viewer import AbstractViewer, _Limit

__all__ = ["AbstractMatplotlibViewer"]

# The matplotlib viewers show cell variables. The vector and stream
# viewers also show face variables.
_MeshVar: TypeAlias = CellVariable[AnyUnit] | FaceVariable[AnyUnit]
_CellVars: TypeAlias = (
    CellVariable[AnyUnit] | list[CellVariable[AnyUnit]] | tuple[CellVariable[AnyUnit], ...]
)
_MeshVars: TypeAlias = _MeshVar | list[_MeshVar] | tuple[_MeshVar, ...]
# The orientation of the colour bar. None gives no colour bar.
_Colorbar: TypeAlias = Literal["vertical", "horizontal"] | None
# "auto" gives the aspect ratio of the mesh. Only the 2D viewers accept it.
_Figaspect: TypeAlias = float | Literal["auto"]

class AbstractMatplotlibViewer(AbstractViewer):
    def __init__(
        self,
        vars: _MeshVars,
        title: str | None = None,
        figaspect: _Figaspect = 1.0,
        cmap: str | Colormap | None = None,
        colorbar: _Colorbar = None,
        axes: Axes | None = None,
        log: bool = False,
        **kwlimits: _Limit,
    ) -> None: ...
    @property
    def vars(self) -> Sequence[_MeshVar]: ...
    @property
    def axes(self) -> Axes: ...
    # The value that you give, or the jet colormap of matplotlib.
    @property
    def cmap(self) -> str | Colormap: ...
    @cmap.setter
    def cmap(self, value: str | Colormap) -> None: ...
    @property
    def colorbar(self) -> Colorbar | None: ...
    # A SubFigure if you give axes in a subfigure.
    @property
    def fig(self) -> Figure | SubFigure: ...
    # The number of the matplotlib figure.
    @property
    def id(self) -> int: ...
    @property
    def log(self) -> bool: ...
    @log.setter
    def log(self, value: bool) -> None: ...
    @property
    def title(self) -> str | None: ...
    @title.setter
    def title(self, value: str | None) -> None: ...
    def figaspect(self, figaspect: _Figaspect, colorbar: _Colorbar) -> float: ...
    def plot(self, filename: str | None = None) -> None: ...
