def boba_drunk(a, b):
    r = 0
    for i, x in enumerate(b):
        if a - i >= x:
            r += 1
        else:
            break
    return r