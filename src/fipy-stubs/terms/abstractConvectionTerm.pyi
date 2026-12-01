from _typeshed import Incomplete
from fipy.solvers import INDEX_TYPE as INDEX_TYPE
from fipy.terms import AbstractBaseClassError as AbstractBaseClassError, VectorCoeffError as VectorCoeffError
from fipy.terms.faceTerm import FaceTerm as FaceTerm
from fipy.tools import numerix as numerix
from fipy.variables.cellVariable import CellVariable as CellVariable
from fipy.variables.faceVariable import FaceVariable as FaceVariable
from fipy.variables.meshVariable import MeshVariable as MeshVariable

__docformat__: str

class _AbstractConvectionTerm(FaceTerm):
    stencil: Incomplete
    def __init__(self, coeff: float = 1.0, var=None) -> None: ...

class __ConvectionTerm(_AbstractConvectionTerm): ...
