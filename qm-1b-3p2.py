from sympy import *
x, y, z, t = symbols('x y z t')
k, m, n = symbols('k m n', integer=True)
f, g, h = symbols('f g h', cls=Function)
init_printing(use_latex=False)

theta, phi, h = symbols("theta, phi, h")
theta, phi, h

def L2(f):
    a = sin(theta) * Derivative(f, theta) 
    b = Derivative(a, theta) / sin(theta)
    c = Derivative(f, phi, phi)
    return -h**2 * (b + c)
def Lz(f):
    return - I * h * Derivative(f, phi)
L2(f), Lz(f)


state = (3 * cos(theta) ** 2 - 1) / (4 * sqrt(pi)) + sqrt(3 / pi) * cos(theta) * sin(theta) * cos(phi)
state

L2(state)
simplify(L2(state).doit())
Lz(state)
simplify(Lz(state))
