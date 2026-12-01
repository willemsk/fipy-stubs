from fipy._typing import AnyUnit, IntArray, Numeric
from fipy.variables.faceVariable import FaceVariable
from fipy.variables.variable import Variable

__all__ = ["BoundaryCondition"]

# Boundary conditions are the old way to give boundary values. The
# constrain method of a variable is the new way.
class BoundaryCondition:
    faces: FaceVariable
    value: Numeric | Variable[AnyUnit]
    adjacentCellIDs: IntArray
    boundaryConditionApplied: bool
    # faces is a mask of exterior faces. BoundaryCondition itself raises
    # NotImplementedError.
    def __init__(self, faces: FaceVariable, value: Numeric | Variable[AnyUnit]) -> None: ...

class __BoundaryCondition(BoundaryCondition): ...
