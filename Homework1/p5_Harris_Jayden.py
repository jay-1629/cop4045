import unittest

from p5_cipher import caesar_cipher, caesar_decipher, letter_frequency


class TestCaesarCipher(unittest.TestCase):

    def test_cipher_shifts_letters(self):
        result = caesar_cipher("Hello, World!", 3)
        self.assertEqual(result, "Khoor, Zruog!")

    def test_cipher_preserves_case_and_symbols(self):
        result = caesar_cipher("Abc XYZ! 123", 2)
        self.assertEqual(result, "Cde ZAB! 123")

    def test_cipher_wraps_alphabet(self):
        result = caesar_cipher("xyz XYZ", 3)
        self.assertEqual(result, "abc ABC")

    def test_cipher_supports_negative_shifts(self):
        result = caesar_cipher("def DEF", -3)
        self.assertEqual(result, "abc ABC")


class TestCaesarDecipher(unittest.TestCase):

    def test_decipher_restores_original_text(self):
        original = "Hello, World!"
        encrypted = caesar_cipher(original, 3)

        result = caesar_decipher(encrypted, 3)

        self.assertEqual(result, original)

    def test_decipher_wraps_alphabet(self):
        result = caesar_decipher("abc ABC", 3)
        self.assertEqual(result, "xyz XYZ")


class TestLetterFrequency(unittest.TestCase):

    def test_frequency_counts_letters(self):
        result = letter_frequency("Hello, World!")

        self.assertEqual(result["h"], 1)
        self.assertEqual(result["e"], 1)
        self.assertEqual(result["l"], 3)
        self.assertEqual(result["o"], 2)
        self.assertEqual(result["w"], 1)
        self.assertEqual(result["r"], 1)
        self.assertEqual(result["d"], 1)

    def test_frequency_ignores_case_and_non_letters(self):
        result = letter_frequency("Aa! 123 Bb.")

        self.assertEqual(result["a"], 2)
        self.assertEqual(result["b"], 2)
        self.assertEqual(result["c"], 0)

    def test_frequency_includes_all_alphabet_letters(self):
        result = letter_frequency("abc")

        self.assertEqual(len(result), 26)
        self.assertEqual(result["a"], 1)
        self.assertEqual(result["b"], 1)
        self.assertEqual(result["c"], 1)
        self.assertEqual(result["z"], 0)


if __name__ == "__main__":
    unittest.main()