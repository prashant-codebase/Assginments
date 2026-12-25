def reverseNum(no):
    rev = ''
    for ch in str(no):
        rev = ch + rev
    return rev


def main():

    no = int(input("Enter the number:"))
    res = reverseNum(no)
    print (int(res))

if __name__ == "__main__":
    main()