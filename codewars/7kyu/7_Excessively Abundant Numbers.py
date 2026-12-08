def abundant_number(n):
    return n < sum([x for x in range(1, n) if n % x == 0])