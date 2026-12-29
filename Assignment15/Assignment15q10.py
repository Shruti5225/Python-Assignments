########################################################################################################################################
# Problem Statement: Write a lambda function using filter() which accepts a list of numbers and returns the count of even numbers
#######################################################################################################################################

ChkEven = lambda A : A % 2 == 0

def main():
    lst = []
    No1 = int(input("Enter the size of your list:"))
            
    print("Enter the numbers:")
    for i in range(No1):
        No2 =int(input())
        lst.append(No2)
            
        Rlst = list(filter(ChkEven,lst))
        
    print(f"Count of even numbers is: {len(Rlst)}")
    
    
if __name__ == "__main__":
    main()
