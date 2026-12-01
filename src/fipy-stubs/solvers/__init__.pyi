from fipy.solvers.solver import *
from fipy.solvers.petsc import *
from fipy.solvers.trilinos import *
from fipy.solvers.scipy import *
from fipy.solvers.pyAMG.preconditioners import *
from fipy.solvers.pyamgx import *
from _typeshed import Incomplete
from fipy.solvers.petsc.comms.parallelPETScCommWrapper import ParallelPETScCommWrapper as ParallelPETScCommWrapper
from fipy.solvers.petsc.comms.serialPETScCommWrapper import SerialPETScCommWrapper as SerialPETScCommWrapper
from fipy.solvers.trilinos.comms.parallelEpetraCommWrapper import ParallelEpetraCommWrapper as ParallelEpetraCommWrapper
from fipy.solvers.trilinos.comms.serialEpetraCommWrapper import SerialEpetraCommWrapper as SerialEpetraCommWrapper
from fipy.tests.doctestPlus import register_skipper as register_skipper
from fipy.tools.comms.dummyComm import DummyComm as DummyComm

__docformat__: str

class SerialSolverError(Exception):
    def __init__(self) -> None: ...

solver_suite: Incomplete
DefaultSolver: Incomplete
DefaultAsymmetricSolver: Incomplete
DummySolver: Incomplete
GeneralSolver: Incomplete
serialComm: Incomplete
parallelComm: Incomplete
INDEX_TYPE: Incomplete
