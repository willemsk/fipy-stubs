from fipy.matrices.offsetSparseMatrix import OffsetSparseMatrix as OffsetSparseMatrix
from fipy.terms import SolutionVariableNumberError as SolutionVariableNumberError
from fipy.terms.abstractBinaryTerm import _AbstractBinaryTerm
from fipy.tools import numerix as numerix
from fipy.variables.cellVariable import CellVariable as CellVariable

__docformat__: str

class _CoupledBinaryTerm(_AbstractBinaryTerm):
    def __init__(self, term, other) -> None: ...
    def __call__(self, _vars): ...
