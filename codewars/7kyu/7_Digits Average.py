def digits_average(x):
    while len(x := str(x)) > 1:
        x = int(''.join(str((int(a) + int(b) + 1) // 2) for a, b in zip(x, x[1:])))
    return int(x)