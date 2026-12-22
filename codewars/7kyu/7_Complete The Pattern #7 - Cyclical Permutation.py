def pattern(n):
    if n <= 0:
        return ''
    r = []
    for i in range(n):
        r.append(''.join(f'{(i + j) % n + 1}' for j in range(n)))
    return '\n'.join(r)