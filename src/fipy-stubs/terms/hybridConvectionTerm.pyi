from _typeshed import Incomplete
from fipy.terms.asymmetricConvectionTerm import _AsymmetricConvectionTerm
from fipy.variables.faceVariable import FaceVariable

__all__ = ['HybridConvectionTerm']

class _HybridConvectionTermAlpha(FaceVariable):
    P: Incomplete
    def __init__(self, P) -> None: ...

class HybridConvectionTerm(_AsymmetricConvectionTerm): ...
