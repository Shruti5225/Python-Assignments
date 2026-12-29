########################################################################################################################################
# Problem Statement: Write a lambda function using filter() which accepts a list of numbers and returns a list of even numbers
#######################################################################################################################################

ChkEven = lambda A : (A % 2 == 0)


def main():
    
    lst = []
    No1 = int(input("Enter the size of your list:"))
    
    print("Enter the numbers:")
    for i in range(No1):
        No2 =int(input())
        lst.append(No2)
    
    Flst = list(filter(ChkEven,lst))
    
    print("List of Even numbers :",Flst)

if __name__ == "__main__":
    main()
