def EvenNumber(no1):

    for i in range(2,no1+1,2):
            print(i)

def main():
    no1 = int(input("Enter the number:"))
    EvenNumber(no1)


if __name__ == "__main__":
    main()
