def pattern(n): 
    r = []
    for i in range(n):
        r.append(' ' * i + f" {(i + 1)%10}" * (n - i))
    return '\n'.join(r)