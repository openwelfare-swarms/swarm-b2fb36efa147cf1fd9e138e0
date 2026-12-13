def mean(data):
    """Return the arithmetic mean of a non-empty sequence of numbers.

    >>> mean([1, 2, 3, 4])
    2.5
    >>> mean([5])
    5.0
    >>> mean([])
    Traceback (most recent call last):
    ...
    ValueError: mean requires at least one data point
    """
    data = list(data)
    if not data:
        raise ValueError("mean requires at least one data point")
    return sum(data) / len(data)
