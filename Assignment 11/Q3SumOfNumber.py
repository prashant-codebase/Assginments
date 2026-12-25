def sumOfCount(no):
    if(no == 0):
        return 1
    no = abs(no)
    sum = 0
    while no > 0:
        no //= 10
        sum +=no
    return sum



def main():

    no = int(input("Enter the number:"))
    res = sumOfCount(no)
    print("The sum is:",res)

if __name__ == "__main__":
    main()