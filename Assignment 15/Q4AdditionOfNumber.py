from functools import reduce

AddtionOf = lambda data: reduce(lambda x, y: x + y, data)

def main():
    data = list()
    print("Enter the numbers to add:")
    for i in range(5):
        no = int(input())
        data.append(no)
    res = AddtionOf(data)
    print("The addition is:",res)


if __name__ == "__main__":
    main()
