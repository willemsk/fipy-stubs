import logging
from typing import ClassVar

from fipy.solvers.solver import Solver

__all__ = [
    "DivergenceWarning",
    "ConvergenceBase",
    "Convergence",
    "AbsoluteToleranceConvergence",
    "HappyBreakdownConvergence",
    "IteratingConvergence",
    "IterationConvergence",
    "LossOfAccuracyConvergence",
    "RHSZeroConvergence",
    "RelativeToleranceConvergence",
    "Divergence",
    "BreakdownDivergence",
    "IllConditionedDivergence",
    "IterationDivergence",
    "NullDivergence",
    "OutOfRangeDivergence",
    "PreconditioningDivergence",
    "IllConditionedPreconditionerDivergence",
    "StagnatedDivergence",
    "ToleranceDivergence",
]

# The metaclass gives each class a registry of its subclasses.
class _ConvergenceMeta(type):
    code_registry: dict[tuple[str, int], type[ConvergenceBase]]
    name_registry: dict[tuple[str, str], type[ConvergenceBase]]
    def __init__(cls, name: str, bases: tuple[type, ...], dct: dict[str, object]) -> None: ...

class DivergenceWarning(UserWarning):
    def __init__(self, divergence: Divergence) -> None: ...

class ConvergenceBase(metaclass=_ConvergenceMeta):
    # The registries of the subclasses, by suite and status code or name.
    code_registry: ClassVar[dict[tuple[str, int], type[ConvergenceBase]]]
    name_registry: ClassVar[dict[tuple[str, str], type[ConvergenceBase]]]
    message: ClassVar[str]
    solver: Solver
    iterations: int
    criterion: str
    residual: float
    actual_code: int | str
    # FiPy also stores the extra keyword arguments as attributes.
    def __init__(
        self,
        solver: Solver,
        iterations: int,
        residual: float,
        criterion: str,
        actual_code: int | str | None = None,
        **kwargs: object,
    ) -> None: ...
    @property
    def info(self) -> dict[str, object]: ...
    def log(self, level: int = logging.DEBUG) -> None: ...
    def warn(self) -> None: ...

class Convergence(ConvergenceBase): ...
class AbsoluteToleranceConvergence(Convergence): ...
class HappyBreakdownConvergence(Convergence): ...
class IteratingConvergence(Convergence): ...
class IterationConvergence(Convergence): ...
class LossOfAccuracyConvergence(Convergence): ...
class RHSZeroConvergence(Convergence): ...
class RelativeToleranceConvergence(Convergence): ...

class Divergence(ConvergenceBase):
    def warn(self) -> None: ...

class BreakdownDivergence(Divergence): ...
class IllConditionedDivergence(Divergence): ...
class IterationDivergence(Divergence): ...
class NullDivergence(Divergence): ...
class OutOfRangeDivergence(Divergence): ...
class PreconditioningDivergence(Divergence): ...
class IllConditionedPreconditionerDivergence(PreconditioningDivergence): ...
class StagnatedDivergence(Divergence): ...
class ToleranceDivergence(Divergence): ...
