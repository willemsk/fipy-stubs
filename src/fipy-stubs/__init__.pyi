from fipy.boundaryConditions import *
from fipy.meshes import *
from fipy.solvers import *
from fipy.terms import *
from fipy.tools import *
from fipy.variables import *
from fipy.viewers import *
from _typeshed import Incomplete
from fipy.tools import parallelComm as parallelComm
from fipy.tools.logging import environment as environment

__docformat__: str
__version__: Incomplete
input_original = input

def mpi_input(prompt: str = ''): ...
input = mpi_input
input = input_original

def doctest_raw_input(prompt): ...
def test(*args, **kwargs) -> None: ...
