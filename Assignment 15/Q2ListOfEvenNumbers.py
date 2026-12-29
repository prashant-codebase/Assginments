EvenNumberList = lambda data: list(filter(lambda x: x % 2 == 0, data))


def main():

    data = list()
    print("Enter the elements:")

    for i in range(3):
        no = int(input())
        data.append(no)

    res = EvenNumberList(data)
    print("Even numbers are:",res)

if __name__ == "__main__":
    main()