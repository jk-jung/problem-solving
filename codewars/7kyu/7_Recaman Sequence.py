def recaman(n):
    a = 0
    t = {0}
    for i in range(1, n + 1):
        a = a - i if a - i > 0 and a - i not in t else a + i
        t.add(a)
    return a