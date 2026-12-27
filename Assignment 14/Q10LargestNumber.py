MaxNumber = lambda no1,no2,no3 : max(no1,no2,no3)

def main():

    no1 = int(input("Enter the first number:"))
    no2 = int(input("Enter the second number:"))
    no3 = int(input("Enter the third number:"))
    res = MaxNumber(no1,no2,no3)
    print("Max number is:",res)


if __name__ == "__main__":
    main()