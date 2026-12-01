from fipy.variables.distanceVariable import DistanceVariable
from fipy.variables.faceVariable import FaceVariable

__all__ = ["SurfactantConvectionVariable"]

class SurfactantConvectionVariable(FaceVariable):
    distanceVar: DistanceVariable
    def __init__(self, distanceVar: DistanceVariable) -> None: ...
