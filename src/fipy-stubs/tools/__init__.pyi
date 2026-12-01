from fipy.tools.numerix import *
from .dimensions.physicalField import PhysicalField as PhysicalField
from _typeshed import Incomplete
from fipy.solvers import parallelComm as parallelComm, serialComm as serialComm
from fipy.tools import dump as dump, numerix as numerix, vector as vector
from fipy.tools.sharedtempfile import SharedTemporaryFile as SharedTemporaryFile

__all__ = ['serialComm', 'parallelComm', 'dump', 'numerix', 'vector', 'PhysicalField', 'serial', 'parallel', 'SharedTemporaryFile']

serial: Incomplete
parallel: Incomplete

class FiPyDeprecationWarning(DeprectationWarning): ...
