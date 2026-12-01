from fipy._typing import AnyUnit, IntArray, Numeric
from fipy.tools.dimensions.physicalField import PhysicalField
from fipy.variables.faceVariable import FaceVariable
from fipy.variables.variable import Variable

__all__ = ["BoundaryCondition"]

# Boundary conditions are the old way to give boundary values. The
# constrain method of a variable is the new way.
class BoundaryCondition:
    faces: FaceVariable
    # FiPy keeps a variable. It changes each other value to a PhysicalField.
    value: PhysicalField | Variable[AnyUnit]
    adjacentCellIDs: IntArray
    boundaryConditionApplied: bool
    # faces is a mask of exterior faces. BoundaryCondition itself raises
    # NotImplementedError.
    def __init__(self, faces: FaceVariable, value: Numeric | PhysicalField | Variable[AnyUnit]) -> None: ...

class __BoundaryCondition(BoundaryCondition): ...
