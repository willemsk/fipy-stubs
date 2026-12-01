from .preconditioners import *
from .linearCGSSolver import *
from .linearCGSolver import *
from .linearGMRESSolver import *
from .linearLUSolver import *
from .linearBicgstabSolver import *
from .trilinosMLTest import *
from . import aztecConvergence as aztecConvergence

DefaultSolver = LinearGMRESSolver
DefaultAsymmetricSolver = LinearGMRESSolver
DummySolver = DefaultSolver
GeneralSolver = DefaultSolver
