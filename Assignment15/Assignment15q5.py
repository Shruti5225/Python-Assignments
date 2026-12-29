########################################################################################################################################
# Problem Statement: Write a lambda function using reduce() which accepts a list of numbers and return the maximum element
#######################################################################################################################################

from functools import reduce

ChkMax = lambda A, B : A if A >= B else B

def main():
    lst = []
    No1 = int(input("Enter the size of your list:"))
        
    print("Enter the numbers:")
    for i in range(No1):
        No2 =int(input())
        lst.append(No2)
        
    Rlst = (reduce(ChkMax,lst))
    
    print("Maximum is:", Rlst)


if __name__ == "__main__":
    main()
