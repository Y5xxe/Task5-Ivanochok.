
import re

UKR_ALPHABET = "абвгґдеєжзиіїйклмнопрстуфхцчшщьюя"
LAT_ALPHABET = "abcdefghijklmnopqrstuvwxyz"


def sort_words(words):
    def sort_key(word):
        lower_word = word.lower()

        if lower_word[0] in UKR_ALPHABET:
            alphabet = UKR_ALPHABET
            group = 0
        else:
            alphabet = LAT_ALPHABET
            group = 1

        positions = [alphabet.index(letter) for letter in lower_word]

        return group, positions

    return sorted(words, key=sort_key)


with open("prog1.txt", "r", encoding="utf-8") as file:
    text = file.read()

print("Початковий текст:")
print(text)

words = re.findall(r"[А-Яа-яІіЇїЄєҐґA-Za-z]+", text)

sorted_words = sort_words(words)

print("\nВідсортовані слова:")
print(sorted_words)
