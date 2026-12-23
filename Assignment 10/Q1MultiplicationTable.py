def MultiplicationTable(no1):
    result = 0
    for i in range(1,11,1):
        result = no1 * i
        print(result)

def main():
    no1 = int(input("Enter the number:"))

    MultiplicationTable(no1)

if __name__ == "__main__":
    main()