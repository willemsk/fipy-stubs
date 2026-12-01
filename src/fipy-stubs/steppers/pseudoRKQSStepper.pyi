from fipy.steppers.stepper import Stepper, _VarData

__all__ = ["PseudoRKQSStepper"]

# FiPy deprecates the class with a decorator. The decorator replaces the
# class with a function that makes an instance, so the class itself has no
# public name.
class _PseudoRKQSStepper(Stepper):
    safety: float
    pgrow: float
    pshrink: float
    errcon: float
    def __init__(
        self,
        vardata: _VarData = (),
        safety: float = 0.9,
        pgrow: float = -0.2,
        pshrink: float = -0.25,
        errcon: float = 0.000189,
    ) -> None: ...

def PseudoRKQSStepper(
    vardata: _VarData = (),
    safety: float = 0.9,
    pgrow: float = -0.2,
    pshrink: float = -0.25,
    errcon: float = 0.000189,
) -> _PseudoRKQSStepper: ...
