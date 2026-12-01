from collections.abc import Mapping

from matplotlib.axes import Axes
from matplotlib.colors import Colormap, Normalize
from matplotlib.typing import ColorType

from fipy._typing import AnyUnit
from fipy.variables.cellVariable import CellVariable
from fipy.variables.faceVariable import FaceVariable
from fipy.viewers.matplotlibViewer.abstractMatplotlib2DViewer import AbstractMatplotlib2DViewer
from fipy.viewers.matplotlibViewer.abstractMatplotlibViewer import _Figaspect, _MeshVarT
from fipy.viewers.viewer import _Limit, _OneOrMore

__all__ = ["MatplotlibStreamViewer"]

# The viewer shows the first rank-1 CellVariable or FaceVariable on a 2D
# mesh. The parameters from density to minlength go to Axes.streamplot. A
# variable as linewidth or color gives a value at each point.
class MatplotlibStreamViewer(AbstractMatplotlib2DViewer):
    def __init__(
        self,
        vars: _OneOrMore[_MeshVarT],
        title: str | None = None,
        log: bool = False,
        limits: Mapping[str, _Limit] = {},
        axes: Axes | None = None,
        figaspect: _Figaspect = "auto",
        density: float | tuple[float, float] = 1,
        linewidth: float | CellVariable[AnyUnit] | FaceVariable[AnyUnit] | None = None,
        color: ColorType | CellVariable[AnyUnit] | FaceVariable[AnyUnit] | None = None,
        cmap: str | Colormap | None = None,
        norm: Normalize | None = None,
        arrowsize: float = 1,
        arrowstyle: str = "-|>",
        minlength: float = 0.1,
        **kwlimits: _Limit,
    ) -> None: ...
    # The keyword arguments for Axes.streamplot.
    @property
    def kwargs(self) -> dict[str, object]: ...
    @kwargs.setter
    def kwargs(self, value: dict[str, object]) -> None: ...
