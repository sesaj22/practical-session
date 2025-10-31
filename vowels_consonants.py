# Program 4: Count vowels and consonants in a string

def count_vowels_and_consonants(text):
    vowels = "aeiou"
    text = text.lower()

    vowel_count = 0
    consonant_count = 0

    for char in text:
        if char.isalpha():  # checks if it's a letter
            if char in vowels:
                vowel_count += 1
            else:
                consonant_count += 1

    return vowel_count, consonant_count


# Test the function
word = input("Enter a word or sentence: ")
vowels, consonants = count_vowels_and_consonants(word)

print(f"Vowels: {vowels}")
print(f"Consonants: {consonants}")
