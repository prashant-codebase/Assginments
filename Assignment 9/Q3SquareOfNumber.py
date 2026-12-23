def SquareOfNumber(no1):
    result = 0
    result = no1 * no1

    return result

def main():
    no1 = int(input("Enter the number:"))

    ans = SquareOfNumber(no1)

    print("The square is:",ans)

if __name__ == "__main__":
    main()