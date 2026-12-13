"""Mode of a sequence."""


def mode(data):
    """Return the most common value; ties go to the first seen.

    >>> mode([1, 2, 2, 3])
    2
    >>> mode(["b", "a", "a", "b"])
    'b'
    >>> mode([])
    Traceback (most recent call last):
    ...
    ValueError: mode() arg is an empty sequence
    """
    counts = {}
    for x in data:
        counts[x] = counts.get(x, 0) + 1
    if not counts:
        raise ValueError("mode() arg is an empty sequence")
    return max(counts, key=counts.get)
