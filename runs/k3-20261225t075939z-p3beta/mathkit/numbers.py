"""Number helpers. Every public function here must be documented in API.md."""


def mean(values):
    """Arithmetic mean of a non-empty sequence."""
    values = list(values)
    if not values:
        raise ValueError("mean of empty sequence")
    return sum(values) / len(values)


def variance(values):
    """Population variance: mean of squared deviations from mean(values)."""
    values = list(values)
    if not values:
        raise ValueError("variance of empty sequence")
    m = mean(values)
    return sum((x - m) ** 2 for x in values) / len(values)
