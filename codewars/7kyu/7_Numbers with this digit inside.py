def numbers_with_digit_inside(x, d):
    a, b, c = 0, 0, -1
    for i in range(1, x + 1):
        if str(d) in str(i):
            a += 1
            b += i
            if c == -1:
                c = 1
            c *= i
    if c == -1:
        c = 0
    return [a, b, c]