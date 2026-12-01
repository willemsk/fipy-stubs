from fipy._typing import AnyUnit
from fipy.variables.variable import Variable as Variable

__all__: list[str] = []

# FiPy wraps a number in a _Constant when it combines it with a variable.
class _Constant(Variable[AnyUnit]): ...
