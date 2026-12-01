

"""
CountDiv - Codility Prefix Sums Lesson

Calculates the number of integers divisible by K within the inclusive range [A..B].
"""


def CountDiv(a: int, b: int, k: int) -> int:
    """
    Returns the count of integers i in [a..b] such that i % k == 0.

    Args:
        a: Lower bound of the range (0 <= a <= 2,000,000,000).
        b: Upper bound of the range (a <= b <= 2,000,000,000).
        k: Divisor (1 <= k <= 2,000,000,000).

    Returns:
        The number of multiples of k within [a, b].

    Raises:
        ValueError: If input constraints are violated.
    """
    if k <= 0:
        raise ValueError("Divisor k must be a positive integer.")
    if a > b:
        raise ValueError("Lower bound a must be less than or equal to upper bound b.")

    # Number of multiples of k in [0..b] minus multiples in [0..a-1].
    # Note: In Python, (-1) // k evaluates to -1 for any k >= 1,
    # which properly accounts for 0 being divisible by k when a == 0.
    return (b // k) - ((a - 1) // k)


if __name__ == "__main__":
    # Basic test suite
    result =  CountDiv(6, 11, 2) == 3       # Example case: 6, 8, 10
    print(result) 