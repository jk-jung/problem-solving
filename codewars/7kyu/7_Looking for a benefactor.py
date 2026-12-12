from math import ceil
def new_avg(a, b):
    c = ceil(b * (len(a) + 1) - sum(a))
    assert c > 0
    return c