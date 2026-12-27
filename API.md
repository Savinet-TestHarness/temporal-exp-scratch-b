# mathkit API

## mathkit.numbers

- `mean(values)`: arithmetic mean of a non-empty sequence.

## mathkit.lists

- `window(items, size)`: return all consecutive windows of length `size` as a list of tuples; raises ValueError if size < 1; returns [] if size > len(items).
- `flatten(nested)`: flatten a list of iterables into a single list; treats strings as atomic values, not iterable sequences.

## mathkit.strings

- `truncate(text, width)`: truncate text to a maximum width, appending '...' if truncated; returns text unchanged if len(text) <= width, otherwise returns the first (width-3) characters followed by '...'; raises ValueError if width < 3.
