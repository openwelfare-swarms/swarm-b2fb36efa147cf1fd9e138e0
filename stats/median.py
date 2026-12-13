def median(data):
    """Return the median of a non-empty sequence of numbers.

    >>> median([3, 1, 2])
    2
    >>> median([4, 1, 3, 2])
    2.5
    >>> median([])
    Traceback (most recent call last):
    ...
    ValueError: median() arg is empty
    """
    values = sorted(data)
    n = len(values)
    if n == 0:
        raise ValueError("median() arg is empty")
    mid = n // 2
    if n % 2:
        return values[mid]
    return (values[mid - 1] + values[mid]) / 2
