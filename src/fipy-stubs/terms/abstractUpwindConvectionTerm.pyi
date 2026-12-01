from _typeshed import Incomplete
from fipy.terms.abstractConvectionTerm import _AbstractConvectionTerm
from fipy.tools import inline as inline, numerix as numerix
from fipy.tools.dimensions.physicalField import PhysicalField as PhysicalField
from fipy.variables.faceVariable import FaceVariable as FaceVariable

__docformat__: str

class _UpwindConvectionTermAlpha(FaceVariable):
    P: Incomplete
    def __init__(self, P) -> None: ...

class _AbstractUpwindConvectionTerm(_AbstractConvectionTerm): ...
