from _typeshed import Incomplete
from fipy.variables.noiseVariable import NoiseVariable

__all__ = ['ExponentialNoiseVariable']

class ExponentialNoiseVariable(NoiseVariable):
    mean: Incomplete
    def __init__(self, mesh, mean: float = 0.0, name: str = '', hasOld: int = 0) -> None: ...
    def random(self): ...
