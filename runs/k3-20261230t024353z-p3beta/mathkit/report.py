"""Small report helpers."""


def bullet_list(items):
    """Render items as a markdown bullet list."""
    return "\n".join(f"- {item}" for item in items)


def title_case_table(titles):
    """Render titles as a markdown table in title case."""
    rows = ["| Title |", "|---|"]
    rows.extend(f"| {title.title()} |" for title in titles)
    return "\n".join(rows)
