def OddNumber(no1):

    for i in range(1,no1+1,2):
            print(i)

def main():
    no1 = int(input("Enter the number:"))
    OddNumber(no1)


if __name__ == "__main__":
    main()