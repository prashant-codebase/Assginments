Number = lambda no : True if(no % 5 == 0) else False

def main():
    no = int(input("Enter the number:"))
    res = Number(no);
    print(res)


if __name__ == "__main__":
    main()