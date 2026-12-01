from fipy.steppers.stepper import Stepper, _VarData

__all__ = ["PIDStepper"]

# FiPy deprecates the class with a decorator. The decorator replaces the
# class with a function that makes an instance, so the class itself has no
# public name.
class _PIDStepper(Stepper):
    proportional: float
    integral: float
    derivative: float
    error: list[float]
    nrej: int
    def __init__(
        self, vardata: _VarData = (), proportional: float = 0.075, integral: float = 0.175, derivative: float = 0.01
    ) -> None: ...

def PIDStepper(
    vardata: _VarData = (), proportional: float = 0.075, integral: float = 0.175, derivative: float = 0.01
) -> _PIDStepper: ...
