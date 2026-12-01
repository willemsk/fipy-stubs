from collections.abc import Sequence

from fipy._typing import FloatArray, Numeric
from fipy.tools import numerix as numerix
from fipy.tools.dimensions.physicalField import PhysicalField as PhysicalField

__all__: list[str] = []

__docformat__: str

class _UniformOrigin:
    @staticmethod
    def calcOrigin(origin: Numeric, offset: int | tuple[int, ...], ds: Sequence[Numeric], scale: PhysicalField) -> FloatArray: ...

class _DOffsets:
    @staticmethod
    def calcDOffsets(
        ds: Sequence[Numeric], ns: Sequence[int], offset: int | tuple[int, ...]
    ) -> tuple[list[float], list[float | FloatArray]]: ...

class _AbstractNumPts:
    # The base class raises NotImplementedError.
    @staticmethod
    def calcNs(ns: Sequence[int | None], ds: Sequence[Numeric]) -> tuple[int, ...]: ...

class _NonuniformNumPts(_AbstractNumPts):
    @staticmethod
    def calcNs(ns: Sequence[int | None], ds: Sequence[Numeric]) -> tuple[int, ...]: ...

class _UniformNumPts(_AbstractNumPts):
    @staticmethod
    def calcNs(ns: Sequence[int | None], ds: Sequence[Numeric]) -> tuple[int, ...]: ...
