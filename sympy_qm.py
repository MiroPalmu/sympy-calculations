from sympy import *

def ct(v):
    return conjugate(v).T

def norm_squared(v):
    return (ct(v) * v)[0, 0]

def normalized(v):
    return v / sqrt(norm_squared(v))

def normalised_eigenvects(M):
    return [normalized(v) for _, _, vecs in M.eigenvects() for v in vecs]

def change_of_basis(v, basis):
    return [((ct(v) * b)[0, 0], b) for b in basis]

def uncertainty(state, operator):
    a = ct(state) * operator * operator * state
    b = ct(state) * operator * state
    return sqrt(a - b**2)

pauli_x, pauli_y, pauli_z = ( Matrix([[1, 0], [0, 1]]),
                              Matrix([[0, -I], [I, 0]]),
                              Matrix([[1, 0], [0, -1]]) )
