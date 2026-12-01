from .preconditioners import *
from .linearCGSSolver import *
from .linearGMRESSolver import *
from .linearBicgstabSolver import *
from .linearLUSolver import *
from .linearCGSolver import *
from . import scipyConvergence as scipyConvergence

DefaultSolver = LinearLUSolver
DefaultAsymmetricSolver = LinearLUSolver
DummySolver = LinearGMRESSolver
GeneralSolver = LinearLUSolver
