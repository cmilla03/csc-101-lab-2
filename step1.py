def smallest(n: float, m: float) -> float:
    if n < m:
        return n        # For which calls below is this statement evaluated? None of the calls below.
    else:
        return m

first = smallest(3, 2)      # What is the value of first? 2
second = smallest(2, 2)     # What is the value of second? 2
                            # Is this a reasonable result? Why or why not?
                            # Yes. Since both inputs are equal, returning 2 is reasonable because 2 is the smallest value.
print()

