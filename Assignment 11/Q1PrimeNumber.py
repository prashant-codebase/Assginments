def primeCheck(no1):
    if(no1 < 1):
        return False

    for i in range(2,no1,1):
        if(no1 % i == 0):
            return False
        return True


def main():

    no1 = int(input("Enter the number:"))

    res = primeCheck(no1)

    if(res == True):
        print("The number is prime")
    else:
        print("The number is not prime")    

if __name__ == "__main__":
    main()