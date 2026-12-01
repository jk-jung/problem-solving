def sponge_meme(s):
    return ''.join(x.lower() if i % 2 else x.upper() for i, x in enumerate(s)) 