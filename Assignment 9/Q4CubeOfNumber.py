def QubeOfNumber(no1):
    result = 0
    result = no1 * no1 *no1

    return result

def main():
    no1 = int(input("Enter the number:"))

    ans = QubeOfNumber(no1)

    print("The qube is:",ans)

if __name__ == "__main__":
    main()