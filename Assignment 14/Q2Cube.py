CubeOfNum = lambda no : no*no*no

def main():
    no = int(input("Enter the number:"))

    res = CubeOfNum(no)
    print("Cube is:",res)


if __name__ == "__main__":
    main()