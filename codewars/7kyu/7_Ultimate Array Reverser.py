def reverse(a):
    b = ''.join(a)[::-1]
    r = []
    for x in a:
        r.append(b[:len(x)])
        b = b[len(x):]
    return r