from sympy import *
x, y, z, t = symbols('x y z t')
k, m, n = symbols('k m n', integer=True)
f, g, h = symbols('f g h', cls=Function)
init_printing(use_latex=False)

tau = symbols("tau", real = True)
tau

E1vec, E2vec = Matrix([1, 0]), Matrix([0, 1])
E1vec, E2vec

state = (E1vec * exp(tau * I) + E2vec * exp(-tau * I)) / sqrt(2)
state

from sympy_qm import *

ct(state) * pauli_x * state
ct(state) * pauli_y * state
ct(state) * pauli_z * state
