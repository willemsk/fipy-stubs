from _typeshed import Incomplete
from fipy.boundaryConditions.boundaryCondition import BoundaryCondition

__all__ = ['FixedFlux']

class FixedFlux(BoundaryCondition):
    contribution: Incomplete
    def __init__(self, faces, value) -> None: ...
