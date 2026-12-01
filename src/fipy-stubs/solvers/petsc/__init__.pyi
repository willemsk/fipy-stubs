from .linearLUSolver import *
from .linearCGSolver import *
from .linearGMRESSolver import *
from .linearBicgSolver import *
from .linearCGSSolver import *
from .dummySolver import *
from .preconditioners import *
from . import petscConvergence as petscConvergence

DefaultSolver = LinearGMRESSolver
DefaultAsymmetricSolver = LinearGMRESSolver
DummySolver = DummySolver
GeneralSolver = DefaultSolver
