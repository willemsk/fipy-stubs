from _typeshed import Incomplete
from fipy.variables.noiseVariable import NoiseVariable

__all__ = ['GammaNoiseVariable']

class GammaNoiseVariable(NoiseVariable):
    shapeParam: Incomplete
    rate: Incomplete
    def __init__(self, mesh, shape, rate, name: str = '', hasOld: int = 0) -> None: ...
    def random(self): ...
