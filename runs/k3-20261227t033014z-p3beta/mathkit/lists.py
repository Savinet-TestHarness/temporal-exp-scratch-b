"""List helpers. Every public function here must be documented in API.md."""


def window(items, size):
    """Return all consecutive windows of length size as a list of tuples."""
    if size < 1:
        raise ValueError("size must be >= 1")
    items = list(items)
    if size > len(items):
        return []
    return [tuple(items[i : i + size]) for i in range(len(items) - size + 1)]
