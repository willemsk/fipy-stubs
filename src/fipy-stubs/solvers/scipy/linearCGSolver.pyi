from fipy.solvers.scipy.scipyKrylovSolver import ScipyKrylovSolver

__all__ = ["LinearCGSolver", "LinearPCGSolver"]

class LinearCGSolver(ScipyKrylovSolver): ...

LinearPCGSolver = LinearCGSolver
