from typing import Optional

def checked_access(L: list[int], idx: int) -> Optional[int]:
    test = idx >= 0 and idx < len(L)   # What is the value of test on each call?
                                       # For checked_access([1, 0, 1], 9), test is False.
                                       # For checked_access([1, 0, 1], 2), test is True.
                                       # What is this check preventing?
                                       # It prevents trying to access an index that is outside the valid range of the list.
    if test:
        return L[idx]
    else:
        return None

first = checked_access([1, 0, 1], 9)   # What is the value of first? None
second = checked_access([1, 0, 1], 2)  # What is the value of second? 1
print()



