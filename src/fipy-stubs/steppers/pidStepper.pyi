from _typeshed import Incomplete
from fipy.steppers.stepper import Stepper

__all__ = ['PIDStepper']

class PIDStepper(Stepper):
    proportional: Incomplete
    integral: Incomplete
    derivative: Incomplete
    error: Incomplete
    nrej: int
    def __init__(self, vardata=(), proportional: float = 0.075, integral: float = 0.175, derivative: float = 0.01) -> None: ...
