from fipy._typing import AnyUnit, Numeric, Operand
from fipy.variables.variable import Variable

__all__ = ["Constraint"]

class Constraint:
    value: Operand
    where: Numeric | Variable[AnyUnit] | None
    # where is a mask of the cells or faces that FiPy holds at value. None
    # means all of them.
    def __init__(self, value: Operand, where: Numeric | Variable[AnyUnit] | None = None) -> None: ...
