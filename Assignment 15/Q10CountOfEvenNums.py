EvenCount = lambda data: len(list(filter(lambda x: x % 2 == 0, data)))

def main():
    data = []
    print("Enter the elements:")

    for i in range(5):
        no = int(input())
        data.append(no)

    res = EvenCount(data)
    print("Count of even numbers is:", res)

if __name__ == "__main__":
    main()