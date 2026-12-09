def get_closed_tank_ids(s):
    def g(x):
        M, T, E = [y == '1' for y in x[:3]]
        return (not T and not E) or (not M and T) or E

    def f(x):
        return int(x[3:], 2)
    return [f(x) for x in s if g(x)]
