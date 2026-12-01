from fipy._typing import AnyArray
from fipy.meshes.abstractMesh import AbstractMesh
from fipy.variables.noiseVariable import NoiseVariable
from fipy.variables.variable import Variable

__all__ = ["GammaNoiseVariable"]

class GammaNoiseVariable(NoiseVariable):
    shapeParam: Variable
    rate: Variable
    def __init__(
        self, mesh: AbstractMesh, shape: float | Variable, rate: float | Variable, name: str = "", hasOld: int = 0
    ) -> None: ...
    def random(self) -> AnyArray: ...
