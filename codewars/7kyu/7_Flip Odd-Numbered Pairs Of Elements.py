def flip_pairs(a):
    a = [a[i:i+2][::(-1 if i % 4 == 0 else 1)] for i in range(0, len(a), 2)]
    return sum(a, [])