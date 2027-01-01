def find_spaceship(a):
    a = a.split('\n')
    for i, y in enumerate(a):
        for j, x in enumerate(a[i]):
            if a[i][j] == 'X':
                return [j, len(a) - i - 1]
    return "Spaceship lost forever."
