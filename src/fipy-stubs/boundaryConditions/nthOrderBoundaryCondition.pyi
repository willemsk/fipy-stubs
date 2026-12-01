from fipy._typing import AnyUnit, Numeric
from fipy.boundaryConditions.boundaryCondition import BoundaryCondition
from fipy.variables.faceVariable import FaceVariable
from fipy.variables.variable import Variable

__all__ = ["NthOrderBoundaryCondition"]

class NthOrderBoundaryCondition(BoundaryCondition):
    order: int
    derivative: dict[int, BoundaryCondition | None]
    def __init__(self, faces: FaceVariable, value: Numeric | Variable[AnyUnit], order: int) -> None: ...
