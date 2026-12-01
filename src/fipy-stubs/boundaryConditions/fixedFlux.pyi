from fipy._typing import AnyUnit, Numeric
from fipy.tools.dimensions.physicalField import PhysicalField
from fipy.boundaryConditions.boundaryCondition import BoundaryCondition
from fipy.variables.faceVariable import FaceVariable
from fipy.variables.variable import Variable

__all__ = ["FixedFlux"]

class FixedFlux(BoundaryCondition):
    # The flux times the area of each face in faces.
    contribution: PhysicalField | Variable[AnyUnit]
    def __init__(self, faces: FaceVariable, value: Numeric | PhysicalField | Variable[AnyUnit]) -> None: ...
