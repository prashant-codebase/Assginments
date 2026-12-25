def isPerfect(no):
    if no < 0:
        return False
    divSum = 0
    for i in range(1, no // 2+1):
        if no % i == 0:
            divSum += i
    return divSum == no


def main():
    no = int(input("Enter the number:"))
    if(isPerfect(no)):
        print("Perfect number")
    else:
        print("Not a Perfect number")

if __name__ == "__main__":
    main()