import sympy

def poisson_bracket(F, G, q_vec, p_vec):

    if len(q_vec) != len(p_vec):
        raise RuntimeError(f"len(q_vec) = {len(q_vec)} != len(p_vec) = {len(p_vec)}")

    N = len(q_vec)
    temp = 0
    for i in range(N):
        temp += sympy.Derivative(F, q_vec[i]) * sympy.Derivative(G, p_vec[i])
        temp -= sympy.Derivative(F, p_vec[i]) * sympy.Derivative(G, q_vec[i])
    return sympy.simplify(temp)

