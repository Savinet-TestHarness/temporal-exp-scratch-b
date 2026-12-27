# mathkit API

## mathkit.numbers

- `mean(values)`: arithmetic mean of a non-empty sequence.

## mathkit.lists

- `window(items, size)`: return all consecutive windows of length `size` as a list of tuples; returns `[]` if `size > len(items)`; raises `ValueError` if `size < 1`.
