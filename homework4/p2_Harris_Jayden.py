from functools import reduce
from itertools import filterfalse, islice
from typing import Iterator

from p1_Harris_Jayden import rnd_gen #importing rnd_gen for use in gen_rndtup (im assuming the "generator from Problem 2" is a typo and you meant the generator from Problem 1, which is rnd_gen)


def gen_rndtup(m: int) -> Iterator[tuple[int, int]]:
    numbers = rnd_gen(1, -1)
    while True:
        first = next(numbers) % m
        second = next(numbers) % m
        yield min(first, second), max(first, second)


def main() -> None:
    #a: display a sample from the infinite sequence
    print("(a)", list(islice(gen_rndtup(10), 8)))

    #b: skip pairs whose sum is less than six
    pairs = filterfalse(lambda pair: pair[0] + pair[1] < 6, gen_rndtup(10))
    print("(b)", list(islice(pairs, 8)))

    #c: pair the two seeds' streams and keep pairs in order
    first = (number % 101 for number in rnd_gen(1, -1))
    second = (number % 101 for number in rnd_gen(2, -1))
    ordered_pairs = ((a, b) for a, b in zip(first, second) if a <= b)
    print("(c)")
    for pair in islice(ordered_pairs, 8):
        print("   ", pair)

    #d: include both endpoints of the range from 0 to 100
    numbers = map(lambda number: number % 101, rnd_gen(1, -1))
    multiples = filter(lambda number: number % 13 == 0, numbers)
    print("(d)", list(islice(multiples, 10)))

    #e: add corresponding coordinates of the first ten valid pairs
    qualifying_pairs = filter(
        lambda pair: pair[0] + pair[1] >= 5, gen_rndtup(m=10)
    )
    totals = reduce(
        lambda total, pair: tuple(map(sum, zip(total, pair))),
        islice(qualifying_pairs, 10),
        (0, 0),
    )
    print("(e)", totals)


if __name__ == "__main__":
    main()
