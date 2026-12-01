from _typeshed import Incomplete
from fipy.terms.asymmetricConvectionTerm import _AsymmetricConvectionTerm
from fipy.variables.faceVariable import FaceVariable

__all__ = ['PowerLawConvectionTerm']

class _PowerLawConvectionTermAlpha(FaceVariable):
    P: Incomplete
    eps: float
    def __init__(self, P) -> None: ...

class PowerLawConvectionTerm(_AsymmetricConvectionTerm): ...
