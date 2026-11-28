def alpha_seq(s):
    return ','.join([(x * (ord(x) - ord('a') + 1)).title() for x in sorted(s.lower())])