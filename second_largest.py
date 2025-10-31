# Program 5: Find the second largest number in a list

def find_second_largest(numbers):
    # Remove duplicates to avoid counting the same number twice
    unique_numbers = list(set(numbers))

    if len(unique_numbers) < 2:
        return "List must contain at least two unique numbers."

    unique_numbers.sort(reverse=True)  # Sort in descending order
    return unique_numbers[1]  # Return second largest


# Test the function
numbers = [5, 2, 8, 1, 9, 3]

second_largest = find_second_largest(numbers)
print(f"The second largest number is: {second_largest}")
