import math

def find_pythagorean(n):

    triples = []
    for a in range(1, n + 1):
        for b in range(1, n + 1):
            c_squared = a**2 + b**2
            c = math.isqrt(c_squared)
            if c * c == c_squared and c <= n:
                triples.append((a, b, c))
    return triples

#reads n and prints all triples
def main():

    n = int(input('Enter n: '))
    triples = find_pythagorean(n)

    for a, b, c in triples:
        print(f'({a}, {b}, {c})')

if __name__ == '__main__':
    main()