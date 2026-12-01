from fipy._typing import AnyArray
from fipy.meshes.abstractMesh import AbstractMesh
from fipy.variables.noiseVariable import NoiseVariable

__all__ = ["UniformNoiseVariable"]

class UniformNoiseVariable(NoiseVariable):
    minimum: float
    maximum: float
    def __init__(
        self, mesh: AbstractMesh, name: str = "", minimum: float = 0.0, maximum: float = 1.0, hasOld: int = 0
    ) -> None: ...
    def random(self) -> AnyArray: ...
