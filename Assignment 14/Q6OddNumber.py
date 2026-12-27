OddNumber = lambda no : False if(no % 2 == 0) else True

def main():
    no = int(input("Enter the number:"))
    res = OddNumber(no);
    print(res)


if __name__ == "__main__":
    main()