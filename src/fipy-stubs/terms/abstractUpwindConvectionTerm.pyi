from fipy._typing import NoUnit
from fipy.variables.faceVariable import FaceVariable
from fipy.terms.abstractConvectionTerm import _AbstractConvectionTerm
from fipy.tools import inline as inline, numerix as numerix
from fipy.tools.dimensions.physicalField import PhysicalField as PhysicalField

__all__: list[str] = []

__docformat__: str

# The interpolation weight of the scheme. P is the Peclet number on the faces.
class _UpwindConvectionTermAlpha(FaceVariable[NoUnit]):
    P: FaceVariable[NoUnit]
    def __init__(self, P: FaceVariable[NoUnit]) -> None: ...

class _AbstractUpwindConvectionTerm(_AbstractConvectionTerm): ...
