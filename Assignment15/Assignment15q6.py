########################################################################################################################################
# Problem Statement: Write a lambda function using reduce() which accepts a list of numbers and return the minimum element
#######################################################################################################################################

from functools import reduce

ChkMin = lambda A, B : B if A >= B else A

def main():
    lst = []
    No1 = int(input("Enter the size of your list:"))
        
    print("Enter the numbers:")
    for i in range(No1):
        No2 =int(input())
        lst.append(No2)
        
    Rlst = (reduce(ChkMin,lst))
    
    print("Minimum is:", Rlst)


if __name__ == "__main__":
    main()
