from fipy._typing import AnyArray
from fipy.meshes.abstractMesh import AbstractMesh
from fipy.variables.noiseVariable import NoiseVariable
from fipy.variables.variable import Variable

__all__ = ["BetaNoiseVariable"]

class BetaNoiseVariable(NoiseVariable):
    alpha: Variable
    beta: Variable
    def __init__(
        self, mesh: AbstractMesh, alpha: float | Variable, beta: float | Variable, name: str = "", hasOld: int = 0
    ) -> None: ...
    def random(self) -> AnyArray: ...
