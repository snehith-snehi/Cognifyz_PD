def count_words_in_file(filename):
    word_count = {}

    try:
        with open(filename, 'r') as file:
            for line in file:
                # Remove punctuation and convert to lowercase
                line = line.lower()
                for char in ".,!?;:\"()[]{}":
                    line = line.replace(char, "")

                words = line.split()

                for word in words:
                    if word in word_count:
                        word_count[word] += 1
                    else:
                        word_count[word] = 1

        # Display results in alphabetical order
        for word in sorted(word_count):
            print(f"{word}: {word_count[word]}")

    except FileNotFoundError:
        print("Error: File not found.")


# Example usage
filename = input("Enter the filename: ")
count_words_in_file(filename)
