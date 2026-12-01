from _typeshed import Incomplete
from fipy.variables.noiseVariable import NoiseVariable

__all__ = ['BetaNoiseVariable']

class BetaNoiseVariable(NoiseVariable):
    alpha: Incomplete
    beta: Incomplete
    def __init__(self, mesh, alpha, beta, name: str = '', hasOld: int = 0) -> None: ...
    def random(self): ...
