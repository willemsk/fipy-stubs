from _typeshed import Incomplete
from fipy.solvers.solver import Solver

__all__ = ['ScipySolver']

class ScipySolver(Solver):
    absolute_tolerance: Incomplete
    def __init__(self, tolerance: str = 'default', absolute_tolerance: float = 0.0, criterion: str = 'default', iterations: str = 'default', precon: str = 'default') -> None: ...
