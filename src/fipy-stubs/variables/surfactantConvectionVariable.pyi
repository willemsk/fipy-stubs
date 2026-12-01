from _typeshed import Incomplete
from fipy.variables.faceVariable import FaceVariable

__all__ = ['SurfactantConvectionVariable']

class SurfactantConvectionVariable(FaceVariable):
    distanceVar: Incomplete
    def __init__(self, distanceVar) -> None: ...
