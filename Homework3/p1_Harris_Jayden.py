from numbers import Real

class NVector:
    """represent an N-dimensional vector of real numbers stored in a list"""

    def __init__(self, *args: Real | list[Real] | tuple[Real, ...]) -> None:
        """
        initializing a vector from a sequence or multiple numbers

        preconditions:
            provide one list/tuple or two or more real numbers
        postconditions:
            the elements are stored in a new independent list
        raises:
            TypeError if arguments are invalid
            ValueError if no arguments are provided
        """
        if len(args) == 0:
            raise ValueError("A vector must have at least one element")

        if len(args) == 1:
            self.elements = list(args[0])
        else:
            self.elements = list(args)

        if not all(isinstance(x, Real) for x in self.elements):
            raise TypeError("Vector elements must be real numbers")

    def __len__(self) -> int:
        """return the number of elements in the vector"""
        return len(self.elements)

    def __getitem__(self, index: int) -> Real:
        """
        returns the element at the specified index. also supports negative indexing
        raises IndexError for an invalid index
        """
        return self.elements[index]

    def __setitem__(self, index: int, value: Real) -> None:
        """
        assigning a real number to the specified index. also supports negative indexing
        raises IndexError for an invalid index
        raises TypeError if value is not a real number
        """
        if not isinstance(value, Real):
            raise TypeError("Value must be a real number")

        self.elements[index] = value

    def __str__(self) -> str:
        """return a readable string representation of the vector"""
        return str(self.elements)

    def __eq__(self, other: object) -> bool:
        """
        compares two vectors for equality

        Return True if other is an NVector with identical elements in the same order, otherwise return False.
        """
        if not isinstance(other, NVector):
            return False

        return self.elements == other.elements

    def __ne__(self, other: object) -> bool:
        """return True if two objects are not equal"""
        return not self.__eq__(other)

    def __add__(self, other: "NVector | Real") -> "NVector":
        """
        adds another vector or a scalar

        vector addition is element-wise while scalar addition applies to every element
        raises ValueError for different vector dimensions
        raises TypeError for unsupported operands
        """
        if isinstance(other, NVector):
            if len(self) != len(other):
                raise ValueError("Vectors must have the same dimension")

            return NVector([
                self[i] + other[i] for i in range(len(self))
            ])

        if isinstance(other, Real):
            return NVector([x + other for x in self.elements])

        raise TypeError("Unsupported operand for addition")

    def __radd__(self, other: Real) -> "NVector":
        """supports scalar addition when the scalar is on the left"""
        return self.__add__(other)

    def __mul__(self, other: "NVector | Real") -> Real:
        """
        multiply the vector by another vector or scalar
        vector multiplication returns the dot product while scalar multiplication returns the sum of each element multiplied by the scalar
        raises ValueError for different vector dimensions
        raises TypeError for unsupported operands
        """
        if isinstance(other, NVector):
            if len(self) != len(other):
                raise ValueError("Vectors must have the same dimension")

            return sum(
                self[i] * other[i] for i in range(len(self))
            )

        if isinstance(other, Real):
            return sum(x * other for x in self.elements)

        raise TypeError("Unsupported operand for multiplication")

    def __rmul__(self, other: Real) -> Real:
        """supports scalar multiplication when the scalar is on the left"""
        return self.__mul__(other)

    @classmethod
    def zeros(cls, n: int) -> "NVector":
        """
        creates a new NVector containing n zeros

        preconditions:
            n must be a nonnegative integer
        returns:
            a new vector with n elements, all equal to zero
        raises:
            TypeError if n is not an integer
            ValueError if n is negative
        """
        if not isinstance(n, int):
            raise TypeError("Dimension must be an integer")

        if n < 0:
            raise ValueError("Dimension cannot be negative")

        return cls([0] * n)


def testif(condition: bool, success: str, failure: str) -> None:
    """print the success message if condition is True, otherwise print failure."""
    if condition:
        print("PASS:", success)
    else:
        print("FAIL:", failure)


def main() -> None:
    """testing the NVector class and its operations."""

    #constructor using a list or tuple
    v1 = NVector([3, 0, 1, -1])
    v2 = NVector((3, 0, 1, -1))

    testif(v1 == v2, "Sequence constructor works",
           "Sequence constructor failed")

    #testing that the original list is not shared
    original = [1, 2, 3]
    v3 = NVector(original)
    original[0] = 99

    testif(v3[0] == 1, "Independent list works",
           "Independent list failed")

    #constructor with multiple arguments
    v4 = NVector(3, 0, 1, -1)

    testif(v4 == v1, "Multiple arguments work",
           "Multiple arguments failed")

    #length
    testif(len(v1) == 4, "Length works", "Length failed")

    #indexing
    testif(v1[1] == 0, "Indexing works", "Indexing failed")
    testif(v1[-2] == 1, "Negative indexing works",
           "Negative indexing failed")

    #indexed assignment
    v5 = NVector(1, 2, 3, 4)
    v5[3] = 10

    testif(v5[3] == 10, "Setitem works", "Setitem failed")

    v5[-1] = 20
    testif(v5[-1] == 20, "Negative setitem works",
           "Negative setitem failed")

    #string representation
    testif(str(v1) == "[3, 0, 1, -1]",
           "String representation works",
           "String representation failed")

    #equality and inequality
    testif(v1 == v4, "Equality works", "Equality failed")
    testif(v1 != v5, "Inequality works", "Inequality failed")
    testif(v1 != [3, 0, 1, -1],
           "Different object comparison works",
           "Different object comparison failed")

    #addition
    v6 = NVector(1, 2, 3, 4)

    testif(v1 + v6 == NVector(4, 2, 4, 3),
           "Vector addition works", "Vector addition failed")

    testif(v1 + 10 == NVector(13, 10, 11, 9),
           "Scalar addition works", "Scalar addition failed")

    testif(10 + v1 == NVector(13, 10, 11, 9),
           "Reflected addition works", "Reflected addition failed")

    #multiplication
    testif(v1 * v6 == 2,
           "Vector multiplication works",
           "Vector multiplication failed")

    testif(v1 * 2 == 6,
           "Scalar multiplication works",
           "Scalar multiplication failed")

    testif(2 * v1 == 6,
           "Reflected multiplication works",
           "Reflected multiplication failed")

    #zeros class method
    testif(NVector.zeros(4) == NVector(0, 0, 0, 0),
           "Zeros method works", "Zeros method failed")

    #exception testing
    try:
        v1[100] = 5
        testif(False, "Invalid index handled",
               "Invalid index not handled")
    except IndexError:
        testif(True, "Invalid index handled",
               "Invalid index not handled")

    try:
        result = v1 + NVector(1, 2)
        testif(False, "Dimension mismatch handled",
               "Dimension mismatch not handled")
    except ValueError:
        testif(True, "Dimension mismatch handled",
               "Dimension mismatch not handled")


if __name__ == "__main__":
    main()
