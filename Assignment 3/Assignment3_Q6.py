
def main():
    print("Enter the value you want:")
    ans = input()
    res1 = type(ans)
    res2 = id(ans)
    res3 = bytes(ans,encoding="utf-8")

    print("Type of value is:",res1)
    print("Memory address of value is:",res2)
    print("Size of value is:",res3)

if __name__ =="__main__":
    main()