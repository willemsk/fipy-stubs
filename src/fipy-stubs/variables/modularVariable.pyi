from fipy._typing import AnyUnit
from fipy.variables.cellVariable import CellVariable
from fipy.variables.faceVariable import FaceVariable

__all__ = ["ModularVariable"]

# FiPy keeps the value of a ModularVariable as a PhysicalField in radians.
class ModularVariable(CellVariable[AnyUnit]):
    def updateOld(self) -> None: ...
    @property
    def grad(self) -> CellVariable[AnyUnit]: ...
    @property
    def arithmeticFaceValue(self) -> FaceVariable[AnyUnit]: ...
    @property
    def faceGrad(self) -> FaceVariable[AnyUnit]: ...
    @property
    def faceGradNoMod(self) -> FaceVariable[AnyUnit]: ...
