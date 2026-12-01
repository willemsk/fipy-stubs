from fipy._typing import NoUnit
from fipy.variables.faceVariable import FaceVariable
from fipy.terms.asymmetricConvectionTerm import _AsymmetricConvectionTerm

__all__ = ['HybridConvectionTerm']

# The interpolation weight of the scheme. P is the Peclet number on the faces.
class _HybridConvectionTermAlpha(FaceVariable[NoUnit]):
    P: FaceVariable[NoUnit]
    def __init__(self, P: FaceVariable[NoUnit]) -> None: ...

class HybridConvectionTerm(_AsymmetricConvectionTerm): ...
