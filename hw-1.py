from sympy import *
x, y, z, t = symbols('x y z t')
k, m, n = symbols('k m n', integer=True)
f, g, h = symbols('f g h', cls=Function)
init_printing(use_latex=False)

q1, q2, p1, p2 = symbols("q_1, q_2, p_1, p_2")

A = q1 * p2 - q2 * p1
A

r = sqrt(q1**2 + q2**2)
mu = symbols("mu")
B = q1*p2**2 - q2*p1*p2 - mu * q1 / r
B

import mekja
import importlib
importlib.reload(mekja)

mekja.poisson_bracket(A, B, [q1, q2], [p1, p2])

Derivative(cot(x), x).doit()
