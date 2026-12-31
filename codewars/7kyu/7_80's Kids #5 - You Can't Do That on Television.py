def bucket_of(s):
    s = s.lower()
    a = any(x in s for x in ("water", "wet", "wash"))
    b = any(x in s for x in ("i don't know", "slime"))
    if a and b:
        return "sludge"
    if a:
        return "water"
    if b:
        return "slime"
    return "air"