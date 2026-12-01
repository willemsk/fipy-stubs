import types
from collections.abc import Callable

from typing_extensions import Self

class Timer:
    timer: Callable[[], int]
    start_time: int
    stop_time: int
    running: bool
    def __init__(self, timer: Callable[[], int] | None = None) -> None: ...
    @staticmethod
    def clock_ns() -> int: ...
    @property
    def elapsed(self) -> int: ...
    def __enter__(self) -> Self: ...
    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_value: BaseException | None,
        traceback: types.TracebackType | None,
    ) -> bool: ...
