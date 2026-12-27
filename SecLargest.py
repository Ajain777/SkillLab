def find_second_largest(numbers):
    unique_numbers = list(set(numbers))

    if len(unique_numbers) < 2:
        return None

    unique_numbers.sort(reverse=True)

    return unique_numbers[1]


def main():
    n = int(input("Enter number of elements: "))

    numbers = []

    print("Enter the elements:")

    for i in range(n):
        value = int(input())
        numbers.append(value)

    result = find_second_largest(numbers)

    if result is None:
        print("Second largest element does not exist")
    else:
        print("Second largest element:", result)


if __name__ == "__main__":
    main()