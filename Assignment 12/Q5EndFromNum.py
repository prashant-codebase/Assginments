def endingFrom(no):
    for i in range(no,0,-1):
        print(i)

def main():
    no = int(input("Enter the number:"))
    endingFrom(no)  

if __name__ == "__main__":
    main()