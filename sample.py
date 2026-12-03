"""Small utility functions for exercising a bug-fixing workflow."""


def average(values: list[float]) -> float:
    """Return the arithmetic mean of a non-empty list of numbers."""
    return sum(values) / len(values)


def normalize_username(username: str) -> str:
    """Return a username with surrounding whitespace removed and lowercase letters."""
    return username.strip().lower()


def chunked(items: list[object], size: int) -> list[list[object]]:
    """Split items into consecutive lists of at most size elements."""
    if size <= 0:
        raise ValueError("size must be positive")

    return [items[index:index + size] for index in range(0, len(items), size)]


def is_sorted(values: list[int]) -> bool:
    """Return whether values are in non-decreasing order."""
    return all(values[index] <= values[index + 1] for index in range(len(values) - 1))


def total_with_tax(prices: list[float], tax_rate: float) -> float:
    """Return the total price after applying tax_rate (for example, 0.1 for 10%)."""
    return sum(prices) * (1 + tax_rate)
