import math
def spread(values):
    # values: a list of numbers
    # return how spread out they are (0 if all the same)
    gap = sum(values)/len(values)
    return (sum((x-gap) ** 2 for x in values)/len(values))**0.5