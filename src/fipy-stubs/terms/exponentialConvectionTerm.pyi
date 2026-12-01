from _typeshed import Incomplete
from fipy.terms.asymmetricConvectionTerm import _AsymmetricConvectionTerm
from fipy.variables.faceVariable import FaceVariable

__all__ = ['ExponentialConvectionTerm']

class _ExponentialConvectionTermAlpha(FaceVariable):
    P: Incomplete
    def __init__(self, P) -> None: ...

class ExponentialConvectionTerm(_AsymmetricConvectionTerm): ...
