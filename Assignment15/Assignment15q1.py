######################################################################################################################################## 
# Problem Statement: Write a lambda function using map() which accepts a list of numbers and returns a list of squares of each number
#######################################################################################################################################


Square = lambda A : A * A

def main():
    
    lst = []
    No1 = int(input("Enter the size of your list:"))
    
    print("Enter the numbers:")
    for i in range(No1):
        No2 =int(input())
        lst.append(No2)
    
    Mlst = list(map(Square,lst))
    
    print("List of sqaures:",Mlst)

if __name__ == "__main__":
    main()
