def remove_rotten(s):
    return [x.replace('rotten', '').lower() for x in s or []]