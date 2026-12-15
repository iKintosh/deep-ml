def distance(a, b):
    # a, b: points as lists, e.g. [0, 0] and [3, 4]
    # return how far apart they are
    s = 0
    for i, j in zip(a,b):
        s += (i - j) ** 2

    return s**(1/2)
