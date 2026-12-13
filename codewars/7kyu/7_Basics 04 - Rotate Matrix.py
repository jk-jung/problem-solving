def rotate_matrix(a):
    n, m = len(a), len(a[0])
    return [
        [a[i][m - j - 1] for i in range(n)]
        for j in range(m)
    ]