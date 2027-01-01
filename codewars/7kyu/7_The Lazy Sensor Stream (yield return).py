def get_valid_readings(a):
    for x in a:
        if x > 0:
            yield x
