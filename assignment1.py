# Program 1: Reverse a string without using built-in functions

def reverse_string(text):
    reversed_text = ""
    for char in text:
        reversed_text = char + reversed_text  # adds each character in front
    return reversed_text


# Test the function
word = input("Enter a word to reverse: ")
print("Reversed word is:", reverse_string(word))

# Program 2: Check if a string is a Palindrome

def is_palindrome(text):
    # Convert text to lowercase and remove spaces
    text = text.replace(" ", "").lower()

    # Reverse the text manually
    reversed_text = ""
    for char in text:
        reversed_text = char + reversed_text

    # Compare original and reversed
    if text == reversed_text:
        return True
    else:
        return False


# Test the function
word = input("Enter a word to check if it's a palindrome: ")
if is_palindrome(word):
    print(f"✅ '{word}' is a palindrome.")
else:
    print(f"❌ '{word}' is not a palindrome.")

