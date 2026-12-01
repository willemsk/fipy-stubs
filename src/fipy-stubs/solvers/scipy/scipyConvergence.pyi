from typing import ClassVar

from ..convergence import (
    BreakdownDivergence as BreakdownDivergence,
    Convergence as Convergence,
    IterationDivergence as IterationDivergence,
)

class SciPy_Convergence(Convergence):
    status_code: ClassVar[int]
    status_name: ClassVar[str]
    suite: ClassVar[str]

class SciPy_BreakdownDivergence(BreakdownDivergence):
    status_code: ClassVar[int]
    status_name: ClassVar[str]
    suite: ClassVar[str]

class SciPy_IterationDivergence(IterationDivergence):
    status_code: ClassVar[int]
    status_name: ClassVar[str]
    suite: ClassVar[str]
