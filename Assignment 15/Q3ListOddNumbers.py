OddNumbers = lambda data : list(filter(lambda x: x % 2 !=0, data))      


def main():

    data = list()
    print("Enter the five elements:")
    for i in range(5):
        no = int(input())
        data.append(no)

    res = OddNumbers(data)

    print("Odd Numbers:",res)


if __name__ == "__main__":
    main()