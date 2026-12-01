from _typeshed import Incomplete
from fipy.solvers.scipy.scipyKrylovSolver import ScipyKrylovSolver

__all__ = ['LinearCGSolver', 'LinearPCGSolver']

class LinearCGSolver(ScipyKrylovSolver):
    solveFnc: Incomplete
LinearPCGSolver = LinearCGSolver
