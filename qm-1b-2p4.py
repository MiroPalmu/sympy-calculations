from sympy import *
x, y, z, t = symbols('x y z t')
k, m, n = symbols('k m n', integer=True)
f, g, h = symbols('f g h', cls=Function)
init_printing(use_latex=False)

i1, i2, i3, j1, j2, j3 = symbols("i_1 i_2 i_3 j_1 j_2 j_3 ")
i1, i2, i3, j1, j2, j3

Mi = Matrix([[i3, i1 - I * i2], [i1 + I * i2,-i3]])
Mj = Matrix([[j3, j1 - I * j2], [j1 + I * j2,-j3]])
Mi, Mj

simplify(Mi * Mj)
