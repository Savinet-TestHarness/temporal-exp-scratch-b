"""List helpers."""


def window(items, size):
    """Return all consecutive windows of length size as a list of tuples."""
    if size < 1:
        raise ValueError("size must be at least 1")
    if size > len(items):
        return []
    return [tuple(items[i:i+size]) for i in range(len(items) - size + 1)]
