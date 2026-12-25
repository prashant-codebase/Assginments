def factorial(no):
    fact = 1
    if(no>0):
        for i in range(1,no+1):
            fact *= i
    return fact

def main():
    no = int(input("Enter the number:"))
    res = factorial(no)
    print("Factorial of a numer:",res)   


if __name__ == "__main__":
    main()