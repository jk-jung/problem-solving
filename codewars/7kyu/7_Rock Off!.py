def solve(a, b):
    A, B = 0, 0
    for x, y in zip(a, b):
        if x < y:
            B += 1
        if x > y:
            A += 1
    s = f"{A}, {B}: "
    if A == B:
        return s + 'that looks like a "draw"! Rock on!'
    return s + ('Alice made "Kurt" proud!' if A > B else 'Bob made "Jeff" proud!')
