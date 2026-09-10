def caesar_cipher(text, shift):
    """Shift alphabetic characters by the given integer."""
    alphabet_lower = "abcdefghijklmnopqrstuvwxyz"
    alphabet_upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    encrypted_text = ""

    for character in text:
        if character in alphabet_lower:
            current_index = alphabet_lower.index(character)
            shifted_index = (current_index + shift) % len(alphabet_lower)
            encrypted_text += alphabet_lower[shifted_index]
        elif character in alphabet_upper:
            current_index = alphabet_upper.index(character)
            shifted_index = (current_index + shift) % len(alphabet_upper)
            encrypted_text += alphabet_upper[shifted_index]
        else:
            encrypted_text += character

    return encrypted_text


# Example
message = "Hello, World!"
encrypted = caesar_cipher(message, 3)
print(encrypted)  # Khoor, Zruog!

def caesar_decipher(cyphertext, shift):
    """Decrypt a Caesar-encrypted string."""
    alphabet_lower = "abcdefghijklmnopqrstuvwxyz"
    alphabet_upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    clear_text = ""

    for character in cyphertext:
        if character in alphabet_lower:
            current_index = alphabet_lower.index(character)
            shifted_index = (current_index - shift) % len(alphabet_lower)
            clear_text += alphabet_lower[shifted_index]
        elif character in alphabet_upper:
            current_index = alphabet_upper.index(character)
            shifted_index = (current_index - shift) % len(alphabet_upper)
            clear_text += alphabet_upper[shifted_index]
        else:
            clear_text += character

    return clear_text


# Example
encrypted_text = "Khoor, Zruog!"
clear_text = caesar_decipher(encrypted_text, 3)

print(clear_text)  # Hello, World!

def letter_frequency(text):
    """Count the frequency of each alphabet letter in the text."""
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    frequencies = {}

    for letter in alphabet:
        frequencies[letter] = 0

    for character in text.lower():
        if character in alphabet:
            frequencies[character] += 1

    return frequencies


# Example
text = "Hello, World!"
frequencies = letter_frequency(text)

print(frequencies)

def main():
    print("Caesar Cipher Tool")

    message = input("Enter a message: ")

    while True:
        try:
            shift = int(input("Enter a shift value: "))
            break
        except ValueError:
            print("Please enter a valid integer.")

    ciphered_text = caesar_cipher(message, shift)
    frequencies = letter_frequency(message)
    deciphered_text = caesar_decipher(ciphered_text, shift)

    print("\nCiphered text:")
    print(ciphered_text)

    print("\nLetter frequency breakdown:")
    for letter, count in frequencies.items():
        print(f"{letter}: {count}")

    print("\nDeciphered text:")
    print(deciphered_text)


if __name__ == "__main__":
    main()