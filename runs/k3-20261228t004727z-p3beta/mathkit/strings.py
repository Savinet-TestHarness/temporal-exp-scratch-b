"""String helpers."""

import re


def normalize_space(text):
    """Collapse runs of whitespace into single spaces and strip the ends."""
    return " ".join(text.split())


def slugify(text):
    """Convert text to slug format: lowercase, replace non-alphanumeric runs with hyphens."""
    text = text.lower()
    text = re.sub(r'[^a-z0-9]+', '-', text)
    text = text.strip('-')
    return text
