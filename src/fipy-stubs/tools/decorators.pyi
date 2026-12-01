from collections.abc import Callable
from typing import ParamSpec, TypeVar, overload

__all__ = ["deprecate"]

_P = ParamSpec("_P")
_R = TypeVar("_R")

class _Deprecate:
    old_name: str | None
    new_name: str | None
    old_string: str
    new_string: str
    message: str | None
    version: str
    def __init__(
        self,
        old_name: str | None = None,
        new_name: str | None = None,
        message: str | None = None,
        old_string: str = ":func:`%s` is deprecated",
        new_string: str = "use :func:`%s` instead",
        version: str = "UNKNOWN",
    ) -> None: ...
    def old_name_from_func(self, func: Callable[..., object]) -> str: ...
    def new_name_old_name(self, old_name: str) -> str | None: ...
    def __call__(self, func: Callable[_P, _R], *args: object, **kwargs: object) -> Callable[_P, _R]: ...

# With a function as first argument, deprecate gives the wrapped function.
# Without arguments, it gives a decorator.
@overload
def deprecate(
    func: Callable[_P, _R],
    /,
    old_name: str | None = None,
    new_name: str | None = None,
    message: str | None = None,
    old_string: str = ...,
    new_string: str = ...,
    version: str = ...,
) -> Callable[_P, _R]: ...
@overload
def deprecate(
    *,
    old_name: str | None = None,
    new_name: str | None = None,
    message: str | None = None,
    old_string: str = ...,
    new_string: str = ...,
    version: str = ...,
) -> _Deprecate: ...
