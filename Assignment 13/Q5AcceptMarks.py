def resultMarks(marks):
    if marks >= 75:
        print("Distinction")
    elif marks >= 65 and marks <75:
        print("First Class")
    elif marks >=50 and marks <65:
        print("Second Class")
    else:
        print("Fail") 

         
def main():
    marks = int(input("Enter the Marks:"))
    resultMarks(marks)
if __name__ =="__main__":
    main()