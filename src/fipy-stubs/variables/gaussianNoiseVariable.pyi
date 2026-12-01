from fipy._typing import AnyArray
from fipy.meshes.abstractMesh import AbstractMesh
from fipy.variables.noiseVariable import NoiseVariable

__all__ = ["GaussianNoiseVariable"]

class GaussianNoiseVariable(NoiseVariable):
    mean: float
    variance: float
    def __init__(
        self, mesh: AbstractMesh, name: str = "", mean: float = 0.0, variance: float = 1.0, hasOld: int = 0
    ) -> None: ...
    def parallelRandom(self) -> AnyArray | None: ...
