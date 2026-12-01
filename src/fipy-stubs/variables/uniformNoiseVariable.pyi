from _typeshed import Incomplete
from fipy.variables.noiseVariable import NoiseVariable

__all__ = ['UniformNoiseVariable']

class UniformNoiseVariable(NoiseVariable):
    minimum: Incomplete
    maximum: Incomplete
    def __init__(self, mesh, name: str = '', minimum: float = 0.0, maximum: float = 1.0, hasOld: int = 0) -> None: ...
    def random(self): ...
