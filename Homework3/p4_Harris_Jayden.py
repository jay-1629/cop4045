def ed_read(filename: str, from_: int = 0, to: int = -1) -> str:
    """
    read a specified portion of a text file

    parameters:
        filename: name of the file to read
        from_: starting index (inclusive)
        to: ending index (exclusive). -1 means end of file

    returns:
        the requested portion of the file as a string.

    preconditions:
        indices must be integers.
        from_ must be nonnegative.
        to must be -1 or greater than or equal to from_

    raises:
        TypeError: if indices are not integers
        ValueError: if indices are invalid
        IndexError: if to exceeds the file length
        file I/O exceptions are passed to the caller
    """
    if type(from_) is not int or type(to) is not int:
        raise TypeError("Indices must be integers")

    if from_ < 0 or (to != -1 and to < from_):
        raise ValueError("Invalid index range")

    with open(filename, "r", encoding="utf-8") as file:
        content = file.read()

    if to > len(content):
        raise IndexError("Ending index exceeds file length")

    if to == -1:
        return content[from_:]

    return content[from_:to]


def ed_find(filename: str, search_str: str) -> list[int]:
    """
    find all occurrences of a string in a text file

    parameters:
        filename: name of the file to search.
        search_str: string to find

    returns:
        a list of starting indices of all occurrences
        returns an empty list if no matches are found

    preconditions:
        search_str must be a nonempty string

    raises:
        TypeError: if search_str is not a string
        ValueError: if search_str is empty
        file I/O exceptions are passed to the caller
    """
    if not isinstance(search_str, str):
        raise TypeError("Search value must be a string")

    if search_str == "":
        raise ValueError("Search string cannot be empty")

    with open(filename, "r", encoding="utf-8") as file:
        content = file.read()

    positions = []
    start = 0

    while True:
        index = content.find(search_str, start)

        if index == -1:
            break

        positions.append(index)
        start = index + 1

    return positions


def ed_replace(filename: str, search_str: str,
               replace_with: str, occurrence: int = -1) -> int:
    """
    replace occurrences of a string in a text file

    parameters:
        filename: name of the file to modify
        search_str: string to search for
        replace_with: replacement string
        occurrence: -1 replaces all occurrences
                    0 replaces the first, 1 the second, etc

    returns:
        Number of replacements performed

    preconditions:
        search_str must be a nonempty string
        replace_with must be a string
        occurrence must be an integer >= -1

    postconditions:
        file is updated only when a replacement is made

    raises:
        TypeError: if argument types are invalid
        ValueError: if search_str or occurrence is invalid
        file I/O exceptions are passed to the caller
    """
    if not isinstance(search_str, str):
        raise TypeError("Search value must be a string")

    if not isinstance(replace_with, str):
        raise TypeError("Replacement value must be a string")

    if search_str == "":
        raise ValueError("Search string cannot be empty")

    if type(occurrence) is not int:
        raise TypeError("Occurrence must be an integer")

    if occurrence < -1:
        raise ValueError("Occurrence must be -1 or greater")

    with open(filename, "r", encoding="utf-8") as file:
        content = file.read()

    if occurrence == -1:
        count = content.count(search_str)

        if count == 0:
            return 0

        new_content = content.replace(search_str, replace_with)

    else:
        start = 0
        index = -1

        for _ in range(occurrence + 1):
            index = content.find(search_str, start)

            if index == -1:
                return 0

            start = index + len(search_str)

        new_content = (
            content[:index]
            + replace_with
            + content[index + len(search_str):]
        )

        count = 1

    with open(filename, "w", encoding="utf-8") as file:
        file.write(new_content)

    return count


def ed_append(filename: str, string: str) -> int:
    """
    append a string to the end of a text file

    parameters:
        filename: name of the file to modify or create
        string: text to append

    returns:
        number of characters appended

    postconditions:
        creates the file if it does not exist
        existing file content is preserved

    raises:
        TypeError: If string is not a string
        file I/O exceptions are passed to the caller
    """
    if not isinstance(string, str):
        raise TypeError("Text to append must be a string")

    with open(filename, "a", encoding="utf-8") as file:
        file.write(string)

    return len(string)


def testif(condition: bool, success: str, failure: str) -> None:
    """
    print whether a test condition passes or fails

    parameters:
        condition: bolean expression being tested
        success: message displayed if the test passes
        failure: message displayed if the test fails
    """
    if condition:
        print("PASS:", success)
    else:
        print("FAIL:", failure)


def test_ed_find() -> None:
    """
    test ed_find using known text and expected positions

    creates a temporary test file and checks successfulsearches, missing strings, and overlapping matches
    """
    filename = "test_find.txt"

    with open(filename, "w", encoding="utf-8") as file:
        file.write("01234567890123456789")

    testif(
        ed_find(filename, "345") == [3, 13],
        "Find multiple occurrences works",
        "Find multiple occurrences failed"
    )

    testif(
        ed_find(filename, "356") == [],
        "Find missing string works",
        "Find missing string failed"
    )

    testif(
        ed_find(filename, "012") == [0, 10],
        "Find beginning positions works",
        "Find beginning positions failed"
    )

    with open(filename, "w", encoding="utf-8") as file:
        file.write("aaaa")

    testif(
        ed_find(filename, "aa") == [0, 1, 2],
        "Find overlapping occurrences works",
        "Find overlapping occurrences failed"
    )


def test_ed_replace() -> None:
    """
    test ed_replace using known text and expected results

    tests replacing all occurrences, replacing a specific occurrence, and handling nonexistent occurrences
    """
    filename = "test_replace.txt"

    with open(filename, "w", encoding="utf-8") as file:
        file.write("01234567890123456789")

    count = ed_replace(filename, "345", "ABCDE", 1)

    testif(
        count == 1,
        "Replace specific occurrence count works",
        "Replace specific occurrence count failed"
    )

    testif(
        ed_read(filename) == "0123456789012ABCDE6789",
        "Replace second occurrence works",
        "Replace second occurrence failed"
    )

    with open(filename, "w", encoding="utf-8") as file:
        file.write("01234567890123456789")

    count = ed_replace(filename, "345", "ABCDE")

    testif(
        count == 2,
        "Replace all occurrence count works",
        "Replace all occurrence count failed"
    )

    testif(
        ed_read(filename) == "012ABCDE6789012ABCDE6789",
        "Replace all occurrences works",
        "Replace all occurrences failed"
    )

    original = ed_read(filename)
    count = ed_replace(filename, "XYZ", "ABC")

    testif(
        count == 0 and ed_read(filename) == original,
        "Missing search leaves file unchanged",
        "Missing search test failed"
    )

    count = ed_replace(filename, "ABCDE", "XYZ", 10)

    testif(
        count == 0 and ed_read(filename) == original,
        "Invalid occurrence leaves file unchanged",
        "Invalid occurrence test failed"
    )


def main() -> None:
    """
    demonstrate all text editing functions and run unit tests.

    creates example files, performs editing operations, prints results, and executes the unit tests
    """
    filename = "file1.txt"

    #create the example file with known contents
    with open(filename, "w", encoding="utf-8") as file:
        file.write("")

    #demonstrating ed_append
    print("Appending text:")
    print("Characters written:",
          ed_append(filename, "0123456789"))
    print("Characters written:",
          ed_append(filename, "0123456789"))

    print("File content:", ed_read(filename))

    #demonstrating ed_read
    print("\nReading file:")
    print("Read positions 3 to 9:", ed_read(filename, 3, 9))
    print("Read from position 3:", ed_read(filename, 3))

    #demonstrating ed_find
    print("\nFinding strings:")
    print("Positions of '345':", ed_find(filename, "345"))
    print("Positions of '356':", ed_find(filename, "356"))

    #demonstrating ed_replace
    print("\nReplacing second occurrence:")
    count = ed_replace(filename, "345", "ABCDE", 1)
    print("Replacements made:", count)
    print("File content:", ed_read(filename))

    #reset the file to original content
    with open(filename, "w", encoding="utf-8") as file:
        file.write("01234567890123456789")

    print("\nReplacing all occurrences:")
    count = ed_replace(filename, "345", "ABCDE")
    print("Replacements made:", count)
    print("File content:", ed_read(filename))

    #run unit tests
    print("\nTesting ed_find:")
    test_ed_find()

    print("\nTesting ed_replace:")
    test_ed_replace()


if __name__ == "__main__":
    main()