from fipy.terms.transientTerm import *
from fipy.terms.diffusionTerm import *
from fipy.terms.explicitDiffusionTerm import *
from fipy.terms.implicitDiffusionTerm import *
from fipy.terms.implicitSourceTerm import *
from fipy.terms.residualTerm import *
from fipy.terms.centralDiffConvectionTerm import *
from fipy.terms.explicitUpwindConvectionTerm import *
from fipy.terms.exponentialConvectionTerm import *
from fipy.terms.hybridConvectionTerm import *
from fipy.terms.powerLawConvectionTerm import *
from fipy.terms.upwindConvectionTerm import *
from fipy.terms.vanLeerConvectionTerm import *
from fipy.terms.firstOrderAdvectionTerm import *
from fipy.terms.advectionTerm import *

__docformat__: str

class ExplicitVariableError(Exception):
    def __init__(self, s: str = 'Terms with explicit Variables cannot mix with Terms with implicit Variables.') -> None: ...

class TermMultiplyError(Exception):
    def __init__(self, s: str = 'Must multiply terms by int or float.') -> None: ...

class AbstractBaseClassError(NotImplementedError):
    def __init__(self, s: str = "can't instantiate abstract base class") -> None: ...

class VectorCoeffError(TypeError):
    def __init__(self, s: str = 'The coefficient must be a vector value.') -> None: ...

class SolutionVariableNumberError(Exception):
    def __init__(self, s: str = 'Different number of solution variables and equations.') -> None: ...

class SolutionVariableRequiredError(Exception):
    def __init__(self, s: str = 'The solution variable needs to be specified.') -> None: ...

class IncorrectSolutionVariable(Exception):
    def __init__(self, s: str = 'The solution variable is incorrect.') -> None: ...

class TransientTermError(Exception):
    def __init__(self, s: str = 'The equation requires a TransientTerm with explicit convection.') -> None: ...
ConvectionTerm = PowerLawConvectionTerm
