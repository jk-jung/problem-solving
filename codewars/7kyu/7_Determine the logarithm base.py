from math import e, log

def determine_base(f):
    return e ** (log(e) / f(e))