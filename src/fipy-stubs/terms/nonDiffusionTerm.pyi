from fipy.terms import TermMultiplyError as TermMultiplyError
from fipy.terms.unaryTerm import _UnaryTerm
from fipy.tools import numerix as numerix

__docformat__: str

class _NonDiffusionTerm(_UnaryTerm):
    def __neg__(self): ...
    def __mul__(self, other): ...
    __rmul__ = __mul__

class __NonDiffusionTerm(_NonDiffusionTerm): ...
