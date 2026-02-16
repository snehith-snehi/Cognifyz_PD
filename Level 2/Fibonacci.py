def fibonacci(n):
    sequence = []

    # First two terms
    a, b = 0, 1

    for _ in range(n):
        sequence.append(a)
        a, b = b, a + b

    return sequence


# Get input from user
num_terms = int(input("Enter the number of terms: "))

if num_terms <= 0:
    print("Please enter a positive integer.")
else:
    result = fibonacci(num_terms)
    print("Fibonacci Sequence:")
    print(result)
