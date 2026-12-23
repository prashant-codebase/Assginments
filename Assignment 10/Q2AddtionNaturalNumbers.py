def AdditionNat(no1):
    result = 0
    result = no1*(no1+1)//2
    print(result)

def main():

    no1 = int(input("Enter the number:"))
    AdditionNat(no1)

if __name__ == "__main__":
    main()