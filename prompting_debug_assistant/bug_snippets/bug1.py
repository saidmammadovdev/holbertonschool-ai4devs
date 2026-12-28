def last_n_items(items, n):
    """Return the last n items of a list."""
    start = len(items) - n - 1
    return items[start:]


if __name__ == "__main__":
    numbers = [1, 2, 3, 4, 5]
    print(last_n_items(numbers, 3))
    print(last_n_items(numbers, 5))
