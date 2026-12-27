"""List helpers. Every public function here must be documented in API.md."""


def window(items, size):
    """Return all consecutive windows of length `size` as a list of tuples.

    Returns [] if size > len(items).
    Raises ValueError if size < 1.
    """
    if size < 1:
        raise ValueError("window size must be at least 1")

    items = list(items)
    if size > len(items):
        return []

    return [tuple(items[i:i+size]) for i in range(len(items) - size + 1)]
