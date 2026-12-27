def is_palindrome(text):
    cleaned = ""

    for ch in text.lower():
        if ch.isalnum():
            cleaned += ch

    return cleaned == cleaned[::-1]


def main():
    text = input("Enter a word or sentence: ")

    if is_palindrome(text):
        print("Palindrome")
    else:
        print("Not a Palindrome")


if __name__ == "__main__":
    main()