import math
import turtle


def testif(condition: bool, success: str, failure: str) -> None:
    """Print the result of a unit test."""
    if condition:
        print("PASS:", success)
    else:
        print("FAIL:", failure)


#recursive Leaf

def leaf_branch(level: int, length: float) -> None:
    """draw a recursive branching structure using turtle.

    Args:
        level: Remaining recursion depth.
        length: Length of the current branch.

    Preconditions:
        level >= 0 and length > 0.

    Postconditions:
        Turtle returns to its original position and heading.
    """
    if level == 0:
        return

    turtle.forward(length)

    turtle.left(35)
    leaf_branch(level - 1, length * 0.65)

    turtle.right(70)
    leaf_branch(level - 1, length * 0.65)

    turtle.left(35)
    turtle.backward(length)


def draw_leaf_straight(level: int, length: float) -> None:
    """Draw a vertically oriented recursive leaf.

    Args:
        level: Number of recursive branching levels.
        length: Length of the lower stem.

    Preconditions:
        level >= 1 and length > 0.
    """
    if level < 1 or length <= 0:
        raise ValueError("Level and length must be positive")

    turtle.reset()
    turtle.speed(0)
    turtle.hideturtle()
    turtle.delay(0)

    turtle.penup()
    turtle.goto(0, -250)
    turtle.setheading(90)
    turtle.pendown()

    leaf_branch(level, length)

    turtle.update()

#b: recursive base conversion

def strB(n: int, base: int = 10) -> str:
    """Convert a nonnegative integer to another base recursively.

    Args:
        n: Nonnegative integer to convert.
        base: Target base, between 2 and 26.

    Returns:
        String representation of n in the specified base.

    Raises:
        TypeError: If n or base is not an integer.
        ValueError: If n is negative or base is invalid.
    """
    if type(n) is not int or type(base) is not int:
        raise TypeError("n and base must be integers")

    if n < 0:
        raise ValueError("n must be nonnegative")

    if base < 2 or base > 26:
        raise ValueError("Base must be between 2 and 26")

    digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    if n < base:
        return digits[n]

    return strB(n // base, base) + digits[n % base]


def test_strB() -> None:
    """Run four unit tests for recursive base conversion."""
    print("\nTesting strB:")

    testif(strB(0) == "0",
           "Zero conversion works",
           "Zero conversion failed")

    testif(strB(100, 2) == "1100100",
           "Binary conversion works",
           "Binary conversion failed")

    testif(strB(1234, 16) == "4D2",
           "Hexadecimal conversion works",
           "Hexadecimal conversion failed")

    testif(strB(123456789, 26) == "AA44A1",
           "Base 26 conversion works",
           "Base 26 conversion failed")


#c: memoized binomial coefficient

def Cnk_m(n: int, k: int,
          memo: dict[tuple[int, int], int] | None = None) -> int:
    """Calculate the binomial coefficient recursively with memoization.

    Args:
        n: Total number of items.
        k: Number of items selected.
        memo: Dictionary storing previously calculated results.

    Returns:
        The binomial coefficient n choose k.

    Preconditions:
        0 <= k <= n.

    Raises:
        TypeError: If n or k is not an integer.
        ValueError: If n or k is outside the valid range.
    """
    if type(n) is not int or type(k) is not int:
        raise TypeError("n and k must be integers")

    if n < 0 or k < 0 or k > n:
        raise ValueError("Must satisfy 0 <= k <= n")

    if memo is None:
        memo = {}

    if k == 0 or k == n:
        return 1

    if (n, k) in memo:
        return memo[(n, k)]

    result = (
        Cnk_m(n - 1, k - 1, memo)
        + Cnk_m(n - 1, k, memo)
    )

    memo[(n, k)] = result

    return result


def run_Cnk() -> None:
    """Display binomial coefficients for several input values."""
    print("\nBinomial Coefficient Results:")

    values = [(5, 2), (10, 3), (20, 10), (30, 15), (50, 25)]

    for n, k in values:
        print(f"C({n}, {k}) = {Cnk_m(n, k)}")


def test_Cnk_m() -> None:
    """Run four unit tests for memoized binomial coefficients."""
    print("\nTesting Cnk_m:")

    testif(Cnk_m(5, 2) == 10,
           "C(5, 2) works",
           "C(5, 2) failed")

    testif(Cnk_m(10, 3) == 120,
           "C(10, 3) works",
           "C(10, 3) failed")

    testif(Cnk_m(20, 10) == 184756,
           "C(20, 10) works",
           "C(20, 10) failed")

    testif(Cnk_m(30, 15) == 155117520,
           "C(30, 15) works",
           "C(30, 15) failed")


#d: recursive making pairs

def make_pairs(seq1: list, seq2: list,
               accumulator: list[tuple] | None = None,
               index: int = 0) -> list[tuple]:
    """Create matching pairs from two lists recursively.

    Args:
        seq1: First list of values.
        seq2: Second list of values.
        accumulator: List used to collect matching pairs.
        index: Current position in both lists.

    Returns:
        List of tuples containing corresponding elements.

    Postconditions:
        Stops when the shorter list is exhausted.
        Original input lists remain unchanged.
    """
    if accumulator is None:
        accumulator = []

    if index >= len(seq1) or index >= len(seq2):
        return accumulator

    accumulator.append((seq1[index], seq2[index]))

    return make_pairs(seq1, seq2, accumulator, index + 1)


def test_make_pairs() -> None:
    """Run five unit tests for recursive list pairing."""
    print("\nTesting make_pairs:")

    testif(make_pairs([1, 2, 3], [4, 5, 6])
           == [(1, 4), (2, 5), (3, 6)],
           "Equal length lists work",
           "Equal length lists failed")

    testif(make_pairs([1, 2, 3], [4, 5])
           == [(1, 4), (2, 5)],
           "Shorter second list works",
           "Shorter second list failed")

    testif(make_pairs([1, 2], [4, 5, 6])
           == [(1, 4), (2, 5)],
           "Shorter first list works",
           "Shorter first list failed")

    testif(make_pairs([], [4, 5, 6]) == [],
           "Empty first list works",
           "Empty first list failed")

    testif(make_pairs([1, 2, 3], []) == [],
           "Empty second list works",
           "Empty second list failed")


def main() -> None:
    """Demonstrate recursive functions and execute unit tests."""

    test_strB()
    test_Cnk_m()
    test_make_pairs()

    print("\nBase Conversion Examples:")
    print("255 in base 16:", strB(255, 16))
    print("42 in base 2:", strB(42, 2))
    print("500 in base 8:", strB(500, 8))

    run_Cnk()

    print("\nMaking Pairs Examples:")
    print(make_pairs([1, 2, 3], [4, 5, 6]))
    print(make_pairs(["A", "B", "C"], [10, 20]))

    draw_leaf_straight(6, 120)
    turtle.done()


if __name__ == "__main__":
    main()