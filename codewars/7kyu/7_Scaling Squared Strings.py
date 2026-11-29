def scale(s, k, v):
    return '\n'.join(['\n'.join([''.join(x * k for x in t)] * v) for t in s.split('\n')]).strip()