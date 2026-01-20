from sympy import *
x, y, z, t = symbols('x y z t', real=True)
k, m, n = symbols('k m n', integer=True, zero=False)
f, g, h = symbols('f g h', cls=Function)
init_printing(use_latex=False)

from sympy_qm import *

a, h, m, E = symbols("a, h, m, E", real=True)

state = sqrt(2 / a) * sin( n * pi * ( x - a / 2) / a) *exp(-I * E * t / h)
state

Integral(x * conjugate(state) * state, (x, -a/2, a/2)).doit()
simplify(Integral(x**2 * conjugate(state) * state, (x, -a/2, a/2)).doit())
Integral(conjugate(state) * h / I * Derivative(state, x), (x, -a/2, a/2)).doit()
simplify(Integral(conjugate(state) * (h / I)**2 * Derivative(state, x, x), (x, -a/2, a/2)).doit())


