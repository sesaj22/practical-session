# Program 3: Check if two strings are Anagrams

def are_anagrams(str1, str2):
    # Remove spaces and convert to lowercase
    str1 = str1.replace(" ", "").lower()
    str2 = str2.replace(" ", "").lower()

    # If lengths differ, not anagrams
    if len(str1) != len(str2):
        return False

    # Compare sorted versions of the strings
    for char in str1:
        if str1.count(char) != str2.count(char):
            return False
    return True


# Test the function
first = input("Enter the first word: ")
second = input("Enter the second word: ")

if are_anagrams(first, second):
    print(f"✅ '{first}' and '{second}' are anagrams.")
else:
    print(f"❌ '{first}' and '{second}' are not anagrams.")
