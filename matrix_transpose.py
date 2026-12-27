def transpose_matrix(matrix, rows, cols):
    transpose = []

    for j in range(cols):
        new_row = []

        for i in range(rows):
            new_row.append(matrix[i][j])

        transpose.append(new_row)

    return transpose


def main():
    rows = int(input("Enter number of rows: "))
    cols = int(input("Enter number of columns: "))

    matrix = []

    print("Enter matrix elements row by row:")

    for i in range(rows):
        row = list(map(int, input().split()))

        if len(row) != cols:
            print("Invalid number of elements in row")
            return

        matrix.append(row)

    result = transpose_matrix(matrix, rows, cols)

    print("Transposed Matrix:")

    for row in result:
        print(*row)


if __name__ == "__main__":
    main()