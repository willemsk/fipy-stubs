from fipy.terms.abstractBinaryTerm import _AbstractBinaryTerm

__docformat__: str

class _BinaryTerm(_AbstractBinaryTerm):
    def __mul__(self, other): ...
    __rmul__ = __mul__
