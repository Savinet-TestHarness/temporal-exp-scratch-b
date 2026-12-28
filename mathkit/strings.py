"""String helpers."""


def truncate(text, width):
    """Truncate text to a maximum width, appending '...' if truncated.

    Returns text unchanged if len(text) <= width. Otherwise returns the first
    (width-3) characters followed by '...', so the result has exactly width
    characters. Raises ValueError if width < 3.
    """
    if width < 3:
        raise ValueError("width must be at least 3")
    if len(text) <= width:
        return text
    return text[:width - 3] + "..."
