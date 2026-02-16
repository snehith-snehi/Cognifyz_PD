def is_palindrome(text):
    # Convert to lowercase and remove spaces
    cleaned_text = text.lower().replace(" ", "")
    
    # Compare the string with its reverse
    return cleaned_text == cleaned_text[::-1]


# Example usage
user_input = input("Enter a word or phrase: ")

if is_palindrome(user_input):
    print("It is a palindrome.")
else:
    print("It is not a palindrome.")
