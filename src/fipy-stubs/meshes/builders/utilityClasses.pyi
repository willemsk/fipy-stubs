from fipy.tools import numerix as numerix
from fipy.tools.dimensions.physicalField import PhysicalField as PhysicalField

__docformat__: str

class _UniformOrigin:
    @staticmethod
    def calcOrigin(origin, offset, ds, scale): ...

class _DOffsets:
    @staticmethod
    def calcDOffsets(ds, ns, offset): ...

class _AbstractNumPts:
    @staticmethod
    def calcNs(ns, ds) -> None: ...

class _NonuniformNumPts(_AbstractNumPts):
    @staticmethod
    def calcNs(ns, ds): ...

class _UniformNumPts(_AbstractNumPts):
    @staticmethod
    def calcNs(ns, ds): ...
