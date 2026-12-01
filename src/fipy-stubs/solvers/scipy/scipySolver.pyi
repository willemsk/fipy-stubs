from typing import Literal

from fipy.solvers.preconditioner import Preconditioner
from fipy.solvers.solver import Solver, _Criterion

__all__ = ["ScipySolver"]

class ScipySolver(Solver):
    absolute_tolerance: float
    def __init__(
        self,
        tolerance: float | Literal["default"] = "default",
        absolute_tolerance: float = 0.0,
        criterion: _Criterion = "default",
        iterations: int | Literal["default"] = "default",
        precon: Preconditioner | None | Literal["default"] = "default",
    ) -> None: ...
