# FiPy selects one solver suite at run time: PETSc, Trilinos, SciPy or
# pyamgx, in this order. The stubs describe the SciPy suite, because it is
# the only suite that needs no extra library. With another suite,
# fipy.solvers.LinearLUSolver and the other names are classes of that
# suite, and the types in these stubs are not correct.
from fipy.solvers.scipy import *
from fipy.solvers.solver import *
from fipy.tools.comms.commWrapper import CommWrapper
from fipy.tools.comms.dummyComm import DummyComm as DummyComm

__docformat__: str

class SerialSolverError(Exception):
    def __init__(self) -> None: ...

solver_suite: str
serialComm: CommWrapper
parallelComm: CommWrapper
INDEX_TYPE: type[int]
