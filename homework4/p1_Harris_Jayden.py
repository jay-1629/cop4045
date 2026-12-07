from typing import Iterator

_MODULUS = 2**32
_MULTIPLIER = 22695477
_INCREMENT = 1


class RndSeq:

    def __init__(self, x0: int, n: int) -> None:
        self._value = x0
        self._remaining = n

    def __iter__(self) -> "RndSeq":
        return self

    def __next__(self) -> int:
        if self._remaining == 0:
            raise StopIteration

        self._value = (_MULTIPLIER * self._value + _INCREMENT) % _MODULUS
        if self._remaining > 0:
            self._remaining -= 1
        return self._value


def rnd_gen(x0: int, n: int) -> Iterator[int]:

    value = x0
    while n != 0:
        value = (_MULTIPLIER * value + _INCREMENT) % _MODULUS
        yield value
        if n > 0:
            n -= 1


def main() -> None:
    print("RndSeq:", list(RndSeq(2, 10)))
    print("rnd_gen:", list(rnd_gen(2, 10)))


if __name__ == "__main__":
    main()
