SquareOfList = lambda data: list(map(lambda no: no * no, data))


def main():
    data = list()
    print("Enter the elements:")

    for i in range(3):
        no = int(input())
        data.append(no)

    res = SquareOfList(data)
    print("Sqaure is:",res)


if __name__ == "__main__":
    main()