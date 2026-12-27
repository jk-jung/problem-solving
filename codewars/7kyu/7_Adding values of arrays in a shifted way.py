def sum_arrays(a, s):
    r = []
    for i in range(len(a)):
        for j, x in enumerate(a[i]):
            k = i * s + j
            if k >= len(r):
                r.append(0)
            r[k] += a[i][j]
    return r
