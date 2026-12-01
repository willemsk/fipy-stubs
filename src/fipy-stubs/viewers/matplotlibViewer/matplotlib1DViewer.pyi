from collections.abc import Mapping, Sequence

from matplotlib.axes import Axes
from matplotlib.lines import Line2D

from fipy._typing import AnyUnit
from fipy.variables.cellVariable import CellVariable
from fipy.viewers.matplotlibViewer.abstractMatplotlibViewer import AbstractMatplotlibViewer, _CellVarT
from fipy.viewers.viewer import _Limit, _OneOrMore

__all__ = ["Matplotlib1DViewer"]

class Matplotlib1DViewer(AbstractMatplotlibViewer):
    # legend is a location for matplotlib, for example "upper left". None
    # gives no legend.
    def __init__(
        self,
        vars: _OneOrMore[_CellVarT],
        title: str | None = None,
        xlog: bool = False,
        ylog: bool = False,
        limits: Mapping[str, _Limit] = {},
        legend: str | None = "upper left",
        axes: Axes | None = None,
        **kwlimits: _Limit,
    ) -> None: ...
    @property
    def vars(self) -> Sequence[CellVariable[AnyUnit]]: ...
    # One list of lines for each variable, from Axes.plot.
    @property
    def lines(self) -> list[list[Line2D]]: ...
    # log is the scale of the y axis.
    @property
    def log(self) -> bool: ...
    @log.setter
    def log(self, value: bool) -> None: ...
