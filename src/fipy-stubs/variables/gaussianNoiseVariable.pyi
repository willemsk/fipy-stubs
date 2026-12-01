from _typeshed import Incomplete
from fipy.variables.noiseVariable import NoiseVariable

__all__ = ['GaussianNoiseVariable']

class GaussianNoiseVariable(NoiseVariable):
    mean: Incomplete
    variance: Incomplete
    def __init__(self, mesh, name: str = '', mean: float = 0.0, variance: float = 1.0, hasOld: int = 0) -> None: ...
    def parallelRandom(self): ...
