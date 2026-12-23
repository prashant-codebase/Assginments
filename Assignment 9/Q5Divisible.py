def Divisible(no1):
    if(no1%3 == 0 and no1%5 ==0):
        print("The number is divisible by 3 and 5")
    else:
        print("The number is not divisible by 3 and 5")

def main():
    no1 = int(input("Enter the number:"))
    Divisible(no1)


if __name__ == "__main__":
    main()