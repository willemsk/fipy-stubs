from fipy._typing import AnyArray
from fipy.meshes.abstractMesh import AbstractMesh
from fipy.variables.noiseVariable import NoiseVariable
from fipy.variables.variable import Variable

__all__ = ["ExponentialNoiseVariable"]

class ExponentialNoiseVariable(NoiseVariable):
    mean: Variable
    def __init__(self, mesh: AbstractMesh, mean: float | Variable = 0.0, name: str = "", hasOld: int = 0) -> None: ...
    def random(self) -> AnyArray: ...
