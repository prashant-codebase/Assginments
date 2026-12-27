SquareOfNum = lambda no : no*no

def main():
    no = int(input("Enter the number:"))

    res = SquareOfNum(no)
    print("Square is:",res)


if __name__ == "__main__":
    main()