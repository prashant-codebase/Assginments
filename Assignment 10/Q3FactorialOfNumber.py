def Fact(no1):
    factorial = 1
    for i in range(1,no1+1):
        factorial *= i
    print(factorial)

def main():

    no1 = int(input("Enter the number:"))
    Fact(no1)

if __name__ == "__main__":
    main()