import string

def check_password_strength(password):
    strength = 0

    # Check length
    if len(password) >= 8:
        strength += 1

    # Check for lowercase letters
    if any(char.islower() for char in password):
        strength += 1

    # Check for uppercase letters
    if any(char.isupper() for char in password):
        strength += 1

    # Check for digits
    if any(char.isdigit() for char in password):
        strength += 1

    # Check for special characters
    if any(char in string.punctuation for char in password):
        strength += 1

    # Evaluate strength level
    if strength == 5:
        return "Very Strong"
    elif strength >= 3:
        return "Strong"
    elif strength == 2:
        return "Moderate"
    else:
        return "Weak"


# Example usage
user_password = input("Enter your password: ")
result = check_password_strength(user_password)
print("Password Strength:", result)
