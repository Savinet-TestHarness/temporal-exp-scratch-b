"""String helpers."""


def normalize_space(text):
    """Collapse runs of whitespace into single spaces and strip the ends."""
    return " ".join(text.split())


def truncate(text, width):
    """Truncate text to width characters, adding '...' if needed.

    Returns text unchanged if len(text) <= width.
    Otherwise returns first width-3 characters followed by '...' (exactly width chars total).
    Raises ValueError if width < 3.
    """
    if width < 3:
        raise ValueError("width must be at least 3")
    if len(text) <= width:
        return text
    return text[:width - 3] + "..."
