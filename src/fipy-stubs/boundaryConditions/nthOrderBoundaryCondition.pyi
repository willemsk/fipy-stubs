from _typeshed import Incomplete
from fipy.boundaryConditions.boundaryCondition import BoundaryCondition

__all__ = ['NthOrderBoundaryCondition']

class NthOrderBoundaryCondition(BoundaryCondition):
    order: Incomplete
    derivative: Incomplete
    def __init__(self, faces, value, order) -> None: ...
