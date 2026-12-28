"""List helpers."""


def window(items, size):
    """Return all consecutive windows of length size as a list of tuples."""
    if size < 1:
        raise ValueError("size must be at least 1")
    if size > len(items):
        return []
    return [tuple(items[i:i+size]) for i in range(len(items) - size + 1)]


def flatten(nested):
    """Flatten a list of iterables into a single list.

    Takes a list where each element is itself iterable (but not a string)
    and returns a single flat list containing all elements.
    Strings are treated as atomic values, not iterable sequences.
    """
    result = []
    for item in nested:
        if isinstance(item, str):
            result.append(item)
        else:
            try:
                result.extend(item)
            except TypeError:
                result.append(item)
    return result
