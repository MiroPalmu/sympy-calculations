from sympy import *
x, y, z, t = symbols('x y z t')
k, m, n = symbols('k m n', integer=True)
f, g, h = symbols('f g h', cls=Function)
init_printing(use_latex=False)

pauli_x, pauli_y, pauli_z = ( Matrix([[1, 0], [0, 1]]),
                              Matrix([[0, -I], [I, 0]]),
                              Matrix([[1, 0], [0, -1]]) )
pauli_x, pauli_y, pauli_z

mu, B = symbols("mu, B")
mu, B

H1, H2 = (-mu * B * pauli_z, -mu * B * pauli_y)
H1, H2

exec(open("/home/miro/ps/scripts/sympy_qm.py").read())

E1, E2 = normalised_eigenvects(H1)
E1, E2
H1.eigenvects() 

state0 = 1 / sqrt(2) * (Matrix([1, 0]) + Matrix([0, 1]))
state0

tau = symbols("tau", real = True)
state_T = (exp(tau * I) * E1 + exp(-tau * I) * E2) / sqrt(2)
tau, state_T

epsilon1, epsilon2 = normalised_eigenvects(H2)
epsilon1, epsilon2
H2.eigenvects()

ct(epsilon1) * state_T, ct(epsilon2) * state_T

state2T = exp(3 * tau * I) / 2 * ((I + exp(-2 * I * tau)) * epsilon1
    + (-I + exp(-2 * tau * I)) * epsilon2)
state2T = simplify(state2T)
state2T 

(ct(state0) * state2T)[0, 0]
