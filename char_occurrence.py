# Program 3: Find the number of occurrences of a character in a string

def count_character(word, char):
    count = 0
    for letter in word:
        if letter.lower() == char.lower():  # compare without case sensitivity
            count += 1
    return count


# Test the function
text = input("Enter a word or sentence: ")
character = input("Enter the character to count: ")

occurrences = count_character(text, character)
print(f"The character '{character}' appears {occurrences} time(s) in '{text}'.")
