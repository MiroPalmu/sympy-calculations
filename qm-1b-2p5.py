from sympy import *
x, y, z, t = symbols('x y z t')
k, m, n = symbols('k m n', integer=True)
f, g, h = symbols('f g h', cls=Function)
init_printing(use_latex=False)

A, B, h = symbols("A, B, h", real = True)
A, B, h 

from sympy_qm import *

Q = (A * pauli_y + B * pauli_z) * h / 2
Q

Q.eigenvects()
q1, q2 = (simplify(v) for v in normalised_eigenvects(Q))
q1, q2
[simplify(norm_squared(v)) for _, _, vecs in Q.eigenvects() for v in vecs]

yp = Matrix([1, I])/sqrt(2)
qtilde2 = Matrix([I * (-B - sqrt(A**2 + B**2)) / A, 1])
yp, qtilde2

ct(yp) * qtilde2
