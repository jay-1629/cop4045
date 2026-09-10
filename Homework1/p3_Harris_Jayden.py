def find_dup_str(s, n):

    length = len(s)
    for i in range(length - n + 1):
        candidate = s[i:i + n]
        for j in range(i + n, length - n + 1):
            if s[j:j + n] == candidate:
                return candidate
    return ''

#code that reads a string and number from terminal and prints result
test_string = input('Enter a string: ')
test_length = int(input('Enter a substring length: '))
print(find_dup_str(test_string, test_length))


def find_max_dup(s):

    length = len(s)
    for n in range(length - 1, 0, -1):
        duplicate = find_dup_str(s, n)
        if duplicate:
            return duplicate
    return ''

#code that reads a string from terminal in variable s and prints result
another_string = input('Enter a string: ')
print(find_max_dup(another_string))