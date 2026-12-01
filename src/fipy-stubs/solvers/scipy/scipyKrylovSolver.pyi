from collections.abc import Callable

from fipy._typing import FloatArray

from .scipySolver import ScipySolver

__all__ = ["ScipyKrylovSolver"]

class ScipyKrylovSolver(ScipySolver):
    # The Krylov function of scipy.sparse.linalg. It gives the solution and
    # an info code.
    solveFnc: Callable[..., tuple[FloatArray, int]]
    actualIterations: int
