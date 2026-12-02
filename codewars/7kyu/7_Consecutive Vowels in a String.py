def get_the_vowels(a):
    r = 0
    s = 'aeiou'
    for x in a:
        if x == s[r % 5]:
            r += 1
    return r