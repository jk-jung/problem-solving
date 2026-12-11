from itertools import combinations
def solve(s,k):
    s = [x for x in s.split(' ')]
    return sum([(int(a + b) % k == 0) + (int(b + a) % k == 0) for a, b in combinations(s, 2)])
        
    