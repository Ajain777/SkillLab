def count_words(sentence):
    words = sentence.lower().split()

    frequency = {}

    for word in words:
        word = word.strip(".,!?;:")
        if word:
            frequency[word] = frequency.get(word, 0) + 1

    return frequency


def main():
    sentence = input("Enter a sentence: ")

    result = count_words(sentence)

    print("Word Frequencies:")

    for word, count in result.items():
        print(word, ":", count)


if __name__ == "__main__":
    main()