from fipy._typing import NoUnit
from fipy.variables.faceVariable import FaceVariable
from fipy.terms.abstractConvectionTerm import _AbstractConvectionTerm

__all__ = ['CentralDifferenceConvectionTerm']

# The interpolation weight of the scheme. P is the Peclet number on the faces.
class _CentralDifferenceConvectionTermAlpha(FaceVariable[NoUnit]):
    def __init__(self, P: FaceVariable[NoUnit]) -> None: ...

class CentralDifferenceConvectionTerm(_AbstractConvectionTerm): ...
