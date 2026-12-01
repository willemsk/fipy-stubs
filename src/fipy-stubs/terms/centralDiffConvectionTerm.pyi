from fipy.terms.abstractConvectionTerm import _AbstractConvectionTerm
from fipy.variables.faceVariable import FaceVariable

__all__ = ['CentralDifferenceConvectionTerm']

class _CentralDifferenceConvectionTermAlpha(FaceVariable):
    def __init__(self, P) -> None: ...

class CentralDifferenceConvectionTerm(_AbstractConvectionTerm): ...
