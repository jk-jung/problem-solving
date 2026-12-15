def averages(a):
    return [sum(x) / 2 for x in zip(a, a[1:])] if a else []