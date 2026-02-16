def is_valid_email(email):
    # Check if there is exactly one "@"
    if email.count("@") != 1:
        return False

    local_part, domain_part = email.split("@")

    # Local part and domain part must not be empty
    if not local_part or not domain_part:
        return False

    # Domain must contain at least one dot
    if "." not in domain_part:
        return False

    # Domain should not start or end with a dot
    if domain_part.startswith(".") or domain_part.endswith("."):
        return False

    # No spaces allowed
    if " " in email:
        return False

    return True


# Example usage
email_input = input("Enter an email address: ")

if is_valid_email(email_input):
    print("Valid email address")
else:
    print("Invalid email address")
