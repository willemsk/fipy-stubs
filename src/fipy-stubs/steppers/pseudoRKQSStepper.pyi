from _typeshed import Incomplete
from fipy.steppers.stepper import Stepper

__all__ = ['PseudoRKQSStepper']

class PseudoRKQSStepper(Stepper):
    safety: Incomplete
    pgrow: Incomplete
    pshrink: Incomplete
    errcon: Incomplete
    def __init__(self, vardata=(), safety: float = 0.9, pgrow: float = -0.2, pshrink: float = -0.25, errcon: float = 0.000189) -> None: ...
