def distances_from_average(a):
    m = sum(a) / len(a)
    return [round(m - x, 2) for x in a]