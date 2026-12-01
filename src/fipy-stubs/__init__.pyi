from fipy.boundaryConditions import *
from fipy.meshes import *
from fipy.solvers import *
from fipy.terms import *
from fipy.tools import *
from fipy.variables import *
from fipy.viewers import *
from fipy import (
    boundaryConditions as boundaryConditions,
    meshes as meshes,
    solvers as solvers,
    terms as terms,
    tools as tools,
    variables as variables,
    viewers as viewers,
)
from fipy.tools import parallelComm as parallelComm
from fipy.tools.logging import environment as environment

__docformat__: str
__version__: str

def input_original(prompt: object = "", /) -> str: ...

# In parallel, FiPy replaces input with a function that reads on
# processor 0 only. In serial, input is the built-in function.
def input(prompt: object = "", /) -> str: ...
def doctest_raw_input(prompt: str) -> str: ...

# test runs the tests of FiPy. The arguments go to the test command.
def test(*args: object, **kwargs: object) -> None: ...
