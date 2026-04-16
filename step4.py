def length_sum(L: list[str]) -> int:
    if len(L) > 2:
        result = len(L[0]) + len(L[1]) + len(L[2])   # For which call below is this statement evaluated?
                                                     # The first call: length_sum(["this", "is", "the", "first", "call"])
                                                     # and what are the values being added?
                                                     # 4 + 2 + 3
    elif len(L) > 1:
        result = len(L[0]) + len(L[1])               # For which call below is this statement evaluated?
                                                     # The second call: length_sum(["second call"])
                                                     # None of the calls below evaluate this statement.
                                                     # and what are the values being added?
                                                     # None for the calls below.
    elif len(L) > 0:
        result = len(L[0])                           # For which call below is this statement evaluated?
                                                     # The second call: length_sum(["second call"])
                                                     # and what are the values being added?
                                                     # 11
    else:
        result = 0
    return result

first = length_sum(["this", "is", "the", "first", "call"])
second = length_sum(["second call"])
third = length_sum(["another", "call"])
print()