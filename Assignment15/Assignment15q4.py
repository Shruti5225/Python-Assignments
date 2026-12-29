########################################################################################################################################
# Problem Statement: Write a lambda function using reduce() which accepts a list of numbers and returns the addition of numbers
#######################################################################################################################################

from functools import reduce

Add = lambda A, B : A + B

def main():
    lst = []
    No1 = int(input("Enter the size of your list:"))
        
    print("Enter the numbers:")
    for i in range(No1):
        No2 =int(input())
        lst.append(No2)
        
    Rlst = (reduce(Add,lst))
    
    print("Addition is:", Rlst)


if __name__ == "__main__":
    main()

