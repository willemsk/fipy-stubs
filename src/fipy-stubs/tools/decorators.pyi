from _typeshed import Incomplete

__all__ = ['deprecate']

class _Deprecate:
    old_name: Incomplete
    new_name: Incomplete
    old_string: Incomplete
    new_string: Incomplete
    message: Incomplete
    version: Incomplete
    def __init__(self, old_name=None, new_name=None, message=None, old_string: str = ':func:`%s` is deprecated', new_string: str = 'use :func:`%s` instead', version: str = 'UNKNOWN') -> None: ...
    def old_name_from_func(self, func): ...
    def new_name_old_name(self, old_name): ...
    def __call__(self, func, *args, **kwargs): ...

def deprecate(*args, **kwargs): ...
