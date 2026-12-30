"""List helpers."""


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
