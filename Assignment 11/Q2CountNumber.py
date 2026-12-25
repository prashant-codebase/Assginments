def checkCountNum(no):
    if no == 0:
        return 1
    no = abs(no)
    count = 0
    while no > 0:
        no//= 10
        count +=1
    return count


def main():

    no = int(input("Enter the number:"))

    res = checkCountNum(no)
    print("The count of number is:",res)
if __name__ == "__main__":
    main()